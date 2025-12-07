# 🧪 Cómo Probar el Backend EcoGiro

Guía rápida para probar que todo funciona correctamente.

## Opción 1: Prueba Rápida (Recomendada)

### Paso 1: Verificar Importaciones
```bash
python3 check_imports.py
```

Esto verifica que:
- ✅ Todas las dependencias están instaladas
- ✅ Todos los módulos se importan correctamente
- ✅ La aplicación FastAPI se crea sin errores
- ✅ Todos los routers están incluidos

### Paso 2: Iniciar el Servidor
```bash
uvicorn app:app --reload
```

Deberías ver algo como:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Paso 3: Verificar que Funciona
Abre en tu navegador:
- **Documentación interactiva**: http://localhost:8000/docs
- **Health check**: http://localhost:8000/health
- **Info de la API**: http://localhost:8000/

### Paso 4: Probar Endpoints (Opcional)
En otra terminal:
```bash
python3 test_api.py
```

Esto probará todos los endpoints automáticamente.

---

## Opción 2: Prueba Completa Automática

Ejecuta el script completo que hace todo automáticamente:

```bash
./test_completo.sh
```

Este script:
1. ✅ Verifica Python
2. ✅ Crea/activa entorno virtual
3. ✅ Instala dependencias
4. ✅ Verifica configuración (.env)
5. ✅ Verifica importaciones
6. ✅ Inicia el servidor
7. ✅ Ejecuta pruebas de endpoints
8. ✅ Muestra resultados

---

## Opción 3: Prueba Manual con Documentación Interactiva

### 1. Iniciar el servidor
```bash
uvicorn app:app --reload
```

### 2. Abrir documentación
Abre http://localhost:8000/docs en tu navegador.

### 3. Probar endpoints
- Haz clic en cualquier endpoint
- Haz clic en "Try it out"
- Completa los datos necesarios
- Haz clic en "Execute"
- Revisa la respuesta

---

## Verificación Rápida de Endpoints Clave

### 1. Health Check
```bash
curl http://localhost:8000/health
```
**Esperado**: `{"status":"ok","service":"EcoGiro Backend"}`

### 2. Listar Usuarios
```bash
curl http://localhost:8000/usuarios/
```
**Esperado**: Lista de usuarios (puede estar vacía)

### 3. Listar Materiales
```bash
curl http://localhost:8000/materiales/
```
**Esperado**: Lista de materiales (puede estar vacía)

### 4. Listar Campañas
```bash
curl http://localhost:8000/centro-acopio/campanias
```
**Esperado**: Lista de campañas (puede estar vacía)

### 5. Gamificación
```bash
curl http://localhost:8000/gamificacion/1
```
**Esperado**: Resumen de gamificación (aunque el usuario no exista, debería retornar estructura válida)

---

## Solución de Problemas

### Error: "ModuleNotFoundError"
```bash
# Instala las dependencias
pip install -r requirements.txt
```

### Error: "No module named 'core'"
Asegúrate de estar en el directorio raíz del proyecto:
```bash
cd /home/andriely/Proyects/ecogiro-backend2
```

### Error: "Could not connect to MySQL"
1. Verifica que MySQL esté corriendo
2. Verifica el archivo `.env` con las credenciales correctas
3. Verifica que la base de datos `ecogiro` exista

### Error: "Table doesn't exist"
Ejecuta el script SQL para crear las tablas:
```bash
mysql -u root -p ecogiro < ecogiro.sql
```

### El servidor no inicia
Revisa los logs en la terminal. Los errores más comunes:
- Puerto 8000 ya en uso: Cambia el puerto con `--port 8001`
- Error de conexión a BD: Revisa `.env`
- Error de importación: Ejecuta `python3 check_imports.py`

---

## Checklist de Verificación

Antes de probar, asegúrate de tener:

- [ ] Python 3.11+ instalado
- [ ] Dependencias instaladas (`pip install -r requirements.txt`)
- [ ] Archivo `.env` configurado con tus credenciales
- [ ] Base de datos MySQL corriendo
- [ ] Base de datos `ecogiro` creada
- [ ] Tablas creadas (ejecutar `ecogiro.sql`)

---

## Próximos Pasos Después de Probar

1. **Si todo funciona**: ¡Excelente! Puedes empezar a usar la API
2. **Si hay errores**: Revisa la sección "Solución de Problemas" arriba
3. **Para desarrollo**: Usa `uvicorn app:app --reload` para recarga automática
4. **Para producción**: Usa un servidor WSGI como Gunicorn con Uvicorn workers

---

## Endpoints de Prueba Rápida

Una vez que el servidor esté corriendo, prueba estos endpoints en tu navegador:

- http://localhost:8000/health
- http://localhost:8000/docs (documentación interactiva)
- http://localhost:8000/redoc (documentación alternativa)

¡Listo para probar! 🚀

