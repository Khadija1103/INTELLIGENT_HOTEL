# Cierre del Proyecto Integrador – Módulo 5

## INTELLIGENT HOTEL

API REST para la gestión de operaciones hoteleras, desarrollada con Python, Django y Django REST Framework.

## Arquitectura integrada

- accounts: autenticación, usuarios y roles.
- core: hoteles y áreas operativas.
- staff: empleados, cargos y turnos.
- events: espacios, eventos y asignaciones.
- services: tipos y solicitudes de servicio e historial.
- operations: tareas e incidentes operativos.

## Documentación y acceso

- API Swagger: /api/docs/
- Esquema OpenAPI: /api/schema/
- Autenticación: /api/auth/

## Verificaciones registradas

- 20 pruebas automatizadas aprobadas en la ejecución reportada.
- Django system check sin errores.
- Sin migraciones pendientes en la verificación reportada.
- Swagger y esquema API respondieron HTTP 200.

## Observaciones

Los avisos de colisión de nombres de enumeraciones en OpenAPI no impidieron generar el esquema.

El servidor runserver es de desarrollo y no constituye un despliegue de producción.

Las capturas reales de ejecución deben incorporarse en la carpeta evidencias. No se incluyen capturas simuladas.
