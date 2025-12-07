-- sql/seed.sql
-- Datos de prueba para EcoGiro

INSERT INTO rcl_usuarios (
    usu_id, usu_email, usu_password, usu_fullname, usu_rol, usu_barrio,
    usu_telefono, estado, fecha_creacion
) VALUES
(1, 'admin@ecogiro.com', '12345', 'Admin General', 'ADMIN', 'Chapinero', '10001', 'ACTIVO', NOW()),
(2, 'centro1@ecogiro.com', '12345', 'Centro Acopio Norte', 'CENTRO_ACOPIO', 'Usaquén', '10002', 'ACTIVO', NOW()),
(3, 'centro2@ecogiro.com', '12345', 'Centro Acopio Sur', 'CENTRO_ACOPIO', 'Ciudad Bolívar', '10003', 'ACTIVO', NOW()),
(4, 'reciclador1@ecogiro.com', '12345', 'Reciclador Ana', 'RECICLADOR', 'Suba', '10004', 'ACTIVO', NOW()),
(5, 'reciclador2@ecogiro.com', '12345', 'Reciclador Luis', 'RECICLADOR', 'Kennedy', '10005', 'ACTIVO', NOW()),
(6, 'reciclador3@ecogiro.com', '12345', 'Reciclador Pedro', 'RECICLADOR', 'Santa Fe', '10006', 'ACTIVO', NOW()),
(7, 'ciudadano1@ecogiro.com', '12345', 'Laura Pérez', 'CIUDADANO', 'Suba', '10007', 'ACTIVO', NOW()),
(8, 'ciudadano2@ecogiro.com', '12345', 'Daniel Ríos', 'CIUDADANO', 'Engativá', '10008', 'ACTIVO', NOW()),
(9, 'ciudadano3@ecogiro.com', '12345', 'Marta Jiménez', 'CIUDADANO', 'Chapinero', '10009', 'ACTIVO', NOW()),
(10,'ciudadano4@ecogiro.com', '12345', 'Juan Cifuentes','CIUDADANO', 'Usme', '10010', 'ACTIVO', NOW());

INSERT INTO rcl_tareas_centro_acopio (
    tca_creador_id,
    tca_objetivo,
    tca_descripcion,
    tca_promesa_precio,
    tca_fecha_maxima,
    tca_estado,
    estado,
    fecha_creacion
) VALUES
(2, 'Recuperar PET limpio', 'Campaña para recolectar botellas PET transparentes', 500.0, '2025-12-31 23:59:59','PENDIENTE','ACTIVO',NOW()),
(3, 'Ecoladrillo Comunitario', 'Recolectar plásticos blandos y empaques para ecoladrillo', 700.0, '2025-12-31 23:59:59','PENDIENTE','ACTIVO',NOW());

INSERT INTO rcl_gamificacion_log (
    gml_usuario_id, gml_puntos, gml_motivo, estado, fecha_creacion
) VALUES
(7, 50, 'Entrega de PET limpio', 'ACTIVO', NOW()),
(7, 25, 'Bonus ecoladrillo', 'ACTIVO', NOW()),
(8, 40, 'Entrega PET', 'ACTIVO', NOW());
