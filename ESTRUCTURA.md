# Estructura del Proyecto EcoGiro Backend

## Organización Modular

El proyecto está organizado en módulos independientes dentro de la carpeta `modules/`:

```
ecogiro-backend2/
├── app.py                          # Aplicación principal FastAPI
├── core/                           # Configuración core
│   ├── __init__.py
│   ├── config.py                   # Configuración desde .env
│   └── db.py                       # Conexión a base de datos
├── modules/                        # Módulos de la aplicación
│   ├── __init__.py
│   ├── auth/                       # Módulo de autenticación
│   │   ├── __init__.py
│   │   ├── models.py               # Modelos Pydantic
│   │   ├── db.py                   # Funciones de base de datos
│   │   └── router.py                # Endpoints FastAPI
│   ├── centro_acopio/              # Módulo de centro de acopio
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── db.py
│   │   └── router.py
│   ├── media/                      # Módulo de subida de imágenes
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── service.py              # Servicios (IA, storage)
│   │   └── router.py
│   ├── gamificacion/               # Módulo de gamificación
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── db.py
│   │   └── router.py
│   ├── notificaciones/             # Módulo de notificaciones
│   │   ├── __init__.py
│   │   └── service.py              # Servicio de Telegram y webhooks
│   ├── reportes/                   # Módulo de reportes de residuos
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── db.py
│   │   └── router.py
│   ├── usuarios/                   # Módulo de usuarios
│   │   ├── __init__.py
│   │   ├── models.py
│   │   ├── db.py
│   │   └── router.py
│   └── materiales/                # Módulo de tipos de material
│       ├── __init__.py
│       ├── models.py
│       ├── db.py
│       └── router.py
├── sql/                            # Scripts SQL
│   ├── seed.sql                    # Datos de prueba
│   ├── add_password_field.sql      # Agregar campo password
│   └── add_webhook_field.sql       # Agregar campo webhook
├── requirements.txt                # Dependencias Python
├── env.example                     # Ejemplo de variables de entorno
├── ENDPOINTS.md                    # Documentación de endpoints
└── README.md                       # Documentación principal
```

## Módulos Implementados

### 1. **auth** - Autenticación
- Login de usuarios
- Retorna rol, id y información del usuario
- **Nota**: Requiere agregar campo `usu_password` a la tabla (ver `sql/add_password_field.sql`)

### 2. **centro_acopio** - Centro de Acopio
- Crear campañas/tareas
- Listar campañas
- Actualizar campañas
- Notificaciones automáticas al crear campaña

### 3. **media** - Subida de Imágenes
- Subir imágenes
- Guardar en storage local
- Llamar automáticamente a endpoint de IA
- Retornar resultado del análisis

### 4. **gamificacion** - Gamificación
- Registrar eventos de puntos
- Obtener resumen de puntos por usuario
- Actualización automática de puntos acumulados

### 5. **notificaciones** - Notificaciones
- Envío de mensajes por Telegram
- Envío de webhooks
- Integrado automáticamente en creación de campañas

### 6. **reportes** - Reportes de Residuos
- Crear reportes de residuos
- Listar reportes (con filtros)
- Actualizar estado de reportes
- Gestión completa del ciclo de vida

### 7. **usuarios** - Usuarios
- Listar usuarios (con filtros)
- Obtener información completa de usuario
- Filtrado por tipo y estado

### 8. **materiales** - Tipos de Material
- Listar tipos de material
- Crear nuevos tipos
- Actualizar tipos existentes
- Gestión completa de materiales reciclables

## Configuración Necesaria

### 1. Variables de Entorno (.env)
```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_DB=ecogiro
MYSQL_USER=root
MYSQL_PASSWORD=tu_password
IA_IMAGE_ENDPOINT=http://localhost:8001/api/analyze-image
STORAGE_DIR=./storage
TELEGRAM_BOT_TOKEN=tu_token_telegram
```

### 2. Base de Datos
- Ejecutar `ecogiro.sql` para crear las tablas
- Ejecutar `sql/add_password_field.sql` si necesitas autenticación por password
- Ejecutar `sql/add_webhook_field.sql` si quieres webhooks personalizados
- Opcional: Ejecutar `sql/seed.sql` para datos de prueba

## Endpoints Disponibles

Ver `ENDPOINTS.md` para documentación completa de todos los endpoints.

## Ejecución

```bash
# Instalar dependencias
pip install -r requirements.txt

# Configurar .env
cp env.example .env
# Editar .env con tus valores

# Ejecutar servidor
uvicorn app:app --reload
```

La API estará disponible en `http://localhost:8000`
Documentación interactiva en `http://localhost:8000/docs`

