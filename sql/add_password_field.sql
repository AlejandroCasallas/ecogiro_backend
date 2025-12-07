-- Script para agregar campo de password a la tabla de usuarios
-- Ejecutar este script si necesitas autenticación por password

ALTER TABLE rcl_usuarios 
ADD COLUMN IF NOT EXISTS usu_password VARCHAR(255) NULL 
COMMENT 'Password del usuario (hash recomendado)';

-- Ejemplo de actualización de usuarios existentes con password por defecto
-- UPDATE rcl_usuarios SET usu_password = 'password123' WHERE usu_password IS NULL;

