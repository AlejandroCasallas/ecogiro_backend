# modules/auth/models.py
# -*- coding: utf-8 -*-
from pydantic import BaseModel


class LoginRequest(BaseModel):
    email: str
    password: str


class LoginResponse(BaseModel):
    user_id: int
    rol: str
    nombres: str
    apellidos: str
    telefono: str
    puntos_acumulados: int
    nivel_gamificacion: int

