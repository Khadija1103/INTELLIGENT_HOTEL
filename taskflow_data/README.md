# TaskFlow Secure – Proyecto Integrador Módulo 5

## 1. Descripción

TaskFlow Secure es una aplicación web Back-End desarrollada con Python, Django y Django REST Framework para registrar, consultar, actualizar y eliminar tareas.

El proyecto integra programación en Python, arquitectura Django, persistencia relacional con SQLite, Django ORM, API REST, autenticación, autorización, validaciones y pruebas automatizadas.

## 2. Tecnologías

- Python 3.10 o superior.
- Django 5.2.19.
- Django REST Framework 3.16.1.
- SQLite.
- python-dotenv.
- HTML y CSS para la interfaz web.

## 3. Funcionalidades

- Consulta pública del listado de tareas.
- Creación de tareas desde la interfaz web para usuarios autenticados.
- Consulta y administración de tareas mediante API REST.
- Actualización completa o parcial de registros.
- Eliminación protegida mediante autenticación.
- Validación de descripciones obligatorias y longitud máxima de 255 caracteres.
- Administración de registros desde Django Admin.
- Persistencia de información mediante Django ORM.

## 4. Modelo de datos

### Entidad: Tarea

| Campo | Tipo / característica |
|---|---|
| id | Identificador automático |
| descripcion | Texto de máximo 255 caracteres |
| estado | pendiente, en_progreso o completada |
| fecha_creacion | Fecha y hora automática |

La aplicación utiliza SQLite como sistema de almacenamiento relacional. La estructura de la base de datos se administra mediante migraciones de Django.

## 5. Estructura del proyecto

- config/: configuración general y rutas del proyecto Django.
- tareas/: modelo, vistas, serializador, API, administración y pruebas.
- tareas/templates/: plantillas HTML.
- static/: archivos estáticos.
- manage.py: herramienta de administración de Django.
- requirements.txt: dependencias.
- .env.example: ejemplo de variables de entorno.
- Dockerfile y docker-compose.yml: configuración de contenedores.

## 6. Requisitos e instalación

Se requiere Python 3.10 o superior.

Clonar el repositorio y ubicarse en la carpeta del proyecto:

    cd taskflow_data

Crear y activar un entorno virtual en Windows PowerShell:

    py -m venv .venv
    .\.venv\Scripts\Activate.ps1

Instalar dependencias:

    pip install -r requirements.txt

Configurar las variables de entorno tomando como referencia .env.example. Crear un archivo .env local y establecer una clave secreta propia. No publicar este archivo ni compartir sus valores.

Aplicar migraciones:

    python manage.py migrate

Crear un usuario administrador:

    python manage.py createsuperuser

Ejecutar el servidor:

    python manage.py runserver

Abrir en el navegador:

    http://127.0.0.1:8000/

## 7. Variables de entorno y seguridad

La configuración utiliza variables de entorno para administrar parámetros sensibles y de ejecución:

- DJANGO_SECRET_KEY: clave secreta de Django.
- DJANGO_DEBUG: activa o desactiva el modo de depuración.
- DJANGO_ALLOWED_HOSTS: hosts autorizados.
- DJANGO_CSRF_TRUSTED_ORIGINS: orígenes de confianza para CSRF.
- DJANGO_DB_PATH: ubicación de la base de datos SQLite.

El archivo .env no debe incluirse en el repositorio. Se proporciona .env.example como referencia de configuración.

La aplicación incorpora middleware de seguridad de Django, protección CSRF, autenticación y permisos para las operaciones de escritura. En configuración de producción se contemplan opciones de cookies seguras, redirección HTTPS y HSTS.

## 8. Interfaz web

- Inicio y listado: /
- Crear tarea: /tareas/nueva/
- Inicio de sesión: /accounts/login/
- Administración: /admin/

El listado puede consultarse públicamente. La creación de tareas requiere iniciar sesión.

## 9. API REST

URL base:

    http://127.0.0.1:8000/api/tareas/

| Método | Endpoint | Operación |
|---|---|---|
| GET | /api/tareas/ | Listar tareas |
| POST | /api/tareas/ | Crear tarea |
| GET | /api/tareas/{id}/ | Consultar tarea |
| PUT | /api/tareas/{id}/ | Actualizar tarea |
| PATCH | /api/tareas/{id}/ | Actualizar parcialmente |
| DELETE | /api/tareas/{id}/ | Eliminar tarea |

Autenticación de la API:

    /api-auth/

Las consultas GET están disponibles públicamente. Las operaciones de creación, actualización y eliminación requieren autenticación.

Ejemplo de cuerpo JSON:

    {
      "descripcion": "Preparar informe semanal",
      "estado": "pendiente"
    }

Estados permitidos:

- pendiente
- en_progreso
- completada

## 10. Pruebas y verificación

Ejecutar todas las pruebas de la aplicación:

    python manage.py test tareas

Verificar la configuración:

    python manage.py check

Comprobar que no existan migraciones pendientes:

    python manage.py makemigrations --check --dry-run

Consultar el estado de las migraciones:

    python manage.py showmigrations

Las pruebas automatizadas verifican el acceso público, la autenticación, la creación, consulta, actualización y eliminación de tareas, así como las validaciones de datos de la interfaz y de la API.

## 11. Despliegue con Docker

El proyecto incluye Dockerfile y docker-compose.yml para construir y ejecutar la aplicación en un entorno de contenedores.

Desde la carpeta del proyecto:

    docker compose config
    docker compose build
    docker compose up

La ejecución efectiva requiere Docker Desktop y su motor de contenedores activo. La configuración de Compose puede validarse independientemente de que el motor esté disponible.

Para un despliegue público también se debe configurar el entorno de producción, una clave secreta segura, hosts permitidos, HTTPS y un servicio de base de datos apropiado.

## 12. Estado del proyecto

La aplicación cuenta con modelo de datos, migraciones, operaciones CRUD mediante ORM, API REST, autenticación, permisos, validaciones, administración y pruebas automatizadas.

El despliegue en contenedores está configurado; la ejecución del motor Docker debe verificarse en un equipo donde Docker Desktop esté funcionando.

## 13. Propósito académico

Este proyecto integra los conocimientos de Python, Django, bases de datos relacionales, ORM, desarrollo de API REST, autenticación, seguridad, pruebas y documentación correspondientes al proyecto integrador.
