# modules/gamificacion/router.py
# -*- coding: utf-8 -*-
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from core.db import SessionLocal
from modules.gamificacion.models import (
    GamificacionEventoCreate,
    GamificacionEventoResponse,
    GamificacionResumen,
)
from modules.gamificacion.db import (
    db_insert_gamificacion_evento,
    db_get_gamificacion_resumen,
)


router = APIRouter(prefix="/gamificacion", tags=["Gamificación"])


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/evento", response_model=GamificacionEventoResponse)
def registrar_evento_gamificacion(
    data: GamificacionEventoCreate, db: Session = Depends(get_db)
):
    """Registra un evento de gamificación y actualiza los puntos del usuario"""
    evento_id = db_insert_gamificacion_evento(
        db, data.usuario_id, data.accion, data.puntos_otorgados, data.descripcion
    )

    # Obtener el evento creado
    sql = """
        SELECT 
            glo_id,
            usu_id,
            glo_accion,
            glo_puntos_otorgados,
            glo_descripcion,
            glo_fecha
        FROM rcl_gamificacion_log
        WHERE glo_id = :evento_id
    """
    from sqlalchemy import text
    row = db.execute(text(sql), {"evento_id": evento_id}).mappings().first()

    return GamificacionEventoResponse(
        evento_id=row["glo_id"],
        usuario_id=row["usu_id"],
        accion=row["glo_accion"],
        puntos_otorgados=row["glo_puntos_otorgados"],
        descripcion=row["glo_descripcion"],
        fecha=row["glo_fecha"],
    )


@router.get("/{usuario_id}", response_model=GamificacionResumen)
def resumen_gamificacion(usuario_id: int, db: Session = Depends(get_db)):
    """Obtiene el resumen completo de gamificación de un usuario"""
    resumen = db_get_gamificacion_resumen(db, usuario_id)
    return GamificacionResumen(**resumen)

