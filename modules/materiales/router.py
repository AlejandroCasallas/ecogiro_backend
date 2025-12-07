# modules/materiales/router.py
# -*- coding: utf-8 -*-
from typing import Optional, List
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session

from core.db import SessionLocal
from modules.materiales.models import (
    TipoMaterialResponse,
    TipoMaterialCreate,
    TipoMaterialUpdate,
)
from modules.materiales.db import (
    db_get_material,
    db_list_materiales,
    db_insert_material,
    db_update_material,
)


router = APIRouter(prefix="/materiales", tags=["Tipos de Material"])


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=List[TipoMaterialResponse])
def listar_materiales(
    estado: Optional[str] = Query(None, description="ACTIVO o INACTIVO"),
    db: Session = Depends(get_db),
):
    """Lista todos los tipos de material"""
    materiales = db_list_materiales(db, estado)
    return [
        TipoMaterialResponse(
            material_id=m["tma_id"],
            nombre=m["tma_nombre"],
            descripcion=m["tma_descripcion"],
            precio_por_kg=m["tma_precio_por_kg"],
            color_hex=m["tma_color_hex"],
            icono=m["tma_icono"],
            estado=m["estado"],
        )
        for m in materiales
    ]


@router.get("/{material_id}", response_model=TipoMaterialResponse)
def obtener_material(material_id: int, db: Session = Depends(get_db)):
    """Obtiene un tipo de material por su ID"""
    material = db_get_material(db, material_id)
    if not material:
        raise HTTPException(status_code=404, detail="Material no encontrado")

    return TipoMaterialResponse(
        material_id=material["tma_id"],
        nombre=material["tma_nombre"],
        descripcion=material["tma_descripcion"],
        precio_por_kg=material["tma_precio_por_kg"],
        color_hex=material["tma_color_hex"],
        icono=material["tma_icono"],
        estado=material["estado"],
    )


@router.post("/", response_model=TipoMaterialResponse)
def crear_material(data: TipoMaterialCreate, db: Session = Depends(get_db)):
    """Crea un nuevo tipo de material"""
    material_id = db_insert_material(db, data)
    material = db_get_material(db, material_id)
    if not material:
        raise HTTPException(status_code=404, detail="Material no encontrado")

    return TipoMaterialResponse(
        material_id=material["tma_id"],
        nombre=material["tma_nombre"],
        descripcion=material["tma_descripcion"],
        precio_por_kg=material["tma_precio_por_kg"],
        color_hex=material["tma_color_hex"],
        icono=material["tma_icono"],
        estado=material["estado"],
    )


@router.patch("/{material_id}", response_model=TipoMaterialResponse)
def actualizar_material(
    material_id: int,
    data: TipoMaterialUpdate,
    db: Session = Depends(get_db),
):
    """Actualiza un tipo de material existente"""
    updates = data.dict(exclude_unset=True)
    if not updates:
        raise HTTPException(status_code=400, detail="No hay campos para actualizar")

    success = db_update_material(db, material_id, updates)
    if not success:
        raise HTTPException(status_code=404, detail="Material no encontrado")

    material = db_get_material(db, material_id)
    return TipoMaterialResponse(
        material_id=material["tma_id"],
        nombre=material["tma_nombre"],
        descripcion=material["tma_descripcion"],
        precio_por_kg=material["tma_precio_por_kg"],
        color_hex=material["tma_color_hex"],
        icono=material["tma_icono"],
        estado=material["estado"],
    )

