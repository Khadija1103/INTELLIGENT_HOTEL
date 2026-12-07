\# TASKFLOW SECURE 4.0

\## Módulo 4 – Seguridad, autenticación y despliegue con Docker



\### 1. Descripción del proyecto



TaskFlow Secure es una aplicación web desarrollada con Django y Django REST Framework para la gestión de tareas. Este módulo amplía la solución mediante mecanismos de autenticación, autorización, validación de datos y configuración segura del entorno de ejecución.



También incorpora la preparación del proyecto para su empaquetado y ejecución mediante Docker.



\### 2. Tecnologías utilizadas



\- Python 3.12 (imagen de ejecución Docker).

\- Django 5.2.19.

\- Django REST Framework 3.16.1.

\- SQLite.

\- python-dotenv 1.2.4.

\- Docker.

\- Docker Compose.



\### 3. Funcionalidades de seguridad



\*\*Autenticación de usuarios\*\*



La aplicación incorpora inicio y cierre de sesión mediante el sistema de autenticación de Django.



Rutas principales:



\- `/accounts/login/`: inicio de sesión.

\- `/accounts/logout/`: cierre de sesión.

\- `/admin/`: administración de Django.



\*\*Control de acceso\*\*



\- La consulta de tareas está disponible públicamente.

\- La creación de tareas desde la interfaz web requiere autenticación.

\- La API permite consultas públicas.

\- Las operaciones de creación, actualización y eliminación mediante API requieren autenticación.



\*\*Validación de datos\*\*



El sistema valida la descripción de las tareas:



\- No permite descripciones vacías.

\- Elimina espacios innecesarios al inicio y al final.

\- Limita la descripción a 255 caracteres.



\*\*Protección CSRF\*\*



Los formularios web utilizan tokens CSRF para proteger las solicitudes que modifican información.



\### 4. API REST



La API está desarrollada mediante Django REST Framework.



Ruta principal:



`/api/`



Recurso de tareas:



`/api/tareas/`



Las operaciones de escritura requieren autenticación mediante los mecanismos configurados en Django REST Framework.



\### 5. Variables de entorno



La configuración sensible y los parámetros de ejecución se gestionan mediante variables de entorno.



| Variable | Descripción |

|---|---|

| DJANGO\_SECRET\_KEY | Clave secreta de Django. |

| DJANGO\_DEBUG | Activa o desactiva el modo de depuración. |

| DJANGO\_ALLOWED\_HOSTS | Hosts autorizados. |

| DJANGO\_CSRF\_TRUSTED\_ORIGINS | Orígenes confiables para CSRF. |

| DJANGO\_SECURE\_SSL\_REDIRECT | Controla la redirección HTTPS. |

| DJANGO\_DB\_PATH | Ruta de la base de datos SQLite. |



El archivo `.env` contiene la configuración local y está excluido del control de versiones mediante `.gitignore` y del contexto de construcción Docker mediante `.dockerignore`.



El archivo `.env.example` proporciona una plantilla de configuración sin credenciales reales.



\### 6. Instalación y ejecución local



1\. Activar el entorno virtual.

2\. Instalar las dependencias:



`pip install -r requirements.txt`



3\. Configurar las variables del archivo `.env`.

4\. Aplicar migraciones:



`python manage.py migrate`



5\. Crear un usuario administrador:



`python manage.py createsuperuser`



6\. Ejecutar el servidor:



`python manage.py runserver`



Dirección local:



`http://127.0.0.1:8000/`



\### 7. Pruebas automatizadas



La aplicación incorpora pruebas para verificar:



\- Consulta pública de tareas.

\- Restricción de creación para usuarios no autenticados.

\- Creación de tareas por usuarios autenticados.

\- Validación de descripciones.

\- Restricción de operaciones de escritura en la API.

\- Creación, actualización y eliminación mediante API con autenticación.



Comandos de verificación:



`python manage.py check`



`python manage.py test`



\*\*Resultado de la última ejecución registrada:\*\*



\- 20 pruebas ejecutadas.

\- 20 pruebas aprobadas.

\- 0 errores.

\- 0 fallos.



\### 8. Empaquetado con Docker



El proyecto incorpora los siguientes archivos:



\- `Dockerfile`: define la imagen y los pasos de construcción.

\- `docker-compose.yml`: configura el servicio web, los puertos, las variables y el volumen persistente.

\- `.dockerignore`: excluye archivos innecesarios y secretos del contexto de construcción.



La configuración utiliza un volumen persistente para almacenar la base de datos SQLite en `/data/db.sqlite3`.



\*\*Construir la imagen:\*\*



`docker compose build`



\*\*Iniciar el servicio:\*\*



`docker compose up -d`



\*\*Consultar los contenedores:\*\*



`docker compose ps`



\*\*Consultar registros:\*\*



`docker compose logs --tail 50`



\*\*Detener el servicio:\*\*



`docker compose down`



La ejecución de estos comandos requiere que Docker Engine esté disponible.



\### 9. Persistencia de datos



La base de datos SQLite utiliza una ruta configurable mediante `DJANGO\_DB\_PATH`.



En Docker, los datos se almacenan en un volumen denominado `taskflow\_data`, separado de los archivos de aplicación.



Esto permite conservar la información cuando se reinicia o reemplaza el contenedor.



\### 10. Estructura principal del proyecto



\- `config/`: configuración y rutas del proyecto.

\- `tareas/`: aplicación de gestión de tareas.

\- `tareas/templates/`: plantillas HTML.

\- `requirements.txt`: dependencias.

\- `.env`: variables locales.

\- `.env.example`: plantilla de configuración.

\- `.gitignore`: exclusiones de Git.

\- `.dockerignore`: exclusiones de Docker.

\- `Dockerfile`: construcción de la imagen.

\- `docker-compose.yml`: orquestación del servicio.

\- `README\_MODULO\_4.md`: documentación del módulo.



\### 11. Consideraciones de despliegue



Para un entorno de producción se deben configurar una clave secreta segura, `DEBUG=False`, hosts autorizados, orígenes CSRF confiables y HTTPS.



La configuración de desarrollo no debe utilizarse directamente en producción sin los ajustes correspondientes.



\### 12. Alcance y resultado



El Módulo 4 fortalece TaskFlow mediante autenticación, autorización, validación de información, protección CSRF, configuración mediante variables de entorno y preparación para despliegue en contenedores.



Las pruebas automatizadas verifican el funcionamiento de los controles de acceso y las operaciones principales.



La construcción y ejecución efectiva del contenedor quedan sujetas a la disponibilidad del motor Docker en el equipo de ejecución.

