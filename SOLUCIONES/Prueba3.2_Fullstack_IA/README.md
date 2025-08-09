# Prueba 3.2 – Fullstack con uso de Inteligencia Artificial (Sistema de Cine)

Escribo este README en primera persona porque dirigí a las IAs (GPT‑5, Claude‑4‑Sonnet Max y Cursor Pro) con mis prompts y tomé decisiones por ensayo y error. Construí un sistema de cine con backend en Django y frontend en React (Vite + Bootstrap), con selección de asientos, compra de entradas y recibo tipo TPV.

## 1) Stack y estructura

- Backend: Django 4 + Django REST Framework + drf-yasg (Swagger)
- DB: SQLite (desarrollo)
- Frontend: React + Vite + Bootstrap (JavaScript)
- CORS: django-cors-headers
- Docs API: Swagger en `/docs/`
- Carpeta: `SOLUCIONES/Prueba3.2_Fullstack_IA/`
  - `cinema_backend/`, `cinema/` (Django)
  - `frontend/` (React)

## 2) Cómo ejecutar

### 2.1 Backend (Django)
```bash
python -m venv venv
venv/Scripts/activate
pip install -r requirements.txt
venv/Scripts/python manage.py migrate
venv/Scripts/python manage.py runserver 8001
```
- Admin: `http://localhost:8001/admin/`
- Swagger: `http://localhost:8001/docs/`

### 2.2 Frontend (React)
```bash
# dentro de SOLUCIONES/Prueba3.2_Fullstack_IA/frontend
# .env
VITE_API_BASE_URL=http://localhost:8001/api/cinema

npm install
npm run dev   # http://localhost:8080
```
Nota CORS: en `cinema_backend/settings.py` agregué `http://localhost:8080` y `http://127.0.0.1:8080` a `CORS_ALLOWED_ORIGINS`.

## 3) Endpoints clave
- GET `/api/cinema/movies/` – Cartelera
- GET `/api/cinema/movies/{id}/` – Detalle
- GET `/api/cinema/movies/{id}/sessions/?date=YYYY-MM-DD` – Sesiones por fecha
- GET `/api/cinema/sessions/{id}/seats/` – Asientos de la sesión
- POST `/api/cinema/tickets/purchase/` – Comprar entrada
- GET `/api/cinema/tickets/{reference}/` – Consultar entrada
- GET `/api/cinema/status/` – Salud del sistema

## 4) Flujo funcional
1. Ver cartelera (pósters, duración, rating, nº funciones)
2. Elegir película y fecha → ver horarios disponibles
3. Seleccionar sesión → ver mapa de asientos (disponible/ocupado)
4. Completar datos del cliente → confirmar compra
5. Ver recibo tipo TPV (imprimible) con referencia y totales
6. Reintentar mismo asiento en la sesión → aparece como no disponible ✅

## 5) Problemas reales y cómo los resolví
- **CORS 8080**: el fetch desde `localhost:8080` fallaba; añadí esos orígenes en `CORS_ALLOWED_ORIGINS`.
- **.env faltante** (frontend): definí `VITE_API_BASE_URL` apuntando al backend.
- **Pósters inválidos** (example.com): reemplacé por URLs reales de TMDB (`image.tmdb.org`) y dejé opción de placeholder.
- **Error React “Objects are not valid as a React child”**: el backend enviaba objetos anidados; cambié a serializers planos (`movie_title`, `cinema_hall_name`, etc.).
- **Unicidad de sesiones**: respeté `unique_together (sala, fecha, hora)` al generar datos para evitar colisiones.
- **Recibo básico**: rediseñé `TicketView` a un recibo TPV (monoespaciado, líneas punteadas, totales, botón imprimir).

## 6) Pruebas rápidas
- `GET http://localhost:8001/api/cinema/status/` → debe mostrar conteos
- Flujo UI: cartelera → fecha → sesión → asientos → compra → ticket
- Intento de comprar el mismo asiento → ocupado/no disponible

## 7) Uso de IA (resumen)
- GPT‑5: ideación y arquitectura
- Cursor Pro: refactors y navegación del repo
- Claude‑4‑Sonnet Max: revisión de UX y bordes
- Yo tomé decisiones, probé y corregí hasta cerrar cada punto

## 8) Postman y diagrama
- Postman: validé los endpoints principales (status, movies, sessions, seats, purchase, ticket) con colecciones básicas.
- Diagrama: elaboré el flujo en www.mermaidchart.com (versión incluida como referencia en la documentación).

---
Para más detalle, ver `DOCUMENTO_TECNICO_PRUEBA3.2.md` (lo escribí en primera persona con los errores y aprendizajes reales).
