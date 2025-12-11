# Taller Mecánico - Django + MySQL 

## Requisitos
- Python 3.11+
- MySQL 8+
- `pip install -r requirements.txt`

## Configuración
1. Crear base de datos y tablas:
   ```sql
   CREATE DATABASE taller_mecanico CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   USE taller_mecanico;
   ```

2. Copiar variables de entorno:
   ```bash
   cp .env.example .env
   # Editá .env con tus credenciales MySQL y SECRET_KEY
   ```

3. Ejecutar servidor:
   ```bash
   python manage.py runserver
   ```

4. Accesos:
   - Público: `/`, `/acerca/`, `/servicios/`, `/contacto/`, `/cotizacion/`
   - Empleados: `/login/` → usuario: `admin`, pass: `admin123`
   - Panel Admin: `/admin/`

## Estructura
- `tallerweb/settings.py`: Config general y `MYSQL_CONFIG`
- `taller/repo.py`: funciones CRUD con SQL crudo
- `taller/views.py`: lógica de vistas (negocio)
- `taller/templates/`: HTML con Bootstrap
- `taller/static/`: CSS/JS/IMG (poner logos e imágenes aquí)
- `taller/sql/schema.sql`: esquema y datos de ejemplo

