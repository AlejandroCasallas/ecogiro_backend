# modules/usuarios/db.py
# -*- coding: utf-8 -*-
from typing import List, Optional
from sqlalchemy import text
from sqlalchemy.orm import Session


def db_get_usuario(db: Session, usuario_id: int) -> Optional[dict]:
    """Obtiene un usuario por su ID con información del tipo de usuario"""
    sql = text(
        '''
        SELECT 
            u.usu_id,
            u.tus_id,
            tu.tus_nombre AS tipo_usuario_nombre,
            u.asi_id,
            u.usu_nombres,
            u.usu_apellidos,
            u.usu_telefono,
            u.usu_email,
            u.usu_documento,
            u.usu_foto_perfil,
            u.usu_puntos_acumulados,
            u.usu_nivel_gamificacion,
            u.estado
        FROM rcl_usuarios u
        INNER JOIN rcl_tipos_usuario tu ON u.tus_id = tu.tus_id
        WHERE u.usu_id = :usuario_id
        '''
    )
    row = db.execute(sql, {"usuario_id": usuario_id}).mappings().first()
    return dict(row) if row else None


def db_list_usuarios(
    db: Session,
    tipo_usuario: Optional[str] = None,
    estado: Optional[str] = None,
) -> List[dict]:
    """Lista usuarios, opcionalmente filtrados por tipo o estado"""
    conditions = []
    params = {}

    if tipo_usuario:
        conditions.append("tu.tus_nombre = :tipo_usuario")
        params["tipo_usuario"] = tipo_usuario

    if estado:
        conditions.append("u.estado = :estado")
        params["estado"] = estado

    where_clause = " AND ".join(conditions) if conditions else "1=1"

    sql = text(
        f'''
        SELECT 
            u.usu_id,
            u.tus_id,
            u.asi_id,
            u.usu_nombres,
            u.usu_apellidos,
            u.usu_telefono,
            u.usu_email,
            u.usu_puntos_acumulados,
            u.estado
        FROM rcl_usuarios u
        INNER JOIN rcl_tipos_usuario tu ON u.tus_id = tu.tus_id
        WHERE {where_clause}
        ORDER BY u.usu_nombres, u.usu_apellidos
        '''
    )

    rows = db.execute(sql, params).mappings().all()
    return [dict(row) for row in rows]

