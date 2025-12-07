#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script rápido para verificar que todas las importaciones funcionan correctamente
"""

print("🔍 Verificando importaciones...")

try:
    print("  ✓ Importando FastAPI...")
    from fastapi import FastAPI
    
    print("  ✓ Importando core...")
    from core.config import settings
    from core.db import SessionLocal
    
    print("  ✓ Importando módulos de autenticación...")
    from modules.auth.router import router as auth_router
    
    print("  ✓ Importando módulos de centro de acopio...")
    from modules.centro_acopio.router import router as centro_acopio_router
    
    print("  ✓ Importando módulos de media...")
    from modules.media.router import router as media_router
    
    print("  ✓ Importando módulos de gamificación...")
    from modules.gamificacion.router import router as gamificacion_router
    
    print("  ✓ Importando módulos de reportes...")
    from modules.reportes.router import router as reportes_router
    
    print("  ✓ Importando módulos de usuarios...")
    from modules.usuarios.router import router as usuarios_router
    
    print("  ✓ Importando módulos de materiales...")
    from modules.materiales.router import router as materiales_router
    
    print("  ✓ Importando app principal...")
    from app import app
    
    print("\n✅ ¡Todas las importaciones funcionan correctamente!")
    print(f"✅ FastAPI app creada: {app.title}")
    print(f"✅ Routers incluidos: {len(app.routes)} rutas")
    
    # Listar todos los endpoints
    print("\n📋 Endpoints disponibles:")
    for route in app.routes:
        if hasattr(route, 'methods') and hasattr(route, 'path'):
            methods = ', '.join(route.methods)
            print(f"  {methods:15} {route.path}")
    
except ImportError as e:
    print(f"\n❌ Error de importación: {e}")
    exit(1)
except Exception as e:
    print(f"\n❌ Error inesperado: {e}")
    exit(1)

print("\n🎉 ¡Todo está listo para ejecutar!")

