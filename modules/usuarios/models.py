# modules/usuarios/models.py
# -*- coding: utf-8 -*-
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UsuarioResponse(BaseModel):
    usuario_id: int
    tipo_usuario_id: int
    tipo_usuario_nombre: str
    asociacion_id: Optional[int]
    nombres: str
    apellidos: str
    telefono: str
    email: Optional[str]
    documento: Optional[str]
    foto_perfil: Optional[str]
    puntos_acumulados: int
    nivel_gamificacion: int
    estado: str


class UsuarioListResponse(BaseModel):
    usu_id: int
    tus_id: int
    asi_id: Optional[int]
    usu_nombres: str
    usu_apellidos: str
    usu_telefono: str
    usu_email: Optional[str]
    usu_puntos_acumulados: int
    estado: str

