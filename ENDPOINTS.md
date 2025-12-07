# Endpoints de la API EcoGiro

Documentación completa de todos los endpoints disponibles para el frontend.

## Base URL
```
http://localhost:8000
```

## Autenticación

### POST /auth/login
Login de usuario. Retorna información completa del usuario incluyendo rol e id.

**Request Body:**
```json
{
  "email": "usuario@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "user_id": 1,
  "rol": "CIUDADANO",
  "nombres": "Juan",
  "apellidos": "Pérez",
  "telefono": "3001234567",
  "puntos_acumulados": 150,
  "nivel_gamificacion": 3
}
```

---

## Centro de Acopio

### POST /centro-acopio/campanias
Crea una nueva campaña/tarea. Automáticamente envía notificaciones a recicladores y usuarios.

**Request Body:**
```json
{
  "centro_acopio_id": 2,
  "objetivo": "Recuperar PET limpio",
  "descripcion": "Campaña para recolectar botellas PET transparentes",
  "promesa_precio": 500.0,
  "fecha_maxima": "2025-12-31T23:59:59",
  "material_id": 1
}
```

**Response:**
```json
{
  "tarea_id": 1,
  "centro_acopio_id": 2,
  "objetivo": "Recuperar PET limpio",
  "descripcion": "Campaña para recolectar botellas PET transparentes",
  "promesa_precio": 500.0,
  "fecha_maxima": "2025-12-31T23:59:59",
  "estado": "PENDIENTE",
  "material_id": 1
}
```

### GET /centro-acopio/campanias
Lista todas las campañas, opcionalmente filtradas por centro de acopio.

**Query Parameters:**
- `centro_acopio_id` (opcional): Filtrar por centro de acopio

**Response:**
```json
[
  {
    "tca_id": 1,
    "tca_creador_id": 2,
    "tca_asignado_id": null,
    "tca_objetivo": "Recuperar PET limpio",
    "tca_descripcion": "Campaña para recolectar botellas PET",
    "tca_promesa_precio": 500.0,
    "tca_fecha_maxima": "2025-12-31T23:59:59",
    "tca_estado": "PENDIENTE",
    "fecha_creacion": "2025-01-15T10:00:00"
  }
]
```

### GET /centro-acopio/campanias/{tarea_id}
Obtiene una campaña específica por su ID.

### PATCH /centro-acopio/campanias/{tarea_id}
Actualiza una campaña existente.

**Request Body:**
```json
{
  "objetivo": "Nuevo objetivo",
  "estado": "EN_PROCESO"
}
```

---

## Media / Imágenes

### POST /media/upload-image
Sube una imagen, la guarda en storage y llama automáticamente al endpoint de IA para análisis.

**Form Data:**
- `user_id` (int, requerido): ID del usuario
- `campania_id` (int, opcional): ID de la campaña relacionada
- `file` (file, requerido): Archivo de imagen

**Response:**
```json
{
  "status": "ok",
  "stored_path": "./storage/user_1/abc123.jpg",
  "ia_result": {
    "material_detectado": "PET",
    "confianza": 0.95,
    "cantidad_kg": 2.5
  }
}
```

---

## Gamificación

### POST /gamificacion/evento
Registra un evento de gamificación y actualiza automáticamente los puntos del usuario.

**Request Body:**
```json
{
  "usuario_id": 7,
  "accion": "reporte_creado",
  "puntos_otorgados": 50,
  "descripcion": "Entrega de PET limpio"
}
```

**Response:**
```json
{
  "evento_id": 1,
  "usuario_id": 7,
  "accion": "reporte_creado",
  "puntos_otorgados": 50,
  "descripcion": "Entrega de PET limpio",
  "fecha": "2025-01-15T10:00:00"
}
```

### GET /gamificacion/{usuario_id}
Obtiene el resumen completo de gamificación de un usuario.

**Response:**
```json
{
  "usuario_id": 7,
  "total_puntos": 150,
  "nivel_gamificacion": 3,
  "eventos": [
    {
      "evento_id": 1,
      "usuario_id": 7,
      "accion": "reporte_creado",
      "puntos_otorgados": 50,
      "descripcion": "Entrega de PET limpio",
      "fecha": "2025-01-15T10:00:00"
    }
  ]
}
```

---

## Reportes de Residuos

### POST /reportes/
Crea un nuevo reporte de residuos.

**Request Body:**
```json
{
  "usuario_ciudadano_id": 7,
  "tipo_material_id": 1,
  "cantidad_kg": 2.5,
  "foto_url": "https://example.com/foto.jpg",
  "foto_descripcion": "Botellas PET limpias",
  "ubicacion_lat": 4.6097,
  "ubicacion_lng": -74.0817,
  "direccion_texto": "Calle 123, Bogotá",
  "ia_confianza": 0.95
}
```

