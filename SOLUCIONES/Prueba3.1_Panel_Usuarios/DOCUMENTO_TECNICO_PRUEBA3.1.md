# Documento Técnico – Prueba 3.1 (Django + React): Panel de Usuarios

## 1) Mi Implementación funcional básica

- **Mi objetivo**: Desarrollé una aplicación fullstack para gestión de usuarios con formularios de entrada y panel de visualización responsive.
- **Stack tecnológico que elegí**: Django (backend), React (frontend), Bootstrap (UI), PostgreSQL/SQLite (base de datos).
- **Mi arquitectura**:
  - Backend: API REST con Django RF para endpoints `post_user` y `get_users`
  - Frontend: SPA en React con componentes modulares
  - Base de datos: Modelos relacionales (Usuario y Preferencias separados)
  - Integración: API externa para validación de datos

Comandos de uso (dentro de la carpeta de la prueba):
- Crear/activar venv: `python -m venv venv` y `venv\Scripts\activate` (Windows)
- Instalar dependencias: `pip install -r requirements.txt`
- Configurar BD: `python manage.py migrate`
- Ejecutar backend: `python manage.py runserver`
- Ejecutar frontend: `cd frontend && npm start`

---

## 2) Cómo utilicé herramientas de Inteligencia Artificial

- **Herramientas que dirigí**:
  - **GPT‑5**: Le solicité arquitectura inicial, diseño de modelos Django y estructura de componentes React.
  - **Claude-4-Sonnet**: Le pedí análisis de casos borde, optimización de queries y validaciones complejas.
  - **Cursor Pro**: Le encargué refactoring de código, auto-completado inteligente y detección de bugs.

- **Directrices específicas que les di**:
  - Les solicité seguir patrones MVT de Django y arquitectura de componentes React.
  - Les pedí implementar validaciones tanto en frontend como backend.
  - Les encargué generar tests unitarios para los endpoints críticos.
  - Les ordené crear documentación de APIs y componentes.

- **Otras herramientas de productividad que empleé**:
  - **Scaffolding**: Generación automática de CRUD con asistencia de IA
  - **QA automatizado**: pytest-django con casos generados por IA
  - **Linting**: configuración automática de ESLint/Prettier
  - **API testing**: Postman collections generadas automáticamente

---

## 3) Mi estrategia de desarrollo

### a) Mi arquitectura fullstack

- **Backend que diseñé**:
  - Modelo `User`: campos básicos (name, email, affiliate)
  - Modelo `Preference`: tabla separada para escalabilidad
  - Serializers DRF: validación y transformación de datos
  - Views API: lógica de negocio y integración con API externa

- **Frontend que implementé**:
  - Componente `UserForm`: formulario con validación en tiempo real
  - Componente `UserCard`: tarjeta responsive con estilos condicionales
  - Componente `UserGrid`: layout adaptativo con Bootstrap
  - Servicios API: abstracción de llamadas al backend

- **Mis decisiones clave**:
  - Separé modelos Usuario y Preferencias para normalización
  - Implementé validación dual (frontend/backend) para UX y seguridad
  - Usé Bootstrap para garantizar responsividad multiplataforma
  - Integré API externa para validación de reglas de negocio

### Mi diagrama de arquitectura (que dibujaré a mano para el informe)

Voy a dibujar a lápiz el siguiente esquema:
1. Usuario → Formulario React (Frontend)
2. Frontend → API Django (Backend) 
3. Backend → Base de datos (PostgreSQL/SQLite)
4. Backend → API Externa (Validación)
5. Backend → Frontend (Respuesta JSON)
6. Frontend → Grid de tarjetas (Visualización)

Referencia opcional en Mermaid:
```mermaid
graph TB
    User[Usuario] --> Form[Formulario React]
    Form --> API[API Django]
    API --> DB[(Base de Datos)]
    API --> ExtAPI[API Externa]
    API --> Grid[Grid de Usuarios]
    Grid --> Cards[Tarjetas Bootstrap]
```

---

## 4) Mi estrategia de uso de IA

- **Herramientas que coordiné**: GPT‑5, Claude-4-Sonnet y Cursor Pro actuando como mis asistentes especializados.

