# Documento Técnico – Prueba 2 (Python): Concurrencia con Threads

## 1) Mi Implementación funcional básica
- **Mi objetivo**: Implementé `concurrency_with_coffee() -> None` que imprime, usando 5 threads, el mensaje final exactamente como se pide.
- **Tecnologías que elegí**: Python 3 (biblioteca estándar: `threading`).
- **Mis claves de diseño**:
  - Los threads se inicializan e inician en orden 1..5 según el enunciado.
  - El orden de impresión que implementé es 2 → 4 → 1 → 5 → 3.
  - Decidí usar `threading.Event` para sincronización fina sin `sleep`.
  - Configuré impresión en una sola línea con `print(..., end="")` para los fragmentos.

Comandos de uso (dentro de la carpeta de la prueba):
- Crear/activar venv: `python -m venv venv` y `venv\Scripts\activate` (Windows) o `source venv/bin/activate` (macOS/Linux)
- Instalar dependencias de test: `pip install -r requirements.txt`
- Ejecutar: `python prueba2.py`
- Tests: `pytest -q`

---

## 2) Cómo utilicé herramientas de Inteligencia Artificial
- **Herramientas que dirigí**:
  - GPT‑5: Le pedí validación de enfoque de sincronización, eliminación de esperas activas y simplificación del flujo de impresión.
  - Cursor Pro: Le solicité soporte en edición estructurada, verificación del orden y preparación de tests.
- **Directrices que les di**:
  - Les solicité propuesta de usar `Event` para controlar turnos de impresión sin `sleep`.
  - Les pedí afinado del formato exacto de la salida y pruebas automatizadas.
  - Les encargué redacción y organización del README/documentación según mis especificaciones.
- **Otras herramientas de productividad que considero**:
  - QA: `pytest` para tests; `coverage` para cobertura.
  - Calidad: `ruff`/`flake8` y `black` con `pre-commit`.
  - Automatización: scripts `make`/`.bat`.
  - Control de versiones: `git` + PRs.

---

## 3) Mi estrategia de desarrollo
- **Estructura que diseñé**:
  - `prueba2.py`: mi implementación de `concurrency_with_coffee`.
  - `tests/test_prueba2.py`: verificación de salida exacta y de formato básico.
  - `requirements.txt`: `pytest` (solo para test).
  - `README.md`: guía de venv, ejecución y pruebas.
- **Mis decisiones clave**:
  - Evité `sleep` y usé `Event` para rendimiento y determinismo.
  - Separé "orden de inicio" (1..5) del "orden de impresión" (2,4,1,5,3) mediante una cadena de eventos.
  - Configuré impresión en una única línea, respetando espacios y signos exactos.

### Mi diagrama de sincronización (que dibujaré a mano para el informe)
Voy a dibujar a lápiz el siguiente esquema:
1. Dibujaré 5 líneas horizontales etiquetadas T1..T5 (threads).
2. Un evento inicial que activa T2.
3. Flechas encadenadas: T2 libera a T4 → T4 libera a T1 → T1 libera a T5 → T5 libera a T3.
4. Cada thread imprime su fragmento y señaliza al siguiente.
5. Al final, el hilo principal imprime "- You're right!".

Referencia (opcional) en Mermaid:
```mermaid
sequenceDiagram
    participant Main
    participant T1
    participant T2
    participant T3
    participant T4
    participant T5

    Main->>Main: print("- I'm tired, Bob! ")
    Main->>T2: set(event_2)
    T2->>T2: print("Do you know ")
    T2->>T4: set(event_4)
    T4->>T4: print(" that our bodies ")
    T4->>T1: set(event_1)
    T1->>T1: print("are made of coffee? ")
    T1->>T5: set(event_5)
    T5->>T5: print(" -Try drinking ")
    T5->>T3: set(event_3)
    T3->>T3: print("it! ")
    Main->>Main: print("- You're right!")
```

---

## 4) Mi estrategia de uso de IA
- **Herramientas que dirigí**: GPT‑5 y Cursor Pro actuando como mis asistentes.
- **Fases donde las utilicé y mi justificación**:
  1) Ideación: Les pedí confirmar requisitos (orden de inicio vs. impresión) y diseño sin `sleep`.
  2) Codificación: Les solicité esqueleto con `Event` y cadena de liberaciones.
  3) Revisión: Les ordené ajuste fino de espacios y formato exacto de salida.
  4) Testing/QA: Les encargué definición de pruebas exactas con `capsys` y validaciones de fragmentos.
  5) Documentación: Les pedí README y este documento según mis directrices.
- **Mi pipeline de trabajo con IA**:
  - Ideación → Yo doy: enunciado; IA me entrega: requisitos y orden de impresión.
  - Diseño → Yo doy: requisitos; IA me propone: modelo de eventos y cadena de turnos.
  - Codificación → Yo doy: diseño; IA me genera: función y logging mínimo.
  - Testing/QA → Yo doy: código; IA me entrega: tests exactos y básicos.
  - Documentación → Yo doy: solución validada; IA me produce: README y documento técnico.

---

## 5) Mi autoevaluación
- **Impacto en mi eficiencia**:
  - Logré ahorrar tiempo en pruebas y validación del formato exacto.
  - Obtuve una solución determinista sin esperas activas.
  - Mantuve el control del diseño mientras delegaba implementación de detalles.
- **Mejoras que implementaré en futuras iteraciones**:
  - Exploraré `Barrier`/`Condition` como alternativas didácticas con asistencia de IA.
  - Añadiré mediciones de tiempo y stress tests dirigiendo a las herramientas de IA.

---

## 6) Alineación con criterios de evaluación
- 1. Implementación funcional básica: orden de inicio e impresión cumplidos, performance sin `sleep`.
- 2. Documentación del pipeline IA: fases y herramientas descritas.
- 3. Integración efectiva de herramientas IA: uso de GPT‑5/Cursor Pro para diseño y verificación.
- 4. Organización y autonomía: estructura clara con tests y guía de ejecución.
- 5. Calidad del código: legible, modular y con pruebas automatizadas.
