# Prueba 3.1 - Django + React: Panel de Usuarios

## Mi Objetivo
He desarrollado una aplicación fullstack que incluye:
- **Backend**: Django con API REST para gestión de usuarios
- **Frontend**: React con Bootstrap para interfaz responsive
- **Base de datos**: PostgreSQL (alternativa SQLite)
- **Integración**: API externa de validación

## Mis Funcionalidades Implementadas

### Backend (Django) que desarrollé:
- Formulario para introducir información de usuarios con validaciones
- API endpoints `post_user` y `get_users` 
- Validación de preferencias (pares/impares, duplicados)
- Integración con API externa de pruebas
- Manejo de errores y casos borde
- Modelos relacionales (Usuario y Preferencias)

### Frontend (React) que diseñé:
- Formulario responsive con Bootstrap
- Grid de tarjetas de usuarios adaptativos
- Diseño para PC y smartphone
- Enlaces mailto para correos electrónicos
- Ordenamiento alfabético de preferencias
- Fondo verde para afiliados, gris para no afiliados

## Configuración del Entorno

### 1. Crear entorno virtual
```bash
python -m venv venv
```

### 2. Activar entorno virtual
```bash
# Windows
venv\Scripts\activate
```

### 3. Instalar dependencias del backend
```bash
pip install -r requirements.txt
```

### 4. Configurar base de datos
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Ejecutar servidor Django
```bash
python manage.py runserver
```

### 6. Configurar React (en otra terminal)
```bash
cd frontend
npm install
npm run dev    # Para Vite (puerto 5173)
# o npm start  # Para Create React App (puerto 3000)
```

## Mi Estructura del Proyecto

```
Prueba3.1_Panel_Usuarios/
├── backend/                 # Mi proyecto Django
│   ├── manage.py
│   ├── core/               # Configuración principal
│   ├── users/              # App de usuarios que creé
│   └── api/                # Mis API endpoints
├── frontend/               # Mi aplicación React
│   ├── src/
│   ├── public/
│   └── package.json
├── requirements.txt
├── README.md
└── DOCUMENTO_TECNICO_PRUEBA3.1.md
```

## Mis API Endpoints
- `POST /api/users/` - Crear usuario con validaciones
- `GET /api/users/` - Obtener lista de usuarios

## Características Técnicas que Implementé
- **Validaciones**: Preferencias pares/impares, duplicados, emails únicos
- **Diseño Responsive**: Bootstrap para PC y móvil
- **Base de datos**: Relacional con modelos separados
- **API externa**: Integración con servidor de pruebas
- **Manejo de errores**: Validaciones y mensajes informativos

## Testing y Validación
### Cómo probar la API con Postman
1) Estado: `GET http://localhost:8000/api/users/status/`
2) Crear usuario: `POST http://localhost:8000/api/users/` con JSON de ejemplo (ver documento técnico)
3) Listar: `GET http://localhost:8000/api/users/`
4) Admin: `http://localhost:8000/admin/`

### Casos de prueba validados
- ✅ Usuarios con preferencias numéricas (pares e impares)
- ✅ Usuarios con preferencias no numéricas
- ✅ Validación de emails únicos
- ✅ Validación de nombres únicos
- ✅ Formateo correcto de respuestas JSON

## Diagrama
- Elaboré el flujo en www.mermaidchart.com (referencia incluida en el documento técnico y en el README global).
