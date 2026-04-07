# API de Usuarios y Autenticación (Identity Service)

Microservicio de gestión de usuarios y autenticación JWT para el sistema de E-Commerce distribuido.

## Tecnologías

- **Python 3.14** + **Django 6.0** + **Django REST Framework 3.16**
- **SQLite3** como base de datos
- **JWT** (JSON Web Tokens) para autenticación
- **drf-spectacular** para documentación Swagger/OpenAPI

## Instalación

```bash
# 1. Crear y activar entorno virtual (recomendado)
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Hacer migraciones
python manage.py makemigrations

# 4. Ejecutar migraciones
python manage.py migrate

# 5. Iniciar el servidor
python manage.py runserver
```

## Endpoints

| Método | URL | Descripción |
|--------|-----|-------------|
| `POST` | `/api/users/register/` | Registrar un nuevo cliente |
| `POST` | `/api/users/login/` | Autenticar y obtener token JWT |
| `GET` | `/api/users/<id>/profile/` | Obtener datos del usuario |

### Documentación interactiva

- **Swagger UI:** `http://localhost:8000/api/docs/`
- **ReDoc:** `http://localhost:8000/api/redoc/`
- **Schema OpenAPI:** `http://localhost:8000/api/schema/`

## Ejemplos de uso

### Registrar usuario

```bash
curl -X POST http://localhost:8000/api/users/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Juan Pérez",
    "email": "juan@example.com",
    "password": "miPassword123",
    "direccion": "Calle Falsa 123, CDMX"
  }'
```

**Respuesta (201):**
```json
{
  "message": "Usuario registrado exitosamente.",
  "user": {
    "id": 1,
    "nombre": "Juan Pérez",
    "email": "juan@example.com",
    "direccion": "Calle Falsa 123, CDMX"
  },
  "tokens": {
    "refresh": "eyJ...",
    "access": "eyJ..."
  }
}
```

### Login

```bash
curl -X POST http://localhost:8000/api/users/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "juan@example.com",
    "password": "miPassword123"
  }'
```

**Respuesta (200):**
```json
{
  "message": "Inicio de sesión exitoso.",
  "user": {
    "id": 1,
    "nombre": "Juan Pérez",
    "email": "juan@example.com",
    "direccion": "Calle Falsa 123, CDMX"
  },
  "tokens": {
    "refresh": "eyJ...",
    "access": "eyJ..."
  }
}
```

### Obtener perfil

```bash
curl http://localhost:8000/api/users/1/profile/
```

**Respuesta (200):**
```json
{
  "id": 1,
  "nombre": "Juan Pérez",
  "email": "juan@example.com",
  "direccion": "Calle Falsa 123, CDMX"
}
```

## Interacción con otros servicios

Esta API es un **proveedor de datos**:

- **Equipo 3 (Pedidos)** → Consume `GET /api/users/<id>/profile/` para validar que el usuario existe.
- **Equipo 5 (Envíos)** → Consume `GET /api/users/<id>/profile/` para obtener la dirección de entrega.

No depende de ningún otro microservicio.

## Estructura del proyecto

```
api-usuarios-autenticacion/
├── config/                # Configuración de Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── users/                 # App de usuarios
│   ├── models.py          # Modelo User personalizado
│   ├── serializers.py     # Serializers DRF
│   ├── views.py           # Vistas de la API
│   ├── urls.py            # Rutas de la app
│   ├── backends.py        # Backend de autenticación por email
│   └── admin.py           # Registro en admin
├── db.sqlite3             # Base de datos SQLite
├── manage.py
├── requirements.txt
└── README.md
```