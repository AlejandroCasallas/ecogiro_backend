-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: db
-- Generation Time: Dec 07, 2025 at 07:16 AM
-- Server version: 8.0.44
-- PHP Version: 8.3.26

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `ecogiro`
--

-- --------------------------------------------------------

--
-- Table structure for table `rcl_asociaciones_sindicales`
--

CREATE TABLE `rcl_asociaciones_sindicales` (
  `asi_id` int NOT NULL,
  `asi_nit` varchar(50) NOT NULL,
  `asi_nombre` varchar(150) NOT NULL,
  `asi_telefono` varchar(20) DEFAULT NULL,
  `asi_email` varchar(100) DEFAULT NULL,
  `asi_direccion` text,
  `estado` enum('ACTIVO','INACTIVO') NOT NULL DEFAULT 'ACTIVO',
  `fecha_creacion` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `fecha_actualizacion` timestamp NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP,
  `fecha_ultimo_acceso` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `rcl_gamificacion_log`
--

CREATE TABLE `rcl_gamificacion_log` (
  `glo_id` int NOT NULL,
  `usu_id` int NOT NULL,
  `glo_accion` varchar(100) NOT NULL COMMENT 'reporte_creado, recogida_validada...',
  `glo_puntos_otorgados` int NOT NULL DEFAULT '0',
  `glo_descripcion` varchar(255) DEFAULT NULL,
  `glo_fecha` datetime NOT NULL,
  `fecha_creacion` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `fecha_actualizacion` timestamp NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP,
  `fecha_ultimo_acceso` timestamp NULL DEFAULT NULL,
  `estado` enum('ACTIVO','INACTIVO') NOT NULL DEFAULT 'ACTIVO'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `rcl_notificaciones`
--

CREATE TABLE `rcl_notificaciones` (
  `not_id` int NOT NULL,
  `rre_id` int NOT NULL,
  `usu_destino_id` int NOT NULL,
  `not_canal` enum('WHATSAPP','TELEGRAM','SMS','PUSH') NOT NULL,
  `not_mensaje_enviado` text,
  `not_mensaje_id_externo` varchar(100) DEFAULT NULL,
  `not_enviada_ok` tinyint(1) NOT NULL DEFAULT '0',
  `not_fecha_envio` datetime NOT NULL,
  `not_respuesta_usuario` text,
  `fecha_creacion` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `fecha_actualizacion` timestamp NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP,
  `fecha_ultimo_acceso` timestamp NULL DEFAULT NULL,
  `estado` enum('ACTIVO','INACTIVO') NOT NULL DEFAULT 'ACTIVO'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `rcl_reportes_residuos`
--

CREATE TABLE `rcl_reportes_residuos` (
  `rre_id` int NOT NULL,
  `usu_ciudadano_id` int NOT NULL,
  `usu_reciclador_id` int DEFAULT NULL,
  `tma_id` int NOT NULL,
  `rre_cantidad_kg` decimal(10,3) NOT NULL COMMENT 'estimada o real',
  `rre_foto_url` varchar(255) DEFAULT NULL,
  `rre_foto_descripcion` text NOT NULL,
  `rre_ubicacion_lat` decimal(10,8) DEFAULT NULL,
  `rre_ubicacion_lng` decimal(11,8) DEFAULT NULL,
  `rre_direccion_texto` text,
  `rre_ia_confianza` decimal(5,4) DEFAULT NULL COMMENT 'Nivel de confianza de la IA en la clasificación',
  `rre_estado` enum('PENDIENTE','ASIGNADO','EN_CAMINO','RECOGIDO','VALIDADO') NOT NULL DEFAULT 'PENDIENTE',
  `rre_fecha_reporte` datetime NOT NULL,
  `rre_fecha_asignacion` datetime DEFAULT NULL,
  `rre_fecha_recogida` datetime DEFAULT NULL,
  `rre_fecha_validacion` datetime DEFAULT NULL,
  `rre_puntos_otorgados` int NOT NULL DEFAULT '0',
  `fecha_creacion` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `fecha_actualizacion` timestamp NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP,
  `fecha_ultimo_acceso` timestamp NULL DEFAULT NULL,
  `estado` enum('ACTIVO','INACTIVO') NOT NULL DEFAULT 'ACTIVO'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `rcl_tareas_centro_acopio`
--

CREATE TABLE `rcl_tareas_centro_acopio` (
  `tca_id` int NOT NULL,
  `tca_creador_id` int NOT NULL,
  `tca_asignado_id` int DEFAULT NULL,
  `tca_objetivo` varchar(255) NOT NULL,
  `tca_descripcion` text NOT NULL,
  `tca_promesa_precio` decimal(10,2) NOT NULL,
  `tca_fecha_maxima` datetime NOT NULL,
  `tca_estado` enum('PENDIENTE','ASIGNADA','EN_PROCESO','COMPLETADA','CANCELADA') NOT NULL DEFAULT 'PENDIENTE',
  `fecha_creacion` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `fecha_actualizacion` timestamp NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP,
  `fecha_ultimo_acceso` timestamp NULL DEFAULT NULL,
  `estado` enum('ACTIVO','INACTIVO') NOT NULL DEFAULT 'ACTIVO'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `rcl_tipos_material`
--

CREATE TABLE `rcl_tipos_material` (
  `tma_id` int NOT NULL,
  `tma_nombre` varchar(100) NOT NULL COMMENT 'Plástico PET, Cartón, Vidrio...',
  `tma_descripcion` text,
  `tma_precio_por_kg` decimal(10,4) NOT NULL,
  `tma_color_hex` varchar(7) DEFAULT NULL,
  `tma_icono` varchar(50) DEFAULT NULL,
  `estado` enum('ACTIVO','INACTIVO') NOT NULL DEFAULT 'ACTIVO',
  `fecha_creacion` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `fecha_actualizacion` timestamp NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP,
  `fecha_ultimo_acceso` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `rcl_tipos_usuario`
--

CREATE TABLE `rcl_tipos_usuario` (
  `tus_id` int NOT NULL,
  `tus_nombre` varchar(100) NOT NULL COMMENT 'CIUDADANO, RECICLADOR, ADMIN_SINDICAL, CENTRO_ACOPIO',
  `tus_descripcion` varchar(255) DEFAULT NULL,
  `estado` enum('ACTIVO','INACTIVO') NOT NULL DEFAULT 'ACTIVO',
  `fecha_creacion` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `fecha_actualizacion` timestamp NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP,
  `fecha_ultimo_acceso` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `rcl_usuarios`
--

CREATE TABLE `rcl_usuarios` (
  `usu_id` int NOT NULL,
  `tus_id` int NOT NULL,
  `asi_id` int DEFAULT NULL,
  `usu_nombres` varchar(100) NOT NULL,
  `usu_apellidos` varchar(100) NOT NULL,
  `usu_telefono` varchar(20) NOT NULL COMMENT 'clave WhatsApp',
  `usu_email` varchar(100) DEFAULT NULL,
  `usu_documento` varchar(50) DEFAULT NULL,
  `usu_foto_perfil` varchar(255) DEFAULT NULL COMMENT 'URL de la foto',
  `usu_puntos_acumulados` int NOT NULL DEFAULT '0',
  `usu_nivel_gamificacion` int NOT NULL DEFAULT '1',
  `estado` enum('ACTIVO','INACTIVO','PENDIENTE') NOT NULL DEFAULT 'PENDIENTE',
  `fecha_creacion` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `fecha_actualizacion` timestamp NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP,
  `fecha_ultimo_acceso` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `rcl_asociaciones_sindicales`
--
ALTER TABLE `rcl_asociaciones_sindicales`
  ADD PRIMARY KEY (`asi_id`),
  ADD UNIQUE KEY `asi_nit` (`asi_nit`),
  ADD UNIQUE KEY `uk_asi_nit` (`asi_nit`);

--
-- Indexes for table `rcl_gamificacion_log`
--
ALTER TABLE `rcl_gamificacion_log`
  ADD PRIMARY KEY (`glo_id`),
  ADD KEY `fk_glo_usuario` (`usu_id`);

--
-- Indexes for table `rcl_notificaciones`
--
ALTER TABLE `rcl_notificaciones`
  ADD PRIMARY KEY (`not_id`),
  ADD KEY `fk_not_reporte` (`rre_id`),
  ADD KEY `fk_not_usuario_destino` (`usu_destino_id`);

--
-- Indexes for table `rcl_reportes_residuos`
--
ALTER TABLE `rcl_reportes_residuos`
  ADD PRIMARY KEY (`rre_id`),
  ADD KEY `fk_rre_ciudadano` (`usu_ciudadano_id`),
  ADD KEY `fk_rre_reciclador` (`usu_reciclador_id`),
  ADD KEY `fk_rre_tipo_material` (`tma_id`);

--
-- Indexes for table `rcl_tareas_centro_acopio`
--
ALTER TABLE `rcl_tareas_centro_acopio`
  ADD PRIMARY KEY (`tca_id`),
  ADD KEY `fk_tca_creador` (`tca_creador_id`),
  ADD KEY `fk_tca_asignado` (`tca_asignado_id`);

--
-- Indexes for table `rcl_tipos_material`
--
ALTER TABLE `rcl_tipos_material`
  ADD PRIMARY KEY (`tma_id`);

--
-- Indexes for table `rcl_tipos_usuario`
--
ALTER TABLE `rcl_tipos_usuario`
  ADD PRIMARY KEY (`tus_id`);

--
-- Indexes for table `rcl_usuarios`
--
ALTER TABLE `rcl_usuarios`
  ADD PRIMARY KEY (`usu_id`),
  ADD UNIQUE KEY `usu_telefono` (`usu_telefono`),
  ADD UNIQUE KEY `uk_usu_telefono` (`usu_telefono`),
  ADD KEY `fk_usu_tipo_usuario` (`tus_id`),
  ADD KEY `fk_usu_asociacion` (`asi_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `rcl_asociaciones_sindicales`
--
ALTER TABLE `rcl_asociaciones_sindicales`
  MODIFY `asi_id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `rcl_gamificacion_log`
--
ALTER TABLE `rcl_gamificacion_log`
  MODIFY `glo_id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `rcl_notificaciones`
--
ALTER TABLE `rcl_notificaciones`
  MODIFY `not_id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `rcl_reportes_residuos`
--
ALTER TABLE `rcl_reportes_residuos`
  MODIFY `rre_id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `rcl_tareas_centro_acopio`
--
ALTER TABLE `rcl_tareas_centro_acopio`
  MODIFY `tca_id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `rcl_tipos_material`
--
ALTER TABLE `rcl_tipos_material`
  MODIFY `tma_id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `rcl_tipos_usuario`
--
ALTER TABLE `rcl_tipos_usuario`
  MODIFY `tus_id` int NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `rcl_usuarios`
--
ALTER TABLE `rcl_usuarios`
  MODIFY `usu_id` int NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `rcl_gamificacion_log`
--
ALTER TABLE `rcl_gamificacion_log`
  ADD CONSTRAINT `fk_glo_usuario` FOREIGN KEY (`usu_id`) REFERENCES `rcl_usuarios` (`usu_id`) ON DELETE RESTRICT ON UPDATE CASCADE;

--
-- Constraints for table `rcl_notificaciones`
--
ALTER TABLE `rcl_notificaciones`
  ADD CONSTRAINT `fk_not_reporte` FOREIGN KEY (`rre_id`) REFERENCES `rcl_reportes_residuos` (`rre_id`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_not_usuario_destino` FOREIGN KEY (`usu_destino_id`) REFERENCES `rcl_usuarios` (`usu_id`) ON DELETE RESTRICT ON UPDATE CASCADE;

--
-- Constraints for table `rcl_reportes_residuos`
--
ALTER TABLE `rcl_reportes_residuos`
  ADD CONSTRAINT `fk_rre_ciudadano` FOREIGN KEY (`usu_ciudadano_id`) REFERENCES `rcl_usuarios` (`usu_id`) ON DELETE RESTRICT ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_rre_reciclador` FOREIGN KEY (`usu_reciclador_id`) REFERENCES `rcl_usuarios` (`usu_id`) ON DELETE SET NULL ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_rre_tipo_material` FOREIGN KEY (`tma_id`) REFERENCES `rcl_tipos_material` (`tma_id`) ON DELETE RESTRICT ON UPDATE CASCADE;

--
-- Constraints for table `rcl_tareas_centro_acopio`
--
ALTER TABLE `rcl_tareas_centro_acopio`
  ADD CONSTRAINT `fk_tca_asignado` FOREIGN KEY (`tca_asignado_id`) REFERENCES `rcl_usuarios` (`usu_id`) ON DELETE SET NULL ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_tca_creador` FOREIGN KEY (`tca_creador_id`) REFERENCES `rcl_usuarios` (`usu_id`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `rcl_usuarios`
--
ALTER TABLE `rcl_usuarios`
  ADD CONSTRAINT `fk_usu_asociacion` FOREIGN KEY (`asi_id`) REFERENCES `rcl_asociaciones_sindicales` (`asi_id`) ON DELETE SET NULL ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_usu_tipo_usuario` FOREIGN KEY (`tus_id`) REFERENCES `rcl_tipos_usuario` (`tus_id`) ON DELETE RESTRICT ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
