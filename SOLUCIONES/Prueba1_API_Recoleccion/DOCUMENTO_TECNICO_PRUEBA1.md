# Documento Técnico – Prueba 1 (Python): Recolección y tratamiento de datos desde una API

## 1) Mi Implementación funcional básica
- **Mi objetivo**: Implementé `get_api_data(url: str) -> List[Tuple[key, value]]` que obtiene un JSON y lo devuelve como lista de tuplas.
- **Tecnologías que elegí**: Python 3, `requests`.
- **Mi flujo diseñado**: petición HTTP → validación de estado → parseo JSON → conversión a `list(datos.items())` → retorno.
- **Errores que decidí manejar**: fallos de red/HTTP (`RequestException`) y parseo JSON (`ValueError`).

Comandos de uso (dentro de la carpeta de la prueba):
- Crear y activar venv: `python -m venv venv` y luego `venv\Scripts\activate` (Windows) o `source venv/bin/activate` (macOS/Linux)
- Instalar dependencias: `pip install -r requirements.txt`
- Ejecutar: `python prueba1.py`

---

## 1.1) ¿Por qué decidí trabajar con entornos virtuales?
- **Aislamiento de dependencias**: Quise evitar conflictos con paquetes globales u otros proyectos. Cada prueba tiene su propio set de librerías.
- **Reproducibilidad**: Con `requirements.txt` aseguro que el evaluador instale exactamente las mismas versiones que yo usé.
- **Portabilidad**: Configuré el entorno para que funcione igual en cualquier equipo/OS; facilita la evaluación.
- **Mantenibilidad**: Me permite actualizar/limpiar dependencias por proyecto sin afectar mi sistema.
- **Compatibilidad de versiones**: Puedo probar distintas combinaciones de Python/paquetes sin interferencias.
- **Buenas prácticas**: Es el estándar que uso en la industria y base para CI/CD y despliegues confiables.

Planteé esta prueba "con entornos directamente" para garantizar que el evaluador pueda replicar mi entorno de manera controlada, rápida y sin impactos en su sistema operativo.

---

## 1.2) Mis decisiones de testing
- **Tipo de pruebas que elegí**: Opté por tests simples sin mocking, que consumen las URLs reales de prueba para validar estructura de la salida (lista de tuplas) y un caso de URL inválida que debe retornar `[]`.
- **Ventajas que busqué**: Mayor realismo y mínima configuración; validan la integración contra el servicio de pruebas real.
- **Limitaciones que acepto**: Requieren internet y dependen de la disponibilidad del servicio externo; para CI/CD recomendaría alternar con pruebas mockeadas.
- **Ajuste de importación que implementé**: Añadí un snippet en `tests/test_prueba1.py` para incluir el directorio raíz de la prueba en `sys.path` y permitir `from prueba1 import get_api_data` al ejecutar `pytest` desde la carpeta del ejercicio.

---

## 2) Cómo utilicé herramientas de Inteligencia Artificial
- **Herramientas que empleé**: 
  - GPT‑5: Le solicité apoyo en ideación inicial, verificación de casos borde (errores/red/JSON), redacción de documentación y ejemplos.
  - Cursor Pro (IDE con IA): Le pedí asistencia en edición guiada, estructura de archivos, y verificación rápida de coherencia del código.
- **Directrices que les di**:
  - Les solicité sugerencias de manejo de excepciones y validaciones mínimas.
  - Les pedí generar y pulir documentación técnica y README según mis especificaciones.
  - Les solicité propuestas de pruebas y organización del proyecto que yo evaluaré.
- **Otras herramientas de productividad que considero**:
  - QA: `pytest` para tests unitarios; `coverage` para medir cobertura.
  - Calidad: `flake8`/`ruff` (linter) y `black` (formato) con `pre-commit`.
  - Utilidades: `httpie`/`curl` para probar endpoints rápidamente; `make`/scripts para automatizar comandos.
  - Gestión: `git` + GitHub/GitLab para control de versiones y PRs.

---

## 3) Documento técnico

### a) Mi estrategia de desarrollo
- **Estructura funcional que diseñé**:
  - Archivo principal: `prueba1.py` con `get_api_data` y ejemplo de uso.
  - Dependencias acotadas en `requirements.txt` (solo `requests`).
  - Documentación en `README.md` y este documento técnico.
  - Archivos de ejemplo de respuesta (`respuesta_api1.json`, `respuesta_api2.json`) para referencia rápida.
