# modules/gamificacion/models.py
# -*- coding: utf-8 -*-
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional


class GamificacionEventoCreate(BaseModel):
    usuario_id: int
    accion: str  # reporte_creado, recogida_validada, etc.
    puntos_otorgados: int
    descripcion: Optional[str] = None


class GamificacionEventoResponse(BaseModel):
    evento_id: int
    usuario_id: int
    accion: str
    puntos_otorgados: int
    descripcion: Optional[str]
    fecha: datetime


class GamificacionResumen(BaseModel):
    usuario_id: int
    total_puntos: int
    nivel_gamificacion: int
    eventos: List[GamificacionEventoResponse]

