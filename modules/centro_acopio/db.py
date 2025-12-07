# modules/centro_acopio/db.py
# -*- coding: utf-8 -*-
from typing import List, Optional
from sqlalchemy import text
from sqlalchemy.orm import Session
from modules.centro_acopio.models import CampaniaCreate


def db_insert_campania(db: Session, data: CampaniaCreate) -> int:
    """Inserta una nueva campaña/tarea en la base de datos"""
    sql = text(
        '''
        INSERT INTO rcl_tareas_centro_acopio (
            tca_creador_id,
            tca_objetivo,
            tca_descripcion,
            tca_promesa_precio,
            tca_fecha_maxima,
            tca_estado,
            estado
        )
        VALUES (
            :creador_id,
            :objetivo,
            :descripcion,
            :promesa_precio,
            :fecha_maxima,
            'PENDIENTE',
            'ACTIVO'
        )
        '''
    )

    db.execute(
        sql,
        {
            "creador_id": data.centro_acopio_id,
            "objetivo": data.objetivo,
            "descripcion": data.descripcion,
            "promesa_precio": data.promesa_precio,
            "fecha_maxima": data.fecha_maxima,
        },
    )
    db.commit()

    last_id_row = db.execute(text("SELECT LAST_INSERT_ID() AS id")).mappings().first()
    return int(last_id_row["id"])


def db_get_campania(db: Session, tarea_id: int) -> Optional[dict]:
    """Obtiene una campaña por su ID"""
    sql = text(
        '''
        SELECT 
            tca_id,
            tca_creador_id,
            tca_asignado_id,
            tca_objetivo,
            tca_descripcion,
            tca_promesa_precio,
            tca_fecha_maxima,
            tca_estado,
            fecha_creacion
        FROM rcl_tareas_centro_acopio
        WHERE tca_id = :tarea_id
          AND estado = 'ACTIVO'
        '''
    )
    row = db.execute(sql, {"tarea_id": tarea_id}).mappings().first()
    return dict(row) if row else None


def db_list_campanias(db: Session, centro_acopio_id: Optional[int] = None) -> List[dict]:
    """Lista todas las campañas, opcionalmente filtradas por centro de acopio"""
    if centro_acopio_id:
        sql = text(
            '''
            SELECT 
                tca_id,
                tca_creador_id,
                tca_asignado_id,
                tca_objetivo,
                tca_descripcion,
                tca_promesa_precio,
                tca_fecha_maxima,
                tca_estado,
                fecha_creacion
            FROM rcl_tareas_centro_acopio
            WHERE tca_creador_id = :centro_acopio_id
              AND estado = 'ACTIVO'
            ORDER BY fecha_creacion DESC
            '''
        )
        rows = db.execute(sql, {"centro_acopio_id": centro_acopio_id}).mappings().all()
    else:
        sql = text(
            '''
            SELECT 
                tca_id,
                tca_creador_id,
                tca_asignado_id,
                tca_objetivo,
                tca_descripcion,
                tca_promesa_precio,
                tca_fecha_maxima,
                tca_estado,
                fecha_creacion
            FROM rcl_tareas_centro_acopio
            WHERE estado = 'ACTIVO'
            ORDER BY fecha_creacion DESC
            '''
        )
        rows = db.execute(sql).mappings().all()
    return [dict(row) for row in rows]


def db_update_campania(db: Session, tarea_id: int, updates: dict) -> bool:
    """Actualiza una campaña"""
    # Construir la query dinámicamente
    set_clauses = []
    params = {"tarea_id": tarea_id}
    
    for key, value in updates.items():
        if value is not None:
            db_key = key.replace("_", "_")
            set_clauses.append(f"{db_key} = :{key}")
            params[key] = value
    
    if not set_clauses:
        return False
    
    sql = text(
        f'''
        UPDATE rcl_tareas_centro_acopio
        SET {', '.join(set_clauses)}
        WHERE tca_id = :tarea_id
          AND estado = 'ACTIVO'
        '''
    )
    
    result = db.execute(sql, params)
    db.commit()
    return result.rowcount > 0