- **Mi estrategia técnica**:
  - Busqué simplicidad y claridad: función pura, con dependencias mínimas y tipado explícito.
  - Prioricé robustez: `raise_for_status()` para fallos HTTP y captura de excepciones relevantes.
  - Garanticé portabilidad: venv estándar y comandos multiplataforma.
- **Mis decisiones clave**:
  - Elegí `requests` por su madurez y API clara.
  - Decidí devolver `list(datos.items())` para cumplir exactamente la especificación de salida.
  - Mantuve el ejemplo de ejecución en `__main__` para validaciones locales y demo.

#### Mi diagrama de flujo (que dibujaré a mano para el informe)
Voy a dibujar a lápiz el siguiente flujo (formas y flechas):
1. Caja "Inicio" → Flecha hacia "Entrada: URL".
2. Caja "requests.get(URL)" → Flecha hacia "respuesta.raise_for_status()".
3. De ahí a "respuesta.json() → dict".
4. Siguiente caja "list(dict.items()) → lista de tuplas".
5. Caja "Salida: List[Tuple[key, value]]".
6. Paralelo: rombo "¿Error?" con dos flechas: Sí → "Log/Imprimir error y devolver []"; No → sigue el flujo normal.

Como referencia (opcional) en notación Mermaid:
```mermaid
flowchart TD
    A[Inicio] --> B[Entrada: URL]
    B --> C[requests.get(URL)]
    C --> D[respuesta.raise_for_status()]
    D --> E[respuesta.json() -> dict]
    E --> F[list(dict.items())]
    F --> G[Salida: List<Tuple<key,value>>]
    C -.->|Error red/HTTP| X[Captura RequestException -> []]
    E -.->|Error JSON| Y[Captura ValueError -> []]
```

### b) Mi estrategia de uso de IA
- **Herramientas que dirigí**: GPT‑5 y Cursor Pro actuando como mis asistentes.
- **Fases donde las utilicé y mi justificación**:
  1) Ideación: Les pedí contrastar requisitos, casos borde y formato de salida exacto.
  2) Codificación: Les solicité esqueleto de función y manejo de errores mínimos.
  3) Revisión: Les ordené simplificación del flujo y comentarios claros.
  4) Documentación: Les encargué generar base del README y de este documento técnico según mis directrices.
  5) Extensión: Les pedí sugerencias de pruebas y linters para calidad que yo evaluaría.
- **Mi pipeline de trabajo con IA**:
  - Ideación → Yo doy: enunciado y criterios; IA me entrega: lista de requisitos y casos borde.
  - Diseño → Yo doy: requisitos; IA me propone: decisiones de librerías y flujo (diagrama).
  - Codificación → Yo doy: diseño; IA me genera: función `get_api_data` y ejemplo en `__main__`.
  - Testing/QA → Yo doy: código; IA me entrega: casos de prueba unitarios y validación manual con URLs.
  - Documentación → Yo doy: código validado; IA me produce: README, documento técnico y guía de ejecución.

### c) Mi autoevaluación
- **Impacto en mi eficiencia**:
  - Logré reducir el tiempo de redacción y pulido de docs (~40–60%).
  - Aceleré la validación de casos borde y simplificación de código.
  - Mantuve el control total del diseño mientras delegaba tareas repetitivas.
- **Mejoras que implementaré en mi proceso de adopción de IA**:
  - Integraré `pytest` y `pre-commit` desde el inicio del repositorio.
  - Desarrollaré prompts más estructurados para generar variantes de tests.
  - Automatizaré checks de estilo y seguridad (CI ligera) con asistencia de IA.

---

## 4) Alineación con criterios de evaluación
- 1. Implementación funcional básica: función exacta, manejo de errores, ejemplo con URLs provistas.
- 2. Documentación del pipeline IA: descrito por fases, con herramientas y aportes.
- 3. Integración efectiva de herramientas IA: uso focalizado de GPT‑5 y Cursor Pro; opciones de QA y calidad sugeridas.
- 4. Organización y autonomía: estructura mínima, clara, reproducible, con decisiones justificadas.
- 5. Calidad del código: simple, legible, tipado en firma, dependencias mínimas y comentarios concisos.

---

## 5) Anexos (opcionales)
- Comandos rápidos:
  - Windows: `venv\Scripts\activate` → `pip install -r requirements.txt` → `python prueba1.py`.
  - macOS/Linux: `source venv/bin/activate` → `pip install -r requirements.txt` → `python prueba1.py`.
- Herramientas opcionales recomendadas:
  - `pytest`, `coverage`, `flake8/ruff`, `black`, `pre-commit`, `httpie`.
