# Requisitos de Python para EcoGiro Backend

## Versión Mínima Requerida

**Python 3.8+** (mínimo)

## Versión Recomendada

**Python 3.11+** (recomendado)

## ¿Por qué estas versiones?

### Versión Mínima: Python 3.8

Las dependencias principales requieren Python 3.8 como mínimo:

- **FastAPI**: Requiere Python 3.8+
- **pydantic-settings**: Requiere Python 3.8+
- **SQLAlchemy**: Compatible con Python 3.8+
- **httpx**: Requiere Python 3.8+

### Versión Recomendada: Python 3.11

Python 3.11 ofrece:
- ✅ Mejor rendimiento (hasta 10-60% más rápido)
- ✅ Mejores mensajes de error
- ✅ Nuevas características de typing
- ✅ Mejor soporte para async/await
- ✅ Compatibilidad completa con todas las dependencias modernas

## Verificar tu Versión de Python

```bash
python3 --version
# o
python --version
```

## Compatibilidad

| Versión Python | Estado | Notas |
|----------------|--------|-------|
| 3.8 - 3.10     | ✅ Compatible | Funciona, pero se recomienda actualizar |
| 3.11 - 3.12    | ✅ Recomendado | Versión óptima |
| 3.13+          | ✅ Compatible | Debería funcionar, pero puede tener problemas con algunas dependencias |
| < 3.8          | ❌ No compatible | No funcionará |

## Características de Python Usadas

El código utiliza las siguientes características que requieren Python 3.8+:

1. **Type Hints** (Python 3.5+)
   ```python
   def get_db() -> Session:
   ```

2. **f-strings** (Python 3.6+)
   ```python
   f"mysql+pymysql://{settings.MYSQL_USER}"
   ```

3. **async/await** (Python 3.5+)
   ```python
   async def upload_image(...):
   ```

4. **Path de pathlib** (Python 3.4+)
   ```python
   from pathlib import Path
   ```

5. **TypedDict y Optional** (Python 3.8+)
   ```python
   from typing import Optional, List
   ```

6. **Pydantic BaseSettings** (Python 3.8+)
   ```python
   from pydantic_settings import BaseSettings
   ```

## Instalación según tu Versión

### Si tienes Python 3.8 - 3.10:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Si tienes Python 3.11+ (Recomendado):
```bash
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Si tienes Python < 3.8:
Necesitas actualizar Python. Opciones:
- **Linux**: `sudo apt install python3.11` o usar `pyenv`
- **macOS**: `brew install python@3.11` o usar `pyenv`
- **Windows**: Descargar desde python.org o usar `pyenv-win`

## Verificar Compatibilidad

Ejecuta este comando para verificar que tu versión es compatible:

```bash
python3 -c "import sys; assert sys.version_info >= (3, 8), 'Python 3.8+ requerido'; print(f'✅ Python {sys.version_info.major}.{sys.version_info.minor} es compatible')"
```

## Notas Importantes

1. **Python 3.7 y anteriores**: No son compatibles debido a las dependencias modernas
2. **Python 3.13+**: Puede funcionar, pero algunas dependencias pueden no estar completamente probadas
3. **Python 3.11-3.12**: Son las versiones más estables y recomendadas

## Solución de Problemas

### Error: "Python version X.Y is not supported"
Actualiza a Python 3.8 o superior.

### Error: "No module named 'pydantic_settings'"
Asegúrate de tener Python 3.8+ y ejecuta:
```bash
pip install --upgrade pydantic-settings
```

### Error: "FastAPI requires Python 3.8+"
Tu versión de Python es muy antigua. Actualiza a 3.8 o superior.

