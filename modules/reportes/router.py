# modules/reportes/router.py
# -*- coding: utf-8 -*-
from typing import Optional, List
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session

from core.db import SessionLocal
from modules.reportes.models import (
    ReporteCreate,
    ReporteResponse,
    ReporteUpdate,
    ReporteListResponse,
)
from modules.reportes.db import (
    db_insert_reporte,
    db_get_reporte,
    db_list_reportes,
    db_update_reporte,
)


router = APIRouter(prefix="/reportes", tags=["Reportes de Residuos"])


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=ReporteResponse)
def crear_reporte(data: ReporteCreate, db: Session = Depends(get_db)):
    """Crea un nuevo reporte de residuos"""
    reporte_id = db_insert_reporte(db, data)
    reporte = db_get_reporte(db, reporte_id)
    if not reporte:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")

    return ReporteResponse(
        reporte_id=reporte["rre_id"],
        usuario_ciudadano_id=reporte["usu_ciudadano_id"],
        usuario_reciclador_id=reporte["usu_reciclador_id"],
        tipo_material_id=reporte["tma_id"],
        cantidad_kg=reporte["rre_cantidad_kg"],
        foto_url=reporte["rre_foto_url"],
        foto_descripcion=reporte["rre_foto_descripcion"],
        ubicacion_lat=reporte["rre_ubicacion_lat"],
        ubicacion_lng=reporte["rre_ubicacion_lng"],
        direccion_texto=reporte["rre_direccion_texto"],
        ia_confianza=reporte["rre_ia_confianza"],
        estado=reporte["rre_estado"],
        fecha_reporte=reporte["rre_fecha_reporte"],
        puntos_otorgados=reporte["rre_puntos_otorgados"],
    )


@router.get("/", response_model=List[ReporteListResponse])
def listar_reportes(
    usuario_id: Optional[int] = Query(None),
    estado: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    """Lista reportes, opcionalmente filtrados por usuario o estado"""
    reportes = db_list_reportes(db, usuario_id, estado)
    return [ReporteListResponse(**r) for r in reportes]


@router.get("/{reporte_id}", response_model=ReporteResponse)
def obtener_reporte(reporte_id: int, db: Session = Depends(get_db)):
    """Obtiene un reporte por su ID"""
    reporte = db_get_reporte(db, reporte_id)
    if not reporte:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")

    return ReporteResponse(
        reporte_id=reporte["rre_id"],
        usuario_ciudadano_id=reporte["usu_ciudadano_id"],
        usuario_reciclador_id=reporte["usu_reciclador_id"],
        tipo_material_id=reporte["tma_id"],
        cantidad_kg=reporte["rre_cantidad_kg"],
        foto_url=reporte["rre_foto_url"],
        foto_descripcion=reporte["rre_foto_descripcion"],
        ubicacion_lat=reporte["rre_ubicacion_lat"],
        ubicacion_lng=reporte["rre_ubicacion_lng"],
        direccion_texto=reporte["rre_direccion_texto"],
        ia_confianza=reporte["rre_ia_confianza"],
        estado=reporte["rre_estado"],
        fecha_reporte=reporte["rre_fecha_reporte"],
        puntos_otorgados=reporte["rre_puntos_otorgados"],
    )


@router.patch("/{reporte_id}", response_model=ReporteResponse)
def actualizar_reporte(
    reporte_id: int,
    data: ReporteUpdate,
    db: Session = Depends(get_db),
):
    """Actualiza un reporte existente"""
    updates = data.dict(exclude_unset=True)
    if not updates:
        raise HTTPException(status_code=400, detail="No hay campos para actualizar")

    success = db_update_reporte(db, reporte_id, updates)
    if not success:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")

    reporte = db_get_reporte(db, reporte_id)
    return ReporteResponse(
        reporte_id=reporte["rre_id"],
        usuario_ciudadano_id=reporte["usu_ciudadano_id"],
        usuario_reciclador_id=reporte["usu_reciclador_id"],
        tipo_material_id=reporte["tma_id"],
        cantidad_kg=reporte["rre_cantidad_kg"],
        foto_url=reporte["rre_foto_url"],
        foto_descripcion=reporte["rre_foto_descripcion"],
        ubicacion_lat=reporte["rre_ubicacion_lat"],
        ubicacion_lng=reporte["rre_ubicacion_lng"],
        direccion_texto=reporte["rre_direccion_texto"],
        ia_confianza=reporte["rre_ia_confianza"],
        estado=reporte["rre_estado"],
        fecha_reporte=reporte["rre_fecha_reporte"],
        puntos_otorgados=reporte["rre_puntos_otorgados"],
    )

