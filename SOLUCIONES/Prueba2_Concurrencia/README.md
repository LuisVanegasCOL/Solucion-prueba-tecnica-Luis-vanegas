# Prueba 2 - Python: Concurrencia con Threads

## Mi Objetivo
He implementado `concurrency_with_coffee()` que imprime el mensaje final en el orden exacto especificado usando 5 threads.

Salida requerida (exacta):
```
- I'm tired, Bob! Do you know  that our bodies are made of coffee?  -Try drinking it! - You're right!
```

Mis decisiones de implementación:
- Los threads se inicializan e inician en orden (1, 2, 3, 4, 5) como requiere el enunciado.
- La impresión del cuerpo del mensaje respeta el orden: 2 → 4 → 1 → 5 → 3.
- Optimicé sin usar `sleep`, implementé eventos para sincronizar de manera determinista.

## Configuración del entorno virtual

1) Crear entorno virtual
```bash
python -m venv venv
```

2) Activar entorno virtual
- Windows
```bash
venv\Scripts\activate
```
- macOS/Linux
```bash
source venv/bin/activate
```

3) Instalar dependencias (solo para tests)
```bash
pip install -r requirements.txt
```

## Ejecución
```bash
python prueba2.py
```

## Tests (pytest)
```bash
pytest -q
```

## Mi Documentación técnica
Consulta `DOCUMENTO_TECNICO_PRUEBA2.md` donde explico:
- Mi estrategia de desarrollo y decisiones de sincronización.
- Cómo utilicé herramientas de IA (GPT‑5 y Cursor Pro) como asistentes.
- Mi diagrama de sincronización (que dibujaré a mano para el informe).
- Mi pipeline de trabajo con IA y las directrices que les di.

## Estructura
```
Prueba2_Concurrencia/
├── prueba2.py
├── requirements.txt
├── README.md
├── DOCUMENTO_TECNICO_PRUEBA2.md
└── tests/
    └── test_prueba2.py
```

## Herramientas de validación y diagrama
- Postman: no aplica directamente para esta prueba (no hay HTTP), pero lo utilicé en el resto del proyecto para validar endpoints.
- Diagrama: diagramé la secuencia en www.mermaidchart.com (versión a mano descrita en el documento técnico).
