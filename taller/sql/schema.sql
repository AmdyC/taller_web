CREATE DATABASE taller_mecanico CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE taller_mecanico;

DROP TABLE IF EXISTS servicios;
CREATE TABLE servicios (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(120) NOT NULL,
  descripcion TEXT,
  precio DECIMAL(10,2) NOT NULL DEFAULT 0
);

DROP TABLE IF EXISTS contactos;
CREATE TABLE contactos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(120) NOT NULL,
  email VARCHAR(150) NOT NULL,
  mensaje TEXT NOT NULL,
  fecha_creacion TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

DROP TABLE IF EXISTS cotizaciones;
CREATE TABLE cotizaciones (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(120) NOT NULL,
  email VARCHAR(150) NOT NULL,
  telefono VARCHAR(40) NOT NULL,
  detalle TEXT NOT NULL,
  fecha_creacion TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

DROP TABLE IF EXISTS empleados;
CREATE TABLE empleados (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(60) UNIQUE NOT NULL,
  password_hash CHAR(64) NOT NULL,
  nombre VARCHAR(120) NOT NULL,
  rol ENUM('admin','operador') NOT NULL DEFAULT 'operador'
);

-- Datos de ejemplo
INSERT INTO servicios (nombre, descripcion, precio) VALUES
('Cambio de aceite', 'Aceite sintetico + filtro', 35000),
('Alineacion y balanceo', 'Chequeo completo tren delantero', 28000),
('Scanner', 'Diagnostico computarizado', 15000);

-- Usuario admin (password: admin123)
INSERT INTO empleados (username, password_hash, nombre, rol) VALUES
('admin', SHA2('admin123', 256), 'Administrador', 'admin');
