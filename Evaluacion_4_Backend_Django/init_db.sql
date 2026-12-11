-- ============================================================================
-- Script SQL: Creación de Base de Datos, Usuario Específico y Permisos
-- Evaluación N.° 4 - Programación Backend
-- ============================================================================

-- 1. Creación de la base de datos
CREATE DATABASE evaluacion4_db;

-- 2. Creación de usuario específico con contraseña
CREATE USER evaluacion4_user WITH PASSWORD 'evaluacion4_pass_segura';

-- 3. Configuración recomendada de sesión para Django
ALTER ROLE evaluacion4_user SET client_encoding TO 'utf8';
ALTER ROLE evaluacion4_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE evaluacion4_user SET timezone TO 'America/Santiago';

-- 4. Asignación de privilegios sobre la base de datos al usuario específico
GRANT ALL PRIVILEGES ON DATABASE evaluacion4_db TO evaluacion4_user;

-- (En PostgreSQL 15+, otorgar permisos sobre el esquema public)
\c evaluacion4_db
GRANT ALL ON SCHEMA public TO evaluacion4_user;
