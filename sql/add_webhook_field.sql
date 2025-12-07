-- Script para agregar campo de webhook a la tabla de usuarios
-- Ejecutar este script si la columna usu_webhook_url no existe en rcl_usuarios

ALTER TABLE rcl_usuarios 
ADD COLUMN IF NOT EXISTS usu_webhook_url VARCHAR(500) NULL 
COMMENT 'URL del webhook del usuario para notificaciones';

