# modules/reportes/models.py
# -*- coding: utf-8 -*-
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from decimal import Decimal


class ReporteCreate(BaseModel):
    usuario_ciudadano_id: int
    tipo_material_id: int
    cantidad_kg: Decimal
    foto_url: Optional[str] = None
    foto_descripcion: str
    ubicacion_lat: Optional[Decimal] = None
    ubicacion_lng: Optional[Decimal] = None
    direccion_texto: Optional[str] = None
    ia_confianza: Optional[Decimal] = None


class ReporteResponse(BaseModel):
    reporte_id: int
    usuario_ciudadano_id: int
    usuario_reciclador_id: Optional[int]
    tipo_material_id: int
    cantidad_kg: Decimal
    foto_url: Optional[str]
    foto_descripcion: str
    ubicacion_lat: Optional[Decimal]
    ubicacion_lng: Optional[Decimal]
    direccion_texto: Optional[str]
    ia_confianza: Optional[Decimal]
    estado: str
    fecha_reporte: datetime
    puntos_otorgados: int


class ReporteUpdate(BaseModel):
    usuario_reciclador_id: Optional[int] = None
    estado: Optional[str] = None
    puntos_otorgados: Optional[int] = None


class ReporteListResponse(BaseModel):
    rre_id: int
    usu_ciudadano_id: int
    usu_reciclador_id: Optional[int]
    tma_id: int
    rre_cantidad_kg: Decimal
    rre_foto_url: Optional[str]
    rre_foto_descripcion: str
    rre_ubicacion_lat: Optional[Decimal]
    rre_ubicacion_lng: Optional[Decimal]
    rre_direccion_texto: Optional[str]
    rre_estado: str
    rre_fecha_reporte: datetime
    rre_puntos_otorgados: int

