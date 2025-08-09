# Prueba 1 - Python: Recolección y tratamiento de datos desde una API

## Mi Objetivo
He implementado `get_api_data(url: str) -> List[Tuple[key, value]]` que consume un JSON desde una URL y lo devuelve como lista de tuplas `(clave, valor)`.

## Requisitos
- Python 3

## Por qué decidí usar entornos virtuales
- Quería aislar las dependencias por proyecto para evitar conflictos.
- Me facilitaba la reproducibilidad con `requirements.txt` para el evaluador.
- Es una práctica estándar que uso en la industria y base para CI/CD.
- Demuestra profesionalismo en la gestión de dependencias.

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


3) Instalar dependencias
```bash
pip install -r requirements.txt
```

## Ejecución
```bash
python prueba1.py
```

## Mis Tests (pytest)
Decidí crear tests simples sin mocks (hardcodeados) que llaman a las URLs reales de prueba y validan la estructura de salida.

- Ejecutar tests:
```bash
pytest -q
```

- Mis decisiones sobre los tests:
  - Prefiero tests que requieren internet y validan contra el servicio real para mayor confianza.
  - Incluí un caso de URL inválida que debe devolver `[]` para cubrir el manejo de errores.
  - Ajusté `sys.path` en `tests/test_prueba1.py` para garantizar la importación de `prueba1.py` al ejecutar `pytest` desde esta carpeta.

## Estructura
```
Prueba1_API_Recoleccion/
├── prueba1.py
├── requirements.txt
├── README.md
├── DOCUMENTO_TECNICO_PRUEBA1.md
├── respuesta_api1.json
├── respuesta_api2.json
└── tests/
    └── test_prueba1.py
```

## Mi Documentación técnica
Consulta `DOCUMENTO_TECNICO_PRUEBA1.md` donde explico:
- Mi estrategia de desarrollo y decisiones de arquitectura.
- Cómo utilicé herramientas de IA (GPT‑5 y Cursor Pro) como asistente.
- Mi pipeline de trabajo con IA y las directrices que les di.
- Mi autoevaluación del proceso.

## Herramientas de validación y diagrama
- Postman: probé las URLs reales de ejemplo para verificar tiempos de respuesta y estructura de JSON.
- Diagrama: elaboré el flujo en www.mermaidchart.com (referencia incluida en el documento técnico).

## Consejos útiles
- Salir del entorno virtual:
```bash
deactivate
```
- (Opcional) Medir cobertura si instalas `coverage`:
```bash
coverage run -m pytest && coverage report -m
```
