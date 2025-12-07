# modules/media/service.py
# -*- coding: utf-8 -*-
import os
import uuid
from pathlib import Path
from typing import Optional
import httpx

from core.config import settings


STORAGE_DIR_PATH = Path(settings.STORAGE_DIR)
STORAGE_DIR_PATH.mkdir(parents=True, exist_ok=True)


async def call_ia_image_endpoint(
    file_path: Path, user_id: int, campania_id: Optional[int] = None
) -> dict:
    """Llama al endpoint de IA para analizar la imagen"""
    async with httpx.AsyncClient(timeout=20.0) as client:
        with file_path.open("rb") as f:
            files = {"file": (file_path.name, f, "image/jpeg")}
            data = {"user_id": str(user_id)}
            if campania_id is not None:
                data["campaign_id"] = str(campania_id)

            resp = await client.post(settings.IA_IMAGE_ENDPOINT, data=data, files=files)
            resp.raise_for_status()
            return resp.json()


def save_image(user_id: int, file_content: bytes, filename: str) -> Path:
    """Guarda una imagen en el storage"""
    user_dir = STORAGE_DIR_PATH / f"user_{user_id}"
    user_dir.mkdir(parents=True, exist_ok=True)

    ext = os.path.splitext(filename)[1] or ".jpg"
    unique_filename = f"{uuid.uuid4().hex}{ext}"
    dest_path = user_dir / unique_filename

    with dest_path.open("wb") as f:
        f.write(file_content)

    return dest_path

