# modules/media/router.py
# -*- coding: utf-8 -*-
from typing import Optional
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from pathlib import Path

from modules.media.models import UploadImageResponse
from modules.media.service import save_image, call_ia_image_endpoint


router = APIRouter(prefix="/media", tags=["Media"])


@router.post("/upload-image", response_model=UploadImageResponse)
async def upload_image(
    user_id: int = Form(...),
    campania_id: Optional[int] = Form(None),
    file: UploadFile = File(...),
):
    """
    Sube una imagen, la guarda en storage y llama al endpoint de IA para análisis.
    Retorna el resultado del análisis de IA.
    """
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="El archivo debe ser una imagen")

    # Leer contenido del archivo
    file_content = await file.read()

    # Guardar en storage
    dest_path = save_image(user_id, file_content, file.filename or "image.jpg")

    # Llamar a IA
    try:
        ia_result = await call_ia_image_endpoint(dest_path, user_id, campania_id)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Error llamando IA: {str(e)}")

    return UploadImageResponse(
        status="ok",
        stored_path=str(dest_path),
        ia_result=ia_result,
    )

