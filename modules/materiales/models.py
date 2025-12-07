# modules/materiales/models.py
# -*- coding: utf-8 -*-
from pydantic import BaseModel
from typing import Optional
from decimal import Decimal


class TipoMaterialResponse(BaseModel):
    material_id: int
    nombre: str
    descripcion: Optional[str]
    precio_por_kg: Decimal
    color_hex: Optional[str]
    icono: Optional[str]
    estado: str


class TipoMaterialCreate(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    precio_por_kg: Decimal
    color_hex: Optional[str] = None
    icono: Optional[str] = None


class TipoMaterialUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    precio_por_kg: Optional[Decimal] = None
    color_hex: Optional[str] = None
    icono: Optional[str] = None
    estado: Optional[str] = None

