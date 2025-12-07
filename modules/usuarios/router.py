# modules/usuarios/router.py
# -*- coding: utf-8 -*-
from typing import Optional, List
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session

from core.db import SessionLocal
from modules.usuarios.models import UsuarioResponse, UsuarioListResponse
from modules.usuarios.db import db_get_usuario, db_list_usuarios


router = APIRouter(prefix="/usuarios", tags=["Usuarios"])


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=List[UsuarioListResponse])
def listar_usuarios(
    tipo_usuario: Optional[str] = Query(None, description="CIUDADANO, RECICLADOR, CENTRO_ACOPIO, etc."),
    estado: Optional[str] = Query(None, description="ACTIVO, INACTIVO, PENDIENTE"),
    db: Session = Depends(get_db),
):
    """Lista usuarios, opcionalmente filtrados por tipo o estado"""
    usuarios = db_list_usuarios(db, tipo_usuario, estado)
    return [UsuarioListResponse(**u) for u in usuarios]


@router.get("/{usuario_id}", response_model=UsuarioResponse)
def obtener_usuario(usuario_id: int, db: Session = Depends(get_db)):
    """Obtiene un usuario por su ID con información completa"""
    usuario = db_get_usuario(db, usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    return UsuarioResponse(
        usuario_id=usuario["usu_id"],
        tipo_usuario_id=usuario["tus_id"],
        tipo_usuario_nombre=usuario["tipo_usuario_nombre"],
        asociacion_id=usuario["asi_id"],
        nombres=usuario["usu_nombres"],
        apellidos=usuario["usu_apellidos"],
        telefono=usuario["usu_telefono"],
        email=usuario["usu_email"],
        documento=usuario["usu_documento"],
        foto_perfil=usuario["usu_foto_perfil"],
        puntos_acumulados=usuario["usu_puntos_acumulados"],
        nivel_gamificacion=usuario["usu_nivel_gamificacion"],
        estado=usuario["estado"],
    )

