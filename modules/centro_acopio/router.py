# modules/centro_acopio/router.py
# -*- coding: utf-8 -*-
from typing import Optional, List
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session

from core.db import SessionLocal
from modules.centro_acopio.models import (
    CampaniaCreate,
    CampaniaResponse,
    CampaniaUpdate,
    CampaniaListResponse,
)
from modules.centro_acopio.db import (
    db_insert_campania,
    db_get_campania,
    db_list_campanias,
    db_update_campania,
)
from modules.notificaciones.service import NotificacionService


router = APIRouter(prefix="/centro-acopio", tags=["Centro de Acopio"])


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/campanias", response_model=CampaniaResponse)
async def crear_campania(data: CampaniaCreate, db: Session = Depends(get_db)):
    """Crea una nueva campaña/tarea y envía notificaciones automáticas"""
    tarea_id = db_insert_campania(db, data)

    # Enviar notificaciones
    notificacion_service = NotificacionService(db)
    await notificacion_service.notificar_nueva_campania(tarea_id, data)

    campania = db_get_campania(db, tarea_id)
    if not campania:
        raise HTTPException(status_code=404, detail="Campaña no encontrada")

    return CampaniaResponse(
        tarea_id=campania["tca_id"],
        centro_acopio_id=campania["tca_creador_id"],
        objetivo=campania["tca_objetivo"],
        descripcion=campania["tca_descripcion"],
        promesa_precio=float(campania["tca_promesa_precio"]),
        fecha_maxima=campania["tca_fecha_maxima"],
        estado=campania["tca_estado"],
        material_id=data.material_id,
    )


@router.get("/campanias", response_model=List[CampaniaListResponse])
def listar_campanias(
    centro_acopio_id: Optional[int] = Query(None),
    db: Session = Depends(get_db),
):
    """Lista todas las campañas, opcionalmente filtradas por centro de acopio"""
    campanias = db_list_campanias(db, centro_acopio_id)
    return [CampaniaListResponse(**c) for c in campanias]


@router.get("/campanias/{tarea_id}", response_model=CampaniaListResponse)
def obtener_campania(tarea_id: int, db: Session = Depends(get_db)):
    """Obtiene una campaña por su ID"""
    campania = db_get_campania(db, tarea_id)
    if not campania:
        raise HTTPException(status_code=404, detail="Campaña no encontrada")
    return CampaniaListResponse(**campania)


@router.patch("/campanias/{tarea_id}", response_model=CampaniaListResponse)
def actualizar_campania(
    tarea_id: int,
    data: CampaniaUpdate,
    db: Session = Depends(get_db),
):
    """Actualiza una campaña existente"""
    updates = data.dict(exclude_unset=True)
    if not updates:
        raise HTTPException(status_code=400, detail="No hay campos para actualizar")
    
    success = db_update_campania(db, tarea_id, updates)
    if not success:
        raise HTTPException(status_code=404, detail="Campaña no encontrada")
    
    campania = db_get_campania(db, tarea_id)
    return CampaniaListResponse(**campania)

