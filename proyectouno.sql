-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: localhost
-- Tiempo de generación: 05-12-2026 a las 22:37:26
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `proyectouno`
--

DELIMITER $$
--
-- Procedimientos
--
CREATE DEFINER=`root`@`localhost` PROCEDURE `p_consuproveedor` (IN `idproveedor` INT(11))   BEGIN 
SELECT*FROM proveedor WHERE id=idproveedor;
END$$

CREATE DEFINER=`root`@`localhost` PROCEDURE `p_editarproveedor` (IN `nombre` VARCHAR(150), IN `direccion` VARCHAR(150), IN `nit` VARCHAR(20), IN `email` VARCHAR(50), IN `observaciones` VARCHAR(255), IN `iprover` INT)   BEGIN
UPDATE proveedor SET nombre=nombre, direccion=direccion,nit=nit,email=email,observaciones=observaciones
WHERE id=idprover;
END$$

CREATE DEFINER=`root`@`localhost` PROCEDURE `p_eliminarproveedor` (IN `p_id` BIGINT)   BEGIN
    DELETE FROM foto_producto WHERE producto_id IN (SELECT id FROM producto WHERE proveedor_id = p_id);
    DELETE FROM producto WHERE proveedor_id = p_id;
    DELETE FROM proveedor WHERE id = p_id;
END$$

CREATE DEFINER=`root`@`localhost` PROCEDURE `p_insertarproducto` (IN `nombre` VARCHAR(30), IN `precio` DOUBLE, IN `foto` VARCHAR(100), IN `cantidad` DOUBLE, IN `descripcion` VARCHAR(150), IN `fecha` VARCHAR(10), IN `proveedor_id` INT)   BEGIN
INSERT INTO producto (nombre,precio,foto,cantidad,descripcion,fecha,proveedor_id)
VALUES (nombre,precio,foto,cantidad,descripcion,fecha,proveedor_id);
END$$

CREATE DEFINER=`root`@`localhost` PROCEDURE `p_insertarproveedor` (IN `nombre` VARCHAR(150), IN `direccion` VARCHAR(150), IN `nit` VARCHAR(20), IN `email` VARCHAR(50), IN `observaciones` VARCHAR(255))   BEGIN
INSERT INTO proveedor (nombre,direccion,nit,email,observaciones,estado)
VALUES (nombre,direccion,nit,email,observaciones,'1');
END$$

CREATE DEFINER=`root`@`localhost` PROCEDURE `p_mostrarproveedores` ()   BEGIN 
SELECT * FROM proveedor;
END$$