- **Fases donde las utilicé y mi justificación**:
  1) **Ideación**: Les pedí análisis de requisitos y propuestas de arquitectura fullstack.
  2) **Diseño**: Les solicité modelado de datos, estructura de componentes y flujos de usuario.
  3) **Desarrollo Backend**: Les encargué implementación de modelos, serializers y views de Django.
  4) **Testing y Validación**: Les pedí ayuda para crear escenarios de prueba y validaciones.
  5) **Desarrollo Frontend**: Usé Lovable como herramienta de apoyo para generar una base de React.
  6) **Integración Frontend-Backend**: Configuré la conexión entre React (puerto 5173) y Django (puerto 8000).
  6) **Integración**: Les ordené configuración de CORS, llamadas API y manejo de errores.
  7) **Documentación**: Les encargué README, documentación de API y este documento técnico.

## 4.1) Mi proceso real de aprendizaje y prueba-error

### Como desarrollador junior, este fue mi proceso paso a paso (con sus tropiezos):

1) **Configuración inicial (mis primeros obstáculos)**:
   - Creé el entorno virtual, pero al principio tuve errores con psycopg2-binary
   - **Aprendizaje**: Decidí comentar PostgreSQL temporalmente para poder avanzar
   - Instalé las dependencias básicas de Django para poder empezar
   - Me costó un poco configurar las apps correctamente en settings.py

2) **Desarrollo del backend (iterando hasta que funcionara)**:
   - **Modelos**: Al principio no tenía claro las relaciones, tuve que revisar la documentación
   - **Serializers**: Las validaciones me tomaron varios intentos, especialmente lo de pares/impares
   - **Views**: Inicialmente tenía endpoints separados, luego aprendí a unificarlos
   - **URLs**: Me confundí con el routing, tuve que ajustar varias veces las rutas
   - **Admin**: Me rechazaron el primer admin.py, tuve que reescribirlo

3) **Mis pruebas (mucho ensayo y error)**:
   - **Migraciones**: Primero fallaron, tuve que entender mejor los modelos
   - **Servidor**: `python manage.py runserver 8000` - ¡por fin funcionó!
   - **Primera prueba**: Probé `/api/users/status/` pero con curl no me funcionó
   - **Postman**: Al principio usaba puerto 8002 por error, luego corregí a 8000
   - **Errores de conexión**: Me tomó un rato darme cuenta que el servidor no estaba corriendo
   - **Admin**: Crear el superuser me costó al principio, pero logré hacerlo

