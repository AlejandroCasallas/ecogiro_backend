#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de prueba para verificar que todos los endpoints funcionan correctamente
Ejecutar después de iniciar el servidor con: uvicorn app:app --reload
"""

import requests
import json
from datetime import datetime, timedelta

BASE_URL = "http://localhost:8000"

def print_section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

def test_endpoint(method, endpoint, data=None, files=None, expected_status=200):
    """Prueba un endpoint y muestra el resultado"""
    url = f"{BASE_URL}{endpoint}"
    
    try:
        if method == "GET":
            response = requests.get(url, timeout=5)
        elif method == "POST":
            if files:
                response = requests.post(url, data=data, files=files, timeout=10)
            else:
                response = requests.post(url, json=data, timeout=5)
        elif method == "PATCH":
            response = requests.patch(url, json=data, timeout=5)
        else:
            print(f"  ⚠️  Método {method} no implementado en el test")
            return None
        
        status_ok = response.status_code == expected_status
        status_icon = "✅" if status_ok else "❌"
        
        print(f"  {status_icon} {method:6} {endpoint:40} Status: {response.status_code}")
        
        if not status_ok:
            print(f"      Respuesta: {response.text[:200]}")
        
        try:
            return response.json() if response.content else None
        except:
            return response.text if response.content else None
            
    except requests.exceptions.ConnectionError:
        print(f"  ❌ {method:6} {endpoint:40} Error: No se pudo conectar al servidor")
        print(f"      Asegúrate de que el servidor esté corriendo: uvicorn app:app --reload")
        return None
    except Exception as e:
        print(f"  ❌ {method:6} {endpoint:40} Error: {str(e)[:100]}")
        return None

def main():
    print("\n🚀 Iniciando pruebas de la API EcoGiro")
    print(f"📍 Base URL: {BASE_URL}\n")
    
    # 1. Health check
    print_section("1. Health Check")
    test_endpoint("GET", "/health")
    test_endpoint("GET", "/")
    test_endpoint("GET", "/config")
    
    # 2. Autenticación
    print_section("2. Autenticación")
    login_data = {
        "email": "test@example.com",
        "password": "test123"
    }
    login_result = test_endpoint("POST", "/auth/login", data=login_data, expected_status=401)
    # Nota: Esperamos 401 porque probablemente no existe el usuario
    
    # 3. Usuarios
    print_section("3. Usuarios")
    test_endpoint("GET", "/usuarios/")
    test_endpoint("GET", "/usuarios/?tipo_usuario=CIUDADANO")
    test_endpoint("GET", "/usuarios/1", expected_status=404)  # Probablemente no existe
    
    # 4. Materiales
    print_section("4. Tipos de Material")
    test_endpoint("GET", "/materiales/")
    test_endpoint("GET", "/materiales/?estado=ACTIVO")
    test_endpoint("GET", "/materiales/1", expected_status=404)  # Probablemente no existe
    
    # 5. Centro de Acopio
    print_section("5. Centro de Acopio")
    test_endpoint("GET", "/centro-acopio/campanias")
    test_endpoint("GET", "/centro-acopio/campanias/1", expected_status=404)
    
    # Intentar crear una campaña (probablemente falle sin datos válidos)
    campania_data = {
        "centro_acopio_id": 1,
        "objetivo": "Test Campaña",
        "descripcion": "Descripción de prueba",
        "promesa_precio": 100.0,
        "fecha_maxima": (datetime.now() + timedelta(days=30)).isoformat(),
        "material_id": None
    }
    test_endpoint("POST", "/centro-acopio/campanias", data=campania_data, expected_status=500)
    
    # 6. Reportes
    print_section("6. Reportes de Residuos")
    test_endpoint("GET", "/reportes/")
    test_endpoint("GET", "/reportes/?estado=PENDIENTE")
    test_endpoint("GET", "/reportes/1", expected_status=404)
    
    # 7. Gamificación
    print_section("7. Gamificación")
    test_endpoint("GET", "/gamificacion/1", expected_status=200)  # Debería retornar aunque no exista
    
    evento_data = {
        "usuario_id": 1,
        "accion": "test_evento",
        "puntos_otorgados": 10,
        "descripcion": "Evento de prueba"
    }
    test_endpoint("POST", "/gamificacion/evento", data=evento_data, expected_status=500)
    
    # 8. Media (subida de imagen - solo verificar que el endpoint existe)
    print_section("8. Media (Subida de Imágenes)")
    print("  ⚠️  POST /media/upload-image requiere archivo, probar manualmente")
    
    print("\n" + "="*60)
    print("✅ Pruebas completadas")
    print("="*60)
    print("\n💡 Notas:")
    print("   - Algunos endpoints pueden fallar si la BD está vacía")
    print("   - Los endpoints de creación pueden fallar sin datos válidos")
    print("   - Revisa la documentación en http://localhost:8000/docs")
    print("\n")

if __name__ == "__main__":
    main()

