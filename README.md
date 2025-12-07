# EcoGiro Backend MVP

Backend completo en FastAPI que incluye todos los módulos necesarios para el sistema EcoGiro:

## Módulos Implementados

1. **Módulo de Login** - Autenticación de usuarios que retorna `rol` e `id` del usuario
2. **Módulo de Centro de Acopio** - Registro de campañas o tareas con toda la información necesaria
3. **Módulo de Subida de Imágenes** - Permite subir imágenes, guardarlas en storage local y llamar automáticamente al endpoint de IA para análisis
4. **Módulo de Notificaciones** - Sistema dual de notificaciones:
   - **Telegram**: Envía mensajes a recicladores (usando su teléfono de la BD) cuando se crea una campaña
   - **Webhooks**: Envía webhooks POST a usuarios que tienen webhook configurado para avisar sobre dobles puntos por material
5. **Módulo de Gamificación** - Sistema completo para registrar eventos de puntos y consultar resumen de puntos por usuario

## Requisitos

- **Python 3.8+** (mínimo requerido)
- **Python 3.11+** (recomendado para mejor rendimiento)
  
  Ver `REQUISITOS_PYTHON.md` para más detalles sobre compatibilidad.
- Un servidor MySQL accesible con la base de datos `ecogiro`.
- Bot de Telegram creado y token configurado.
- Un servicio de IA expuesto en `IA_IMAGE_ENDPOINT` que reciba una imagen y devuelva JSON.
- Campo `usu_webhook_url` en la tabla `rcl_usuarios` (ejecutar `sql/add_webhook_field.sql` si no existe).

## Instalación

```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Copiar `.env.example` a `.env` y ajustar según tu entorno:

```bash
cp .env.example .env
nano .env
```

## Ejecución

```bash
uvicorn app:app --reload
```

La API estará disponible en `http://127.0.0.1:8000`.

## Endpoints principales

### Autenticación
- `POST /auth/login` – Login de usuario. Recibe `{ "email", "password" }` y retorna `{ "user_id", "rol" }`

### Centro de Acopio
- `POST /centro-acopio/campanias` – Crea una campaña/tarea. Recibe:
  ```json
  {
    "centro_acopio_id": 2,
    "objetivo": "Recuperar PET limpio",
    "descripcion": "Campaña para recolectar botellas PET",
    "material": "PET",
    "promesa_precio": 500.0,
    "fecha_maxima": "2025-12-31"
  }
  ```
  Automáticamente envía:
  - Telegram a todos los recicladores activos
  - Webhooks a usuarios con webhook configurado sobre dobles puntos

### Media/Imágenes
- `POST /media/upload-image` – Sube una imagen. Form-data con:
  - `user_id` (requerido)
  - `campania_id` (opcional)
  - `file` (archivo de imagen)
  
  La imagen se guarda en storage y automáticamente se llama al endpoint de IA para análisis.

### Gamificación
- `POST /gamificacion/evento` – Registra un evento de gamificación. Recibe:
  ```json
  {
    "usuario_id": 7,
    "puntos": 50,
    "motivo": "Entrega de PET limpio"
  }
  ```
- `GET /gamificacion/{usuario_id}` – Obtiene el resumen total de puntos de un usuario

### Utilidades
- `GET /health` – Ping básico de salud del servicio
- `GET /config` – Vista rápida de configuración (sin contraseñas)

## Configuración de Webhooks

Para que los usuarios reciban webhooks sobre campañas con dobles puntos, necesitas:

1. Agregar el campo `usu_webhook_url` a la tabla `rcl_usuarios`:
   ```bash
   mysql -u root -p ecogiro < sql/add_webhook_field.sql
   ```

2. Actualizar los usuarios con sus URLs de webhook:
   ```sql
   UPDATE rcl_usuarios 
   SET usu_webhook_url = 'https://tu-dominio.com/webhook' 
   WHERE usu_id = 7;
   ```

El webhook recibirá un POST con el siguiente payload:
```json
{
  "tipo": "campana_doble_puntos",
  "mensaje": "🎉 ¡Nueva campaña con DOBLE PUNTOS! 🎉",
  "material": "PET",
  "descripcion": "Campaña para recolectar botellas PET",
  "objetivo": "Recuperar PET limpio",
  "promesa_precio": 500.0,
  "fecha_maxima": "2025-12-31",
  "campania_id": 1
}
```
