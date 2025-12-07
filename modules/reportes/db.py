# modules/reportes/db.py
# -*- coding: utf-8 -*-
from typing import List, Optional
from sqlalchemy import text
from sqlalchemy.orm import Session
from modules.reportes.models import ReporteCreate, ReporteUpdate


def db_insert_reporte(db: Session, data: ReporteCreate) -> int:
    """Inserta un nuevo reporte de residuos"""
    sql = text(
        '''
        INSERT INTO rcl_reportes_residuos (
            usu_ciudadano_id,
            tma_id,
            rre_cantidad_kg,
            rre_foto_url,
            rre_foto_descripcion,
            rre_ubicacion_lat,
            rre_ubicacion_lng,
            rre_direccion_texto,
            rre_ia_confianza,
            rre_estado,
            rre_fecha_reporte,
            estado
        )
        VALUES (
            :usuario_ciudadano_id,
            :tipo_material_id,
            :cantidad_kg,
            :foto_url,
            :foto_descripcion,
            :ubicacion_lat,
            :ubicacion_lng,
            :direccion_texto,
            :ia_confianza,
            'PENDIENTE',
            NOW(),
            'ACTIVO'
        )
        '''
    )

    db.execute(
        sql,
        {
            "usuario_ciudadano_id": data.usuario_ciudadano_id,
            "tipo_material_id": data.tipo_material_id,
            "cantidad_kg": data.cantidad_kg,
            "foto_url": data.foto_url,
            "foto_descripcion": data.foto_descripcion,
            "ubicacion_lat": data.ubicacion_lat,
            "ubicacion_lng": data.ubicacion_lng,
            "direccion_texto": data.direccion_texto,
            "ia_confianza": data.ia_confianza,
        },
    )
    db.commit()

    last_id_row = db.execute(text("SELECT LAST_INSERT_ID() AS id")).mappings().first()
    return int(last_id_row["id"])


def db_get_reporte(db: Session, reporte_id: int) -> Optional[dict]:
    """Obtiene un reporte por su ID"""
    sql = text(
        '''
        SELECT 
            rre_id,
            usu_ciudadano_id,
            usu_reciclador_id,
            tma_id,
            rre_cantidad_kg,
            rre_foto_url,
            rre_foto_descripcion,
            rre_ubicacion_lat,
            rre_ubicacion_lng,
            rre_direccion_texto,
            rre_ia_confianza,
            rre_estado,
            rre_fecha_reporte,
            rre_puntos_otorgados
        FROM rcl_reportes_residuos
        WHERE rre_id = :reporte_id
          AND estado = 'ACTIVO'
        '''
    )
    row = db.execute(sql, {"reporte_id": reporte_id}).mappings().first()
    return dict(row) if row else None


def db_list_reportes(
    db: Session,
    usuario_id: Optional[int] = None,
    estado: Optional[str] = None,
) -> List[dict]:
    """Lista reportes, opcionalmente filtrados por usuario o estado"""
    conditions = ["estado = 'ACTIVO'"]
    params = {}

    if usuario_id:
        conditions.append("(usu_ciudadano_id = :usuario_id OR usu_reciclador_id = :usuario_id)")
        params["usuario_id"] = usuario_id

    if estado:
        conditions.append("rre_estado = :estado")
        params["estado"] = estado

    where_clause = " AND ".join(conditions)

    sql = text(
        f'''
        SELECT 
            rre_id,
            usu_ciudadano_id,
            usu_reciclador_id,
            tma_id,
            rre_cantidad_kg,
            rre_foto_url,
            rre_foto_descripcion,
            rre_ubicacion_lat,
            rre_ubicacion_lng,
            rre_direccion_texto,
            rre_estado,
            rre_fecha_reporte,
            rre_puntos_otorgados
        FROM rcl_reportes_residuos
        WHERE {where_clause}
        ORDER BY rre_fecha_reporte DESC
        '''
    )

    rows = db.execute(sql, params).mappings().all()
    return [dict(row) for row in rows]


def db_update_reporte(db: Session, reporte_id: int, updates: dict) -> bool:
    """Actualiza un reporte"""
    set_clauses = []
    params = {"reporte_id": reporte_id}

    field_mapping = {
        "usuario_reciclador_id": "usu_reciclador_id",
        "estado": "rre_estado",
        "puntos_otorgados": "rre_puntos_otorgados",
    }

    for key, value in updates.items():
        if value is not None:
            db_field = field_mapping.get(key, key)
            set_clauses.append(f"{db_field} = :{key}")
            params[key] = value

    if not set_clauses:
        return False

    # Actualizar fecha según el estado
    if "estado" in updates:
        if updates["estado"] == "ASIGNADO":
            set_clauses.append("rre_fecha_asignacion = NOW()")
        elif updates["estado"] == "RECOGIDO":
            set_clauses.append("rre_fecha_recogida = NOW()")
        elif updates["estado"] == "VALIDADO":
            set_clauses.append("rre_fecha_validacion = NOW()")

    sql = text(
        f'''
        UPDATE rcl_reportes_residuos
        SET {', '.join(set_clauses)}
        WHERE rre_id = :reporte_id
          AND estado = 'ACTIVO'
        '''
    )

    result = db.execute(sql, params)
    db.commit()
    return result.rowcount > 0