**Response:**
```json
{
  "reporte_id": 1,
  "usuario_ciudadano_id": 7,
  "usuario_reciclador_id": null,
  "tipo_material_id": 1,
  "cantidad_kg": 2.5,
  "foto_url": "https://example.com/foto.jpg",
  "foto_descripcion": "Botellas PET limpias",
  "ubicacion_lat": 4.6097,
  "ubicacion_lng": -74.0817,
  "direccion_texto": "Calle 123, Bogotá",
  "ia_confianza": 0.95,
  "estado": "PENDIENTE",
  "fecha_reporte": "2025-01-15T10:00:00",
  "puntos_otorgados": 0
}
```

### GET /reportes/
Lista reportes, opcionalmente filtrados.

**Query Parameters:**
- `usuario_id` (opcional): Filtrar por usuario (ciudadano o reciclador)
- `estado` (opcional): Filtrar por estado (PENDIENTE, ASIGNADO, EN_CAMINO, RECOGIDO, VALIDADO)

### GET /reportes/{reporte_id}
Obtiene un reporte específico por su ID.

### PATCH /reportes/{reporte_id}
Actualiza un reporte existente.

**Request Body:**
```json
{
  "usuario_reciclador_id": 4,
  "estado": "ASIGNADO",
  "puntos_otorgados": 50
}
```

---

## Usuarios

### GET /usuarios/
Lista usuarios, opcionalmente filtrados.

**Query Parameters:**
- `tipo_usuario` (opcional): CIUDADANO, RECICLADOR, CENTRO_ACOPIO, ADMIN_SINDICAL
- `estado` (opcional): ACTIVO, INACTIVO, PENDIENTE

**Response:**
```json
[
  {
    "usu_id": 7,
    "tus_id": 1,
    "asi_id": null,
    "usu_nombres": "Juan",
    "usu_apellidos": "Pérez",
    "usu_telefono": "3001234567",
    "usu_email": "juan@example.com",
    "usu_puntos_acumulados": 150,
    "estado": "ACTIVO"
  }
]
```

### GET /usuarios/{usuario_id}
Obtiene información completa de un usuario.

**Response:**
```json
{
  "usuario_id": 7,
  "tipo_usuario_id": 1,
  "tipo_usuario_nombre": "CIUDADANO",
  "asociacion_id": null,
  "nombres": "Juan",
  "apellidos": "Pérez",
  "telefono": "3001234567",
  "email": "juan@example.com",
  "documento": "1234567890",
  "foto_perfil": "https://example.com/foto.jpg",
  "puntos_acumulados": 150,
  "nivel_gamificacion": 3,
  "estado": "ACTIVO"
}
```

---

## Tipos de Material

### GET /materiales/
Lista todos los tipos de material.

**Query Parameters:**
- `estado` (opcional): ACTIVO o INACTIVO

**Response:**
```json
[
  {
    "material_id": 1,
    "nombre": "Plástico PET",
    "descripcion": "Botellas de plástico PET",
    "precio_por_kg": 500.0,
    "color_hex": "#00FF00",
    "icono": "pet-icon",
    "estado": "ACTIVO"
  }
]
```

### GET /materiales/{material_id}
Obtiene un tipo de material específico.

### POST /materiales/
Crea un nuevo tipo de material.

**Request Body:**
```json
{
  "nombre": "Cartón",
  "descripcion": "Cajas de cartón",
  "precio_por_kg": 300.0,
  "color_hex": "#8B4513",
  "icono": "cardboard-icon"
}
```

### PATCH /materiales/{material_id}
Actualiza un tipo de material existente.

---

## Utilidades

### GET /
Endpoint raíz con información de la API.

### GET /health
Endpoint de salud del servicio.

### GET /config
Vista rápida de configuración (sin contraseñas).

---

## Notas Importantes

1. **Autenticación**: El campo `usu_password` no existe en la tabla `rcl_usuarios` según el esquema SQL. Necesitarás agregarlo o implementar otro método de autenticación.

2. **Notificaciones**: Cuando se crea una campaña, automáticamente se envían:
   - Mensajes por Telegram a todos los recicladores activos
   - Webhooks a usuarios con webhook configurado (requiere agregar campo `usu_webhook_url`)

3. **Gamificación**: Los puntos se actualizan automáticamente en la tabla `rcl_usuarios` cuando se registra un evento.

4. **Reportes**: Los reportes pueden tener estados: PENDIENTE, ASIGNADO, EN_CAMINO, RECOGIDO, VALIDADO.

