#!/bin/bash
# Script completo para probar el backend EcoGiro

echo "🚀 Script de Prueba Completa - EcoGiro Backend"
echo "================================================"
echo ""

# Colores
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 1. Verificar Python
echo "1️⃣  Verificando Python..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "${GREEN}✓${NC} Python encontrado: $PYTHON_VERSION"
else
    echo -e "${RED}✗${NC} Python3 no encontrado. Por favor instálalo."
    exit 1
fi

# 2. Verificar si existe entorno virtual
echo ""
echo "2️⃣  Verificando entorno virtual..."
if [ -d ".venv" ]; then
    echo -e "${GREEN}✓${NC} Entorno virtual encontrado"
    source .venv/bin/activate
else
    echo -e "${YELLOW}⚠${NC}  Entorno virtual no encontrado. Creando uno..."
    python3 -m venv .venv
    source .venv/bin/activate
    echo -e "${GREEN}✓${NC} Entorno virtual creado"
fi

# 3. Verificar dependencias
echo ""
echo "3️⃣  Verificando dependencias..."
if [ -f "requirements.txt" ]; then
    pip install -q -r requirements.txt
    echo -e "${GREEN}✓${NC} Dependencias instaladas"
else
    echo -e "${RED}✗${NC} requirements.txt no encontrado"
    exit 1
fi

# 4. Verificar archivo .env
echo ""
echo "4️⃣  Verificando configuración..."
if [ -f ".env" ]; then
    echo -e "${GREEN}✓${NC} Archivo .env encontrado"
else
    echo -e "${YELLOW}⚠${NC}  Archivo .env no encontrado"
    if [ -f "env.example" ]; then
        echo "   Creando .env desde env.example..."
        cp env.example .env
        echo -e "${YELLOW}⚠${NC}  Por favor edita .env con tus credenciales reales"
    fi
fi

# 5. Verificar importaciones
echo ""
echo "5️⃣  Verificando importaciones del código..."
python3 check_imports.py
if [ $? -ne 0 ]; then
    echo -e "${RED}✗${NC} Error en las importaciones. Revisa los errores arriba."
    exit 1
fi

# 6. Instalar requests si no está (para test_api.py)
echo ""
echo "6️⃣  Verificando dependencias de prueba..."
pip install -q requests
echo -e "${GREEN}✓${NC} Dependencias de prueba listas"

# 7. Iniciar servidor en background
echo ""
echo "7️⃣  Iniciando servidor de prueba..."
echo "   Ejecutando: uvicorn app:app --reload"
echo "   Espera 3 segundos para que el servidor inicie..."
uvicorn app:app --reload --host 0.0.0.0 --port 8000 > /tmp/uvicorn.log 2>&1 &
SERVER_PID=$!
sleep 3

# Verificar si el servidor está corriendo
if ps -p $SERVER_PID > /dev/null; then
    echo -e "${GREEN}✓${NC} Servidor iniciado (PID: $SERVER_PID)"
else
    echo -e "${RED}✗${NC} Error al iniciar el servidor. Revisa /tmp/uvicorn.log"
    exit 1
fi

# 8. Ejecutar pruebas
echo ""
echo "8️⃣  Ejecutando pruebas de endpoints..."
echo "   (Esto puede tomar unos segundos)"
sleep 2
python3 test_api.py

# 9. Mostrar logs si hay errores
echo ""
echo "9️⃣  Revisando logs del servidor..."
if grep -i "error" /tmp/uvicorn.log > /dev/null; then
    echo -e "${YELLOW}⚠${NC}  Se encontraron errores en los logs:"
    grep -i "error" /tmp/uvicorn.log | head -5
else
    echo -e "${GREEN}✓${NC} No se encontraron errores críticos en los logs"
fi

# 10. Limpiar
echo ""
echo "🔟 Limpiando..."
echo "   Para detener el servidor, ejecuta: kill $SERVER_PID"
echo "   O presiona Ctrl+C y luego: pkill -f 'uvicorn app:app'"

echo ""
echo "================================================"
echo -e "${GREEN}✅ Prueba completa finalizada${NC}"
echo "================================================"
echo ""
echo "📋 Próximos pasos:"
echo "   1. Revisa los resultados de las pruebas arriba"
echo "   2. Abre http://localhost:8000/docs para ver la documentación interactiva"
echo "   3. Abre http://localhost:8000/health para verificar que el servidor está activo"
echo ""
echo "💡 Para detener el servidor:"
echo "   kill $SERVER_PID"
echo ""

