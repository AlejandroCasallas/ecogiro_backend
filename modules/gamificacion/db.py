# modules/gamificacion/db.py
# -*- coding: utf-8 -*-
from typing import List, Optional
from sqlalchemy import text
from sqlalchemy.orm import Session
from datetime import datetime


def db_insert_gamificacion_evento(
    db: Session,
    usuario_id: int,
    accion: str,
    puntos_otorgados: int,
    descripcion: Optional[str] = None,
) -> int:
    """Inserta un evento de gamificación"""
    sql = text(
        '''
        INSERT INTO rcl_gamificacion_log (
            usu_id,
            glo_accion,
            glo_puntos_otorgados,
            glo_descripcion,
            glo_fecha,
            estado
        )
        VALUES (
            :usuario_id,
            :accion,
            :puntos_otorgados,
            :descripcion,
            NOW(),
            'ACTIVO'
        )
        '''
    )
    db.execute(
        sql,
        {
            "usuario_id": usuario_id,
            "accion": accion,
            "puntos_otorgados": puntos_otorgados,
            "descripcion": descripcion,
        },
    )
    db.commit()

    # Actualizar puntos acumulados del usuario
    sql_update = text(
        '''
        UPDATE rcl_usuarios
        SET usu_puntos_acumulados = usu_puntos_acumulados + :puntos
        WHERE usu_id = :usuario_id
        '''
    )
    db.execute(sql_update, {"puntos": puntos_otorgados, "usuario_id": usuario_id})
    db.commit()

    last_id_row = db.execute(text("SELECT LAST_INSERT_ID() AS id")).mappings().first()
    return int(last_id_row["id"])


def db_get_gamificacion_resumen(db: Session, usuario_id: int) -> dict:
    """Obtiene el resumen de gamificación de un usuario"""
    # Obtener total de puntos y nivel
    sql_user = text(
        '''
        SELECT usu_puntos_acumulados, usu_nivel_gamificacion
        FROM rcl_usuarios
        WHERE usu_id = :usuario_id
        '''
    )
    user_row = db.execute(sql_user, {"usuario_id": usuario_id}).mappings().first()
    
    if not user_row:
        return {
            "usuario_id": usuario_id,
            "total_puntos": 0,
            "nivel_gamificacion": 1,
            "eventos": [],
        }

    # Obtener eventos
    sql_events = text(
        '''
        SELECT 
            glo_id,
            usu_id,
            glo_accion,
            glo_puntos_otorgados,
            glo_descripcion,
            glo_fecha
        FROM rcl_gamificacion_log
        WHERE usu_id = :usuario_id
          AND estado = 'ACTIVO'
        ORDER BY glo_fecha DESC
        LIMIT 50
        '''
    )
    events_rows = db.execute(sql_events, {"usuario_id": usuario_id}).mappings().all()

    eventos = [
        {
            "evento_id": e["glo_id"],
            "usuario_id": e["usu_id"],
            "accion": e["glo_accion"],
            "puntos_otorgados": e["glo_puntos_otorgados"],
            "descripcion": e["glo_descripcion"],
            "fecha": e["glo_fecha"],
        }
        for e in events_rows
    ]

    return {
        "usuario_id": usuario_id,
        "total_puntos": user_row["usu_puntos_acumulados"],
        "nivel_gamificacion": user_row["usu_nivel_gamificacion"],
        "eventos": eventos,
    }

