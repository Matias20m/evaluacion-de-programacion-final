# Evaluación N.° 4 - Programación Backend
## Seguridad, Autenticación, Permisos, Grupos y Documentación de APIs (`drf-yasg`)

### Descripción General
Proyecto Backend acumulativo desarrollado con **Django 4.2** y **Django REST Framework (DRF)** que mantiene operativo el modelo de datos (`Categoria`, `Producto`, `Cliente`, `Pedido`), el CRUD web mediante Vistas Basadas en Clases (CBV) y los endpoints RESTful, incorporando:
1. **Autenticación basada en sesiones de Django:** Inicio y cierre de sesión (`/accounts/login/` y `/accounts/logout/`) con cookies `HttpOnly`.
2. **Protección de vistas y control de acceso por roles:** Uso de `LoginRequiredMixin` y `PermissionRequiredMixin` (`raise_exception = True` para respuestas HTTP `403 Forbidden`) en vistas web, y `DjangoModelPermissions` en los `ModelViewSet` de la API REST.
3. **Gestión de Grupos y Permisos:** Roles preconfigurados (`Administradores`, `Consultores`, `Operadores`) administrables desde `/admin/`.
4. **Documentación automática de APIs:** Interfaces interactivas **Swagger UI** (`/swagger/`) y **ReDoc** (`/redoc/`) generadas con `drf-yasg`.
5. **Seguridad de credenciales:** Carga de `SECRET_KEY` y parámetros sensibles mediante variables de entorno (`.env` excluido en `.gitignore` y plantilla `.env.example` versionada).

---

### Instalación y Puesta en Marcha

1. **Crear y activar entorno virtual:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

2. **Instalar dependencias:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Configurar variables de entorno:**
   Copiar `.env.example` como `.env` (ya incluido en este paquete para desarrollo local) y definir `SECRET_KEY`.

4. **Aplicar migraciones y cargar grupos, permisos y usuarios:**
   ```powershell
   python manage.py migrate
   python manage.py setup_roles
   ```

5. **Iniciar el servidor de desarrollo:**
   ```powershell
   python manage.py runserver
   ```

---

### Credenciales y Roles Configurados (`python manage.py setup_roles`)

| Usuario | Contraseña | Grupo Asignado | Permisos |
| :--- | :--- | :--- | :--- |
| `admin` | `admin1234` | `Administradores` | Superusuario + CRUD completo (`add`, `change`, `delete`, `view`) |
| `consultor` | `consultor1234` | `Consultores` | Solo lectura (`view_*`) — recibe **HTTP 403** al crear, editar o eliminar |
| `operador` | `operador1234` | `Operadores` | Lectura y creación (`view_*`, `add_*`) — recibe **HTTP 403** al editar o eliminar |

---

### Rutas Principales del Sistema

#### Autenticación y Administración
- `/accounts/login/` — Inicio de sesión por formulario (`LoginView`)
- `/accounts/logout/` — Cierre de sesión seguro vía `POST` (`LogoutView`)
- `/admin/` — Administración de usuarios, grupos y permisos

#### Documentación Automática de API (`drf-yasg`)
- `/swagger/` — Interfaz interactiva Swagger UI
- `/redoc/` — Documentación estructurada ReDoc
- `/swagger.json` — Esquema OpenAPI en formato JSON

#### Interfaz Web CRUD Protegida (CBV)
- `/` — Panel principal protegido (`LoginRequiredMixin`)
- `/categorias/` — CRUD Categorías (`LoginRequiredMixin` + `PermissionRequiredMixin`)
- `/productos/` — CRUD Productos (`LoginRequiredMixin` + `PermissionRequiredMixin`)
- `/clientes/` — CRUD Clientes (`LoginRequiredMixin` + `PermissionRequiredMixin`)
- `/pedidos/` — CRUD Pedidos (`LoginRequiredMixin` + `PermissionRequiredMixin`)

#### Endpoints API REST (`DjangoModelPermissions`)
- `/api/categorias/`
- `/api/productos/`
- `/api/clientes/`
- `/api/pedidos/`