DELIMITER ;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 3, 'add_permission'),
(6, 'Can change permission', 3, 'change_permission'),
(7, 'Can delete permission', 3, 'delete_permission'),
(8, 'Can view permission', 3, 'view_permission'),
(9, 'Can add group', 2, 'add_group'),
(10, 'Can change group', 2, 'change_group'),
(11, 'Can delete group', 2, 'delete_group'),
(12, 'Can view group', 2, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add proveedor', 7, 'add_proveedor'),
(26, 'Can change proveedor', 7, 'change_proveedor'),
(27, 'Can delete proveedor', 7, 'delete_proveedor'),
(28, 'Can view proveedor', 7, 'view_proveedor'),
(29, 'Can add producto', 8, 'add_producto'),
(30, 'Can change producto', 8, 'change_producto'),
(31, 'Can delete producto', 8, 'delete_producto'),
(32, 'Can view producto', 8, 'view_producto'),
(33, 'Can add foto producto', 9, 'add_fotoproducto'),
(34, 'Can change foto producto', 9, 'change_fotoproducto'),
(35, 'Can delete foto producto', 9, 'delete_fotoproducto'),
(36, 'Can view foto producto', 9, 'view_fotoproducto'),
(37, 'Can add servicio', 10, 'add_servicio'),
(38, 'Can change servicio', 10, 'change_servicio'),
(39, 'Can delete servicio', 10, 'delete_servicio'),
(40, 'Can view servicio', 10, 'view_servicio'),
(41, 'Can add solicitud', 11, 'add_solicitud'),
(42, 'Can change solicitud', 11, 'change_solicitud'),
(43, 'Can delete solicitud', 11, 'delete_solicitud'),
(44, 'Can view solicitud', 11, 'view_solicitud'),
(45, 'Can add cliente', 12, 'add_cliente'),
(46, 'Can change cliente', 12, 'change_cliente'),
(47, 'Can delete cliente', 12, 'delete_cliente'),
(48, 'Can view cliente', 12, 'view_cliente'),
(49, 'Can add venta', 13, 'add_venta'),
(50, 'Can change venta', 13, 'change_venta'),
(51, 'Can delete venta', 13, 'delete_venta'),
(52, 'Can view venta', 13, 'view_venta');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(5, 'pbkdf2_sha256$1500000$YKRhMbcqkJTXLI8GC0X6Tz$17eDH52NbzWyq4mHj8rb635Lnk4YjcB/XSauA6WK2SY=', '2026-12-05 19:29:36.528129', 0, 'prueba', 'pruebaInicio', 'Prueba', 'yeison.barrios.fuieles@gmail.c', 0, 1, '2026-11-29 00:44:48.024359'),
(6, 'pbkdf2_sha256$1500000$G7pc8PsIFFOtuMvi4VKDoo$ayAxzVeDgQcO8nISfgVUS+Aedr/zQBck9E1W7h7bbhE=', '2026-12-05 20:32:34.646362', 1, 'anty', '', '', 'rrr123@gmail.com', 1, 1, '2026-12-03 00:48:48.967125'),
(7, 'pbkdf2_sha256$1500000$aEdurrQu7ng43zOYhQqz7g$xS/1kirLk7L8cSX9NLDNsgbWuZtNaaqfKyYw+YPcwXA=', '2026-12-05 18:54:09.408287', 0, 'almeja', 'aly', 'duque', 'josued123@gmail.com', 0, 1, '2026-12-05 18:54:00.226646'),
(8, 'pbkdf2_sha256$1500000$TZmvkUGLmtE8j0TlDQ6vuT$bGwSNiAnZrChJXkKcxuHv9XqCW/UVxrrjqUH4YMNlAw=', '2026-12-05 20:34:07.705670', 1, 'Vendedor1', 'santy', 'Prueba', 'santiago_orozcoec@soy.sena.edu.co', 1, 1, '2026-12-05 20:31:30.137216');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `cliente`
--

CREATE TABLE `cliente` (
  `id` bigint(20) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `documento` varchar(15) NOT NULL,
  `telefono` varchar(15) NOT NULL,
  `email` varchar(80) NOT NULL,
  `direccion` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `cliente`
--

INSERT INTO `cliente` (`id`, `nombre`, `documento`, `telefono`, `email`, `direccion`) VALUES
(2, 'Yorman', '10123134134', '3126215191', 'yeison.barrios.fuieles@gmail.com', 'crr 23 #14-32');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(2, 'auth', 'group'),
(3, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(12, 'proveSANSS', 'cliente'),
(9, 'proveSANSS', 'fotoproducto'),
(8, 'proveSANSS', 'producto'),
(7, 'proveSANSS', 'proveedor'),
(10, 'proveSANSS', 'servicio'),
(11, 'proveSANSS', 'solicitud'),
(13, 'proveSANSS', 'venta'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-11-21 03:17:36.918699'),
(2, 'auth', '0001_initial', '2026-11-21 03:17:37.225674'),
(3, 'admin', '0001_initial', '2026-11-21 03:17:37.311624'),
(4, 'admin', '0002_logentry_remove_auto_add', '2026-11-21 03:17:37.319688'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2026-11-21 03:17:37.327828'),
(6, 'contenttypes', '0002_remove_content_type_name', '2026-11-21 03:17:37.362343'),
(7, 'auth', '0002_alter_permission_name_max_length', '2026-11-21 03:17:37.371816'),
(8, 'auth', '0003_alter_user_email_max_length', '2026-11-21 03:17:37.384702'),
(9, 'auth', '0004_alter_user_username_opts', '2026-11-21 03:17:37.402605'),
(10, 'auth', '0005_alter_user_last_login_null', '2026-11-21 03:17:37.443002'),
(11, 'auth', '0006_require_contenttypes_0002', '2026-11-21 03:17:37.446641'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2026-11-21 03:17:37.462969'),
(13, 'auth', '0008_alter_user_username_max_length', '2026-11-21 03:17:37.483141'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2026-11-21 03:17:37.498202'),
(15, 'auth', '0010_alter_group_name_max_length', '2026-11-21 03:17:37.518404'),
(16, 'auth', '0011_update_proxy_permissions', '2026-11-21 03:17:37.533103'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2026-11-21 03:17:37.550379'),
(18, 'sessions', '0001_initial', '2026-11-21 03:17:37.568795'),
(19, 'proveSANSS', '0001_initial', '2026-11-29 00:07:32.306135'),
(20, 'proveSANSS', '0002_producto', '2026-11-29 01:54:47.970277'),
(21, 'proveSANSS', '0003_producto_anio_producto_color_producto_tipo', '2026-12-01 20:42:48.469398'),
(22, 'proveSANSS', '0004_fotoproducto', '2026-12-03 01:46:53.565974'),
(23, 'proveSANSS', '0005_servicio', '2026-12-04 22:40:48.882155'),
(24, 'proveSANSS', '0006_solicitud', '2026-12-05 19:21:16.508516'),
(25, 'proveSANSS', '0007_cliente', '2026-12-05 19:42:52.312507'),
(26, 'proveSANSS', '0008_venta', '2026-12-05 20:09:04.646392'),
(27, 'proveSANSS', '0009_venta_servicio_venta_valor_servicio_and_more', '2026-12-05 20:16:13.697169');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('0pbew9sivsn7hlzvxzwjxxnhfwmkarsl', '.eJxVjDsOwjAQBe_iGlmxDbsxJT1niHbtZxJAjpRPhbg7REoB7ZuZ9zKdrEvfrTOmbsjmbMgcfjeV9EDdQL5LvY02jXWZBrWbYnc62-uY8bzs7t9BL3P_rRE4RiVodrkEx14bKFoGTqBQwE2KOKYkFLwT8kWlBPJtW9iDHZv3Bw29OKg:1xZuvD:3f4jdPpTfN045Q4jQrV-30HL9WKL4hYGaAp8DREeRZQ', '2026-12-19 18:55:47.598576'),
('945ertgaoue1w8g8e1xpwt58j9n6187j', '.eJxVjDsOwjAQBe_iGlmxDbsxJT1niHbtZxJAjpRPhbg7REoB7ZuZ9zKdrEvfrTOmbsjmbMgcfjeV9EDdQL5LvY02jXWZBrWbYnc62-uY8bzs7t9BL3P_rRE4RiVodrkEx14bKFoGTqBQwE2KOKYkFLwT8kWlBPJtW9iDHZv3Bw29OKg:1xZugc:tjg0CMioUHmjXOg2bnN45E9klic2axPxEEgcKwCwh6E', '2026-12-19 18:40:42.575460'),
('c7xorfh3iktpotqqqjl4t68vfsrmmuu5', '.eJxVjMsOwiAQRf-FtSHA8Bhcuu83kBlAqZo2Ke3K-O_apAvd3nPOfYlE29rS1uuSxiLOAsXpd2PKjzrtoNxpus0yz9O6jCx3RR60y2Eu9Xk53L-DRr19a3ZUI2JA47JVqAJ4jmgZlDV4DaBJuxC5RM7FF9YRAJ33oCAYMlmL9we78zaU:1xZwSN:e3jColIoAnv4aIlYNYg0XsiT-KFIE3yB2qQqby_eSoc', '2026-12-19 20:34:07.708737'),
('cwft3tj68bxeheyuoe4744jbs0tws4sy', '.eJxVjDsOwjAQBe_iGlmxDbsxJT1niHbtZxJAjpRPhbg7REoB7ZuZ9zKdrEvfrTOmbsjmbMgcfjeV9EDdQL5LvY02jXWZBrWbYnc62-uY8bzs7t9BL3P_rRE4RiVodrkEx14bKFoGTqBQwE2KOKYkFLwT8kWlBPJtW9iDHZv3Bw29OKg:1xZuv5:S-TRDYLKAXLWtYHBeVKVwdBbePQflWW0P9KjwUoBblM', '2026-12-19 18:55:39.290958');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `foto_producto`
--

CREATE TABLE `foto_producto` (
  `id` bigint(20) NOT NULL,
  `foto` varchar(100) NOT NULL,
  `producto_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `foto_producto`
--

INSERT INTO `foto_producto` (`id`, `foto`, `producto_id`) VALUES
(1, '1.jpeg', 5),
(2, '2.jpeg', 5),
(4, '3.jpeg', 5),
(5, 'yaris3.jpeg', 7),
(6, 'yaris.webp', 7);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `producto`
--

CREATE TABLE `producto` (
  `id` bigint(20) NOT NULL,
  `nombre` varchar(30) NOT NULL,
  `precio` double NOT NULL,
  `foto` varchar(100) NOT NULL,
  `cantidad` double NOT NULL,
  `descripcion` varchar(150) NOT NULL,
  `fecha` varchar(10) NOT NULL,
  `proveedor_id` bigint(20) NOT NULL,
  `anio` int(11) NOT NULL,
  `color` varchar(20) NOT NULL,
  `tipo` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `producto`
--

INSERT INTO `producto` (`id`, `nombre`, `precio`, `foto`, `cantidad`, `descripcion`, `fecha`, `proveedor_id`, `anio`, `color`, `tipo`) VALUES
(5, 'Toyota Padro XL', 118990000, 'XL_toyota.webp', 1, 'Bonita', '2025-04-12', 3, 2025, 'Gris', 'Sedán'),
(7, 'Toyota Yaris', 30000000, 'yaris2.jpeg', 1, 'Bonito', '2023-02-14', 3, 2023, 'Gris', 'Sedán');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `proveedor`
--

CREATE TABLE `proveedor` (
  `id` bigint(20) NOT NULL,
  `nombre` varchar(150) NOT NULL,
  `direccion` varchar(150) NOT NULL,
  `nit` varchar(20) NOT NULL,
  `email` varchar(50) NOT NULL,
  `observaciones` varchar(255) NOT NULL,
  `estado` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `proveedor`
--

INSERT INTO `proveedor` (`id`, `nombre`, `direccion`, `nit`, `email`, `observaciones`, `estado`) VALUES
(3, 'Toyota', '1', '1', 'toyota@gmail.com', 'Toyota is better', '1');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `servicio`
--

CREATE TABLE `servicio` (
  `id` bigint(20) NOT NULL,
  `nombre` varchar(60) NOT NULL,
  `descripcion` varchar(250) NOT NULL,
  `precio` double NOT NULL,
  `foto` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `servicio`
--

INSERT INTO `servicio` (`id`, `nombre`, `descripcion`, `precio`, `foto`) VALUES
(1, 'Sistema de cableado nuevo', 'Te arreglamos el tema del cableado', 120000, 'cableado.jpeg');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `solicitud`
--

CREATE TABLE `solicitud` (
  `id` bigint(20) NOT NULL,
  `tipo` varchar(10) NOT NULL,
  `interes` varchar(100) NOT NULL,
  `nombre` varchar(80) NOT NULL,
  `telefono` varchar(20) NOT NULL,
  `email` varchar(80) NOT NULL,
  `mensaje` varchar(300) NOT NULL,
  `estado` varchar(15) NOT NULL,
  `fecha` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `solicitud`
--

INSERT INTO `solicitud` (`id`, `tipo`, `interes`, `nombre`, `telefono`, `email`, `mensaje`, `estado`, `fecha`) VALUES
(1, 'servicio', 'Sistema de cableado nuevo', 'santy', '3244613306', 'yeison.barrios.fuieles@gmail.com', 'necesito nuevo sistema de cableado', 'Nueva', '2026-12-05 19:27:29.579618'),
(3, 'servicio', 'Sistema de cableado nuevo', 'oscar', '3126215191', 'jacksnada2@gmail.com', 'hola , lo quiero', 'Nueva', '2026-12-05 19:30:29.120992');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `venta`
--

CREATE TABLE `venta` (
  `id` bigint(20) NOT NULL,
  `cantidad` int(11) NOT NULL,
  `total` double NOT NULL,
  `vendedor` varchar(60) NOT NULL,
  `fecha` datetime(6) NOT NULL,
  `cliente_id` bigint(20) NOT NULL,
  `producto_id` bigint(20) DEFAULT NULL,
  `servicio_id` bigint(20) DEFAULT NULL,
  `valor_servicio` double NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1 COLLATE=latin1_swedish_ci;

--
-- Volcado de datos para la tabla `venta`
--

INSERT INTO `venta` (`id`, `cantidad`, `total`, `vendedor`, `fecha`, `cliente_id`, `producto_id`, `servicio_id`, `valor_servicio`) VALUES
(1, 1, 119110000, 'anty', '2026-12-05 20:22:43.337262', 2, 5, 1, 120000);

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indices de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indices de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indices de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indices de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indices de la tabla `cliente`
--
ALTER TABLE `cliente`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `documento` (`documento`);

--
-- Indices de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indices de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indices de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indices de la tabla `foto_producto`
--
ALTER TABLE `foto_producto`
  ADD PRIMARY KEY (`id`),
  ADD KEY `foto_producto_producto_id_b63487ea_fk_producto_id` (`producto_id`);

--
-- Indices de la tabla `producto`
--
ALTER TABLE `producto`
  ADD PRIMARY KEY (`id`),
  ADD KEY `producto_proveedor_id_a09ce3bf_fk_proveedor_id` (`proveedor_id`);

--
-- Indices de la tabla `proveedor`
--
ALTER TABLE `proveedor`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `servicio`
--
ALTER TABLE `servicio`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `solicitud`
--
ALTER TABLE `solicitud`
  ADD PRIMARY KEY (`id`);

--
-- Indices de la tabla `venta`
--
ALTER TABLE `venta`
  ADD PRIMARY KEY (`id`),
  ADD KEY `venta_cliente_id_23062742_fk_cliente_id` (`cliente_id`),
  ADD KEY `venta_servicio_id_ba1acc97_fk_servicio_id` (`servicio_id`),
  ADD KEY `venta_producto_id_09ddca56_fk_producto_id` (`producto_id`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=53;

--
-- AUTO_INCREMENT de la tabla `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT de la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `cliente`
--
ALTER TABLE `cliente`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT de la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de la tabla `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- AUTO_INCREMENT de la tabla `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=28;

--
-- AUTO_INCREMENT de la tabla `foto_producto`
--
ALTER TABLE `foto_producto`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT de la tabla `producto`
--
ALTER TABLE `producto`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT de la tabla `proveedor`
--
ALTER TABLE `proveedor`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `servicio`
--
ALTER TABLE `servicio`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT de la tabla `solicitud`
--
ALTER TABLE `solicitud`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT de la tabla `venta`
--
ALTER TABLE `venta`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Filtros para la tabla `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Filtros para la tabla `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Filtros para la tabla `foto_producto`
--
ALTER TABLE `foto_producto`
  ADD CONSTRAINT `foto_producto_producto_id_b63487ea_fk_producto_id` FOREIGN KEY (`producto_id`) REFERENCES `producto` (`id`);

--
-- Filtros para la tabla `producto`
--
ALTER TABLE `producto`
  ADD CONSTRAINT `producto_proveedor_id_a09ce3bf_fk_proveedor_id` FOREIGN KEY (`proveedor_id`) REFERENCES `proveedor` (`id`);

--
-- Filtros para la tabla `venta`
--
ALTER TABLE `venta`
  ADD CONSTRAINT `venta_cliente_id_23062742_fk_cliente_id` FOREIGN KEY (`cliente_id`) REFERENCES `cliente` (`id`),
  ADD CONSTRAINT `venta_producto_id_09ddca56_fk_producto_id` FOREIGN KEY (`producto_id`) REFERENCES `producto` (`id`),
  ADD CONSTRAINT `venta_servicio_id_ba1acc97_fk_servicio_id` FOREIGN KEY (`servicio_id`) REFERENCES `servicio` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
