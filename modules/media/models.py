# modules/media/models.py
# -*- coding: utf-8 -*-
from pydantic import BaseModel
from typing import Optional, Any


class UploadImageResponse(BaseModel):
    status: str
    stored_path: str
    reporte_id: Optional[int] = None
    ia_result: Any

