# app.py
# -*- coding: utf-8 -*-

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings

# Importar routers de todos los módulos
from modules.auth.router import router as auth_router
from modules.centro_acopio.router import router as centro_acopio_router
from modules.media.router import router as media_router
from modules.gamificacion.router import router as gamificacion_router
from modules.reportes.router import router as reportes_router
from modules.usuarios.router import router as usuarios_router
from modules.materiales.router import router as materiales_router


app = FastAPI(
    title="EcoGiro Backend API",
    version="1.0.0",
    description="API completa para el sistema EcoGiro - Gestión de reciclaje y gamificación",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir todos los routers
app.include_router(auth_router)
app.include_router(centro_acopio_router)
app.include_router(media_router)
app.include_router(gamificacion_router)
app.include_router(reportes_router)
app.include_router(usuarios_router)
app.include_router(materiales_router)


@app.get("/")
def root():
    """Endpoint raíz con información de la API"""
    return {
        "message": "EcoGiro Backend API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health():
    """Endpoint de salud del servicio"""
    return {"status": "ok", "service": "EcoGiro Backend"}


@app.get("/config")
def config_preview():
    """Vista rápida de configuración (sin contraseñas)"""
    return {
        "mysql": {
            "host": settings.MYSQL_HOST,
            "port": settings.MYSQL_PORT,
            "db": settings.MYSQL_DB,
            "user": settings.MYSQL_USER,
        },
        "ia_image_endpoint": settings.IA_IMAGE_ENDPOINT,
        "storage_dir": settings.STORAGE_DIR,
    }
