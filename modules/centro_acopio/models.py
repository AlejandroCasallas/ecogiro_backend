# modules/centro_acopio/models.py
# -*- coding: utf-8 -*-
from typing import Optional
from pydantic import BaseModel
from datetime import datetime


class CampaniaCreate(BaseModel):
    centro_acopio_id: int
    objetivo: str
    descripcion: str
    promesa_precio: float
    fecha_maxima: datetime
    material_id: Optional[int] = None


class CampaniaResponse(BaseModel):
    tarea_id: int
    centro_acopio_id: int
    objetivo: str
    descripcion: str
    promesa_precio: float
    fecha_maxima: datetime
    estado: str
    material_id: Optional[int] = None


class CampaniaUpdate(BaseModel):
    objetivo: Optional[str] = None
    descripcion: Optional[str] = None
    promesa_precio: Optional[float] = None
    fecha_maxima: Optional[datetime] = None
    estado: Optional[str] = None


class CampaniaListResponse(BaseModel):
    tca_id: int
    tca_creador_id: int
    tca_asignado_id: Optional[int]
    tca_objetivo: str
    tca_descripcion: str
    tca_promesa_precio: float
    tca_fecha_maxima: datetime
    tca_estado: str
    fecha_creacion: datetime

