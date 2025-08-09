# Resumen Ejecutivo – Pruebas de Selección Full Stack (en primera persona)

Soy un desarrollador junior que dirigió el trabajo con IA (GPT‑5, Claude‑4‑Sonnet Max y Cursor Pro) para construir tres ejercicios completos con enfoque práctico, documentación honesta y flujo de aprendizaje por ensayo–error.

## Objetivo general
Entregar soluciones funcionales, limpias y bien documentadas para:
- Prueba 1: Recolección y tratamiento de datos desde una API (Python).
- Prueba 2: Concurrencia con threads (Python).
- Prueba 3: Fullstack (Django + React) en dos partes:
  - 3.1 Panel de usuarios.
  - 3.2 Gestión de cine (cartelera, sesiones, asientos, compra, ticket TPV).

## Stack y organización
- Python 3, venv, pytest/pytest-django.
- Django 4 + DRF, drf-yasg (Swagger), CORS.
- React + Vite + Bootstrap.
- DB: SQLite en desarrollo (prioricé velocidad y reproducibilidad).
- Estructura por carpetas con README y documento técnico por prueba.

## Mi pipeline real de uso de IA
- Ideación: pedí a GPT‑5 propuestas de arquitectura y a Claude validación de casos borde.
- Diseño UI: usé Lovable como guía (no copia) para acelerar el arranque del frontend.
- Backend/API: con GPT‑5 y Cursor Pro creé modelos/serializers/views y documentación Swagger.
- Refactor/Debug: Cursor Pro me permitió navegar y ajustar rápido cambios en varios archivos.
- Testing/QA: validé flujos en Swagger y UI, y usé pytest cuando era pertinente.
- Documentación: redacté en primera persona decisiones, errores y aprendizajes.

## Retos que resolví y por qué decidí esas soluciones
- Entornos/Imports (P1, P2): ajusté `sys.path` y mantuve venv por carpeta para evitar conflictos.
- CORS (P3.1/3.2): abrí orígenes correctos (5173/8080) porque Vite no usaba el puerto 3000.
- DB (P3.1): usé SQLite cuando `psycopg2-binary` falló; prioricé funcionalidad y tiempos.
- Formatos JSON (P3.1): el frontend esperaba array y la API devolvía `{users: []}`; adapté parsing/errores.
- Objetos anidados (P3.2): cambié a serializers planos para evitar el error de React “Objects are not valid as a React child”.
- Unicidad de sesiones (P3.2): generé funciones respetando `(sala, fecha, hora)` para no romper la restricción.
- Pósters (P3.2): reemplacé URLs dummy por imágenes reales de TMDB; dejé placeholder como fallback.
- Ticket (P3.2): rediseñé el recibo a estilo TPV (monoespaciado, líneas punteadas, totales, imprimir) para mejor UX.

## Resultados
- Prueba 1: función `get_api_data` + tests sin mocks + documentación de decisiones.
- Prueba 2: concurrencia determinista con `threading.Event` + tests + guía clara.
- Prueba 3.1: CRUD de usuarios, validaciones, admin y documentación del proceso real (errores de puertos/CORS, admin, etc.).
- Prueba 3.2: flujo completo de cine (cartelera → sesiones → asientos → compra → ticket TPV) con Swagger y `.env` para el frontend.

## Autoevaluación (impacto de la IA y mejoras)
- Impacto: aceleré ideación, documentación y refactors, manteniendo control sobre arquitectura y decisiones.
- Aprendizaje: profundicé en CORS, validaciones en DRF, diseño de serializers, y UX de recibos.
- Próximos pasos: añadir cancelación de tickets, paginación/búsqueda en cartelera, y pruebas automatizadas E2E.

## Dónde leer más
- Prueba 1: `SOLUCIONES/Prueba1_API_Recoleccion/README.md` y `DOCUMENTO_TECNICO_PRUEBA1.md`.
- Prueba 2: `SOLUCIONES/Prueba2_Concurrencia/README.md` y `DOCUMENTO_TECNICO_PRUEBA2.md`.
- Prueba 3.1: `SOLUCIONES/Prueba3.1_Panel_Usuarios/README.md` y `DOCUMENTO_TECNICO_PRUEBA3.1.md`.
- Prueba 3.2: `SOLUCIONES/Prueba3.2_Fullstack_IA/README.md` y `DOCUMENTO_TECNICO_PRUEBA3.2.md`.

> Nota: Toda la documentación está en primera persona y refleja mi proceso real de prueba y error con IA, dejando claro qué decisiones tomé y por qué.
