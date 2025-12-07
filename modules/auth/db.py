# modules/auth/db.py
# -*- coding: utf-8 -*-
from typing import Optional
from sqlalchemy import text
from sqlalchemy.orm import Session


def db_login_user(db: Session, email: str, password: str) -> Optional[dict]:
    """
    Autentica un usuario por email y password.
    Nota: La tabla rcl_usuarios no tiene campo usu_password en el esquema real.
    Si necesitas autenticación, deberás agregar este campo o usar otro método.
    Por ahora, solo valida por email y estado.
    """
    sql = text(
        '''
        SELECT 
            u.usu_id,
            u.usu_nombres,
            u.usu_apellidos,
            u.usu_telefono,
            u.usu_puntos_acumulados,
            u.usu_nivel_gamificacion,
            tu.tus_nombre AS rol
        FROM rcl_usuarios u
        INNER JOIN rcl_tipos_usuario tu ON u.tus_id = tu.tus_id
        WHERE u.usu_email = :email
          AND u.estado = 'ACTIVO'
        LIMIT 1
        '''
    )
    row = db.execute(sql, {"email": email}).mappings().first()
    if not row:
        return None
    
    # TODO: Implementar validación de password cuando se agregue el campo a la BD
    # Por ahora, se valida solo por email y estado activo
    
    return {
        "user_id": row["usu_id"],
        "rol": row["rol"],
        "nombres": row["usu_nombres"],
        "apellidos": row["usu_apellidos"],
        "telefono": row["usu_telefono"],
        "puntos_acumulados": row["usu_puntos_acumulados"],
        "nivel_gamificacion": row["usu_nivel_gamificacion"],
    }

