# modules/materiales/db.py
# -*- coding: utf-8 -*-
from typing import List, Optional
from sqlalchemy import text
from sqlalchemy.orm import Session
from modules.materiales.models import TipoMaterialCreate, TipoMaterialUpdate


def db_get_material(db: Session, material_id: int) -> Optional[dict]:
    """Obtiene un tipo de material por su ID"""
    sql = text(
        '''
        SELECT 
            tma_id,
            tma_nombre,
            tma_descripcion,
            tma_precio_por_kg,
            tma_color_hex,
            tma_icono,
            estado
        FROM rcl_tipos_material
        WHERE tma_id = :material_id
        '''
    )
    row = db.execute(sql, {"material_id": material_id}).mappings().first()
    return dict(row) if row else None


def db_list_materiales(db: Session, estado: Optional[str] = None) -> List[dict]:
    """Lista tipos de material, opcionalmente filtrados por estado"""
    if estado:
        sql = text(
            '''
            SELECT 
                tma_id,
                tma_nombre,
                tma_descripcion,
                tma_precio_por_kg,
                tma_color_hex,
                tma_icono,
                estado
            FROM rcl_tipos_material
            WHERE estado = :estado
            ORDER BY tma_nombre
            '''
        )
        rows = db.execute(sql, {"estado": estado}).mappings().all()
    else:
        sql = text(
            '''
            SELECT 
                tma_id,
                tma_nombre,
                tma_descripcion,
                tma_precio_por_kg,
                tma_color_hex,
                tma_icono,
                estado
            FROM rcl_tipos_material
            ORDER BY tma_nombre
            '''
        )
        rows = db.execute(sql).mappings().all()
    return [dict(row) for row in rows]


def db_insert_material(db: Session, data: TipoMaterialCreate) -> int:
    """Inserta un nuevo tipo de material"""
    sql = text(
        '''
        INSERT INTO rcl_tipos_material (
            tma_nombre,
            tma_descripcion,
            tma_precio_por_kg,
            tma_color_hex,
            tma_icono,
            estado
        )
        VALUES (
            :nombre,
            :descripcion,
            :precio_por_kg,
            :color_hex,
            :icono,
            'ACTIVO'
        )
        '''
    )
    db.execute(
        sql,
        {
            "nombre": data.nombre,
            "descripcion": data.descripcion,
            "precio_por_kg": data.precio_por_kg,
            "color_hex": data.color_hex,
            "icono": data.icono,
        },
    )
    db.commit()

    last_id_row = db.execute(text("SELECT LAST_INSERT_ID() AS id")).mappings().first()
    return int(last_id_row["id"])


def db_update_material(db: Session, material_id: int, updates: dict) -> bool:
    """Actualiza un tipo de material"""
    set_clauses = []
    params = {"material_id": material_id}

    field_mapping = {
        "nombre": "tma_nombre",
        "descripcion": "tma_descripcion",
        "precio_por_kg": "tma_precio_por_kg",
        "color_hex": "tma_color_hex",
        "icono": "tma_icono",
        "estado": "estado",
    }

    for key, value in updates.items():
        if value is not None:
            db_field = field_mapping.get(key, key)
            set_clauses.append(f"{db_field} = :{key}")
            params[key] = value

    if not set_clauses:
        return False

    sql = text(
        f'''
        UPDATE rcl_tipos_material
        SET {', '.join(set_clauses)}
        WHERE tma_id = :material_id
        '''
    )

    result = db.execute(sql, params)
    db.commit()
    return result.rowcount > 0