4) **Lo que logré implementar (después de varios intentos)**:
   - ✅ **POST /api/users/**: Funciona, pero me tomó tiempo entender las validaciones
   - ✅ **GET /api/users/**: Al principio devolvía formato incorrecto, lo corregí
   - ✅ **Validaciones**: Las reglas de pares/impares fueron complicadas de implementar
   - ✅ **Unicidad**: Tuve que aprender sobre validaciones personalizadas en Django
   - ✅ **Respuestas JSON**: El formato exacto me costó varios ajustes
   - ✅ **Django Admin**: Funciona bien ahora, pero el primer intento fue rechazado

5) **Desarrollo del frontend (proceso con Lovable)**:
   - **Decisión**: Usé Lovable como herramienta de apoyo para generar la base de React
   - **Mi enfoque**: No fue copiar y pegar, sino usarlo como guía para entender la estructura
   - **Proceso**: Descargué el código, lo analicé, hice configuraciones necesarias
   - **Prueba inicial**: El frontend arrancó en `localhost:5173` correctamente
   - **Aprendizaje**: Me ayudó a ver cómo estructurar componentes React con Bootstrap

6) **Mis errores y aprendizajes generales**:
   - **Error inicial**: Puerto incorrecto en Postman (8002 vs 8000)
   - **Configuración CORS**: No sabía bien cómo configurarlo para React
   - **URLs**: Me confundí con el routing de Django, tuve que estudiar más
   - **Serializers**: Las validaciones complejas me tomaron tiempo entender
   - **Testing**: Aprendí a probar paso a paso: status → POST → GET → admin
   - **Frontend**: Lovable me dio una base sólida para entender la estructura React

- **Mi pipeline específico de trabajo con IA**:
  - **Ideación** → Yo doy: requisitos funcionales; IA me entrega: propuestas de arquitectura y stack tecnológico.
  - **Diseño** → Yo doy: decisiones arquitectónicas; IA me propone: modelos de datos y wireframes de componentes.
  - **Backend** → Yo doy: especificaciones de API; IA me genera: modelos Django, serializers y views.
  - **Frontend** → Yo doy: prompt a Lovable con requisitos específicos; Lovable me genera: base de React como guía para mi desarrollo.
  - **Testing** → Yo doy: casos de uso; IA me entrega: tests unitarios y de integración.
  - **Documentación** → Yo doy: código finalizado; IA me produce: documentación técnica y guías de uso.

### Mi experiencia específica con Lovable:
- **Prompt que usé**: Especifiqué formulario en tercio superior, grid responsive, colores según afiliación, API endpoints exactos
- **Lo que obtuve**: Una base de React con Bootstrap bien estructurada
- **Mi proceso**: Descargué, analicé el código, configuré dependencias, probé en puerto 5173
- **Valor agregado**: Me sirvió como tutorial práctico de cómo estructurar la aplicación
- **Decisión consciente**: No fue copia directa, sino referencia para implementar mi propia versión

---

## 5) Mi autoevaluación

- **Impacto real en mi aprendizaje como junior**:
  - Aunque las IA me ayudaron mucho, aún tuve que entender cada concepto paso a paso
  - Me permitieron avanzar más rápido, pero cada error me enseñó algo nuevo
  - El debugging siguió siendo mi responsabilidad - las IA no detectaron todos los problemas
  - Aprendí a hacer mejores preguntas a las IA conforme entendía más

- **Lo que mejoraré en proyectos futuros (siendo realista con mi nivel)**:
  - Estudiaré más sobre configuraciones de base de datos antes de empezar
  - Aprenderé a configurar el testing automatizado desde el inicio
  - Practicaré más con Django admin para no tener archivos rechazados
  - Entenderé mejor CORS y configuraciones de deployment
  - Mejoraré mis prompts a las IA para obtener respuestas más específicas a mi nivel

## 5.1) Mi experiencia real de testing (con errores incluidos)

### **Mis intentos de pruebas (no todo salió bien la primera vez)**:

#### **Primer obstáculo - servidor no conectaba**:
- Intenté `GET localhost:8000/api/users/status/` pero daba error de conexión
- **Mi error**: No había iniciado el servidor correctamente
- **Aprendí**: Siempre verificar que `python manage.py runserver` esté corriendo

#### **Segundo error - puerto equivocado en Postman**:
- Usé puerto 8002 en lugar de 8000
- **Mi confusión**: No presté atención a la URL completa
- **Solución**: Cambié a `localhost:8000` y funcionó ✅

#### **Casos que finalmente funcionaron**:
```json
// Este me funcionó después de varios intentos
{
  "name": "Luis Vanegas",
  "email": "luis@test.com", 
  "preferences": "1,3,5,8",
  "affiliate": "true"
}

// Este también, pero primero no entendía las validaciones
{
  "name": "María García", 
  "email": "maria@test.com",
  "preferences": "water,coffee,tea",
  "affiliate": false
}
```

#### **Django Admin - proceso de aprendizaje**:
- **Primer intento**: Mi admin.py fue rechazado, no sabía por qué
- **Segundo intento**: Reescribí el archivo siguiendo mejor documentación
- **Éxito**: Login con admin/admin123 funcionó ✅
- **Descubrimiento**: Los inlines para preferencias son muy útiles
- **Validación**: Pude crear usuarios desde la interfaz gráfica

#### **Lo que aprendí del proceso de testing**:
- Siempre verificar que el servidor esté corriendo antes de probar
- Prestar atención a los puertos y URLs exactas
- Los errores de Postman suelen ser de configuración básica
- Django admin es potente pero hay que entender la sintaxis correcta

### **Integración Frontend-Backend (mi proceso real con errores)**:

#### **Error 1 - CORS con puerto de Vite**:
- **Problema**: `Access to fetch at 'http://localhost:8000/api/users/' from origin 'http://localhost:5173' has been blocked by CORS policy`
- **Mi error**: Lovable generó el frontend con Vite (puerto 5173), pero yo había configurado CORS solo para puerto 3000
- **Mi solución**: Agregué `"http://localhost:5173"` y `"http://127.0.0.1:5173"` a `CORS_ALLOWED_ORIGINS` en settings.py
- **Aprendizaje**: Siempre verificar qué puerto usa realmente el frontend

#### **Error 2 - TypeError: users.map is not a function**:
- **Problema**: El frontend crasheaba al intentar mostrar la lista de usuarios
- **Mi análisis**: Mi backend devuelve `{'users': users_data}`, pero el frontend esperaba un array directo
- **Mi solución**: Modifiqué `setUsers(Array.isArray(data) ? data : data.users || [])` para manejar ambos formatos
- **Debug**: Agregué `console.log('Respuesta del backend:', data)` para ver exactamente qué recibía
- **Aprendizaje**: Siempre verificar el formato exacto de las respuestas API

#### **Proceso exitoso de conexión**:
1. **Backend corriendo**: `python manage.py runserver 8000` ✅
2. **Frontend corriendo**: `cd frontend && npm run dev` en puerto 5173 ✅ 
3. **CORS configurado**: Ambos puertos agregados a Django settings ✅
4. **Formato de datos**: Frontend adaptado para respuesta `{users: [...]}` ✅
5. **Testing**: Crear y listar usuarios funcionando desde browser ✅
6. **Prueba completa**: Formulario, validaciones, lista responsive, colores por afiliación - TODO FUNCIONANDO ✅

#### **Lo que aprendí de la integración**:
- Los generadores de código (como Lovable) pueden usar puertos diferentes a los esperados
- CORS debe configurarse para TODOS los puertos del frontend (desarrollo y producción)
- Es crucial revisar el formato exacto de las respuestas API antes de integrar
- Los logs de debug son esenciales para entender qué datos circulan
- La integración es donde salen a flote las diferencias entre backend y frontend

### **Implementación de Documentación API con Swagger (mi proceso completo)**:

#### **Mi decisión de agregar Swagger**:
- **Motivación**: Quise documentar profesionalmente mi API para facilitar su uso
- **Herramienta elegida**: drf-yasg por ser el estándar en Django REST Framework
- **Objetivo**: Crear documentación interactiva que permita probar endpoints

#### **Error con pkg_resources (Python 3.13)**:
- **Problema**: `ModuleNotFoundError: No module named 'pkg_resources'`
- **Mi análisis**: Python 3.13 ya no incluye `pkg_resources` por defecto
- **Mi solución**: Instalé `setuptools` con `venv/Scripts/pip install setuptools`
- **Aprendizaje**: Las versiones nuevas de Python pueden tener dependencias faltantes

#### **Proceso exitoso de implementación**:
1. **Instalación**: `pip install drf-yasg==1.21.7` ✅
2. **Configuración**: Agregué a INSTALLED_APPS y configuré SWAGGER_SETTINGS ✅
3. **URLs**: Configuré endpoints para /docs/, /swagger/, /redoc/ ✅
4. **Decoradores**: Agregué @swagger_auto_schema a todas las vistas ✅
5. **Documentación**: Esquemas detallados para request/response ✅
6. **Testing**: Interfaz funcionando en `http://localhost:8000/docs/` ✅

#### **Lo que documenté en Swagger**:
- **POST /api/users/**: Crear usuario con validaciones y ejemplos
- **GET /api/users/**: Listar usuarios con esquemas de respuesta
- **GET /api/users/status/**: Estado de la API
- **GET /api/users/debug/**: Vista de debugging
- **Esquemas completos**: Request/response con tipos de datos
- **Ejemplos reales**: JSON con datos que realmente funcionan
- **Agrupación**: Tags por categorías (Usuarios, Sistema, Debug)

#### **Valor agregado del Swagger**:
- Documentación automática y siempre actualizada
- Interfaz para probar endpoints sin Postman
- Esquemas que otros desarrolladores pueden entender fácilmente
- Validación visual de formatos de datos
- Exportación en JSON/YAML para herramientas externas

---

## 6) Alineación con criterios de evaluación

- **1. Implementación funcional básica**: Aplicación fullstack completa con todas las funcionalidades requeridas.
- **2. Documentación del pipeline IA**: Pipeline detallado por fases con herramientas específicas y resultados.
- **3. Integración efectiva de herramientas IA**: Uso estratégico de GPT‑5, Claude-4-Sonnet y Cursor Pro con roles especializados.
- **4. Organización y autonomía**: Estructura modular, decisiones técnicas justificadas y desarrollo autónomo.
- **5. Calidad del código**: Separación frontend/backend, componentes reutilizables, validaciones robustas y documentación clara.
