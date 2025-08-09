# SOLUCIONES – Mis Pruebas de Selección Full Stack

Escribo este README en primera persona porque yo dirigí el trabajo con IA (GPT‑5, Claude‑4‑Sonnet Max y Cursor Pro), tomando decisiones por prueba y error. Aquí dejo mi estructura, mi pipeline real de uso de IA, los retos que resolví y cómo mis entregables cumplen los criterios de evaluación.

## Estructura
```
SOLUCIONES/
├── Prueba1_API_Recoleccion/
├── Prueba2_Concurrencia/
├── Prueba3.1_Panel_Usuarios/   # Django + React (usuarios)
├── Prueba3.2_Fullstack_IA/     # Cine (asientos, compra, ticket TPV)
└── README.md                    # Este archivo
```

## Cómo trabajé (pipeline de IA que yo definí)
- Ideación: Pedí a **GPT‑5** propuestas de arquitectura y a **Claude** validación de bordes.
- Diseño UI: Usé **Lovable** como guía para frontend (no copié, me sirvió de referencia) y preparé prompts claros.
- Generación de API/Backend: Con **GPT‑5** y **Cursor Pro** construí modelos/serializers/views y documenté Swagger.
- Codificación/Refactor: Apliqué ajustes finos con **Cursor Pro** (búsqueda/edición rápida) y mis decisiones.
- Testing y verificación: Probé manualmente flujos + pytest donde correspondía; validé con Swagger.
- Documentación: Redacté en primera persona mis decisiones, errores y aprendizajes.

Herramientas que consideré/nombré para productividad:
- IA: GPT‑5, Claude‑4‑Sonnet Max, Cursor Pro (mi tridente principal)
- Generadores/automatización: Lovable (guía UI), Swagger (API), scaffolding DRF
- Opcionales en mi radar: Manus.ai, Figma/Make/Google Stitch (para automatizar flujos y UI)

## Retos reales que resolví (y por qué decidí hacerlo así)
- Entornos y módulos (Prueba 1/2): Ajusté `sys.path` y venv para importar y testear sin fricción.
- CORS/puertos (Prueba 3.1/3.2): Abrí orígenes correctos (5173, 8080) para React/Vite.
- Dependencias de BD: En 3.1 usé **SQLite** para avanzar cuando `psycopg2-binary` falló; prioricé funcionalidad.
- Admin y routing (3.1): Reescribí `admin.py` y ordené URLs tras feedback/errores.
- Formatos JSON (3.1): El frontend esperaba array y yo enviaba `{users: []}`; adapté parsing y validaciones.
- Serializers planos (3.2): Evité objetos anidados que rompían React (error “Objects are not valid as a React child”).
- Unicidad de sesiones (3.2): Generé funciones por sala/fecha/hora para respetar `unique_together`.
- Pósters inválidos (3.2): Cambié a imágenes **TMDB** y preparé placeholder.
- Ticket (3.2): Rediseñé a recibo **TPV** (monoespaciado, líneas punteadas, totales, imprimir) para mejor UX.

## Entregables por prueba (resumen)
- Prueba 1 (API): función `get_api_data`, tests sencillos sin mocks, venv y documentación.
- Prueba 2 (Concurrencia): 5 hilos sincronizados con `Event` (sin `sleep`), salida exacta, tests.
- Prueba 3.1 (Usuarios): Django + React; validaciones, admin, CORS, documentación real de mis errores.
- Prueba 3.2 (Cine): Django + React; sesiones, asientos, compra, ticket TPV; CORS 8080, `.env`, serializers planos, TMDB.

## Mi estrategia (1–2 páginas por prueba)
En cada carpeta dejé `README.md` y `DOCUMENTO_TECNICO_*.md` en primera persona con:
- Estrategia de desarrollo (arquitectura, decisiones, stack)
- Estrategia de uso de IA (herramientas por fase y justificación)
- Pipeline de IA (ideación → diseño UI → API → código → testing → documentación)
- Autoevaluación (impacto en eficiencia y mejoras futuras)

## Criterios de evaluación (cómo los cumplo)
1. Implementación funcional básica: cada prueba corre y cubre entidades/flujos mínimos.
2. Documentación del pipeline IA: describo claramente mi uso de IA por fases.
3. Integración efectiva de IA: usé GPT‑5/Claude/Cursor Pro con estrategia; Swagger/Lovable como apoyo.
4. Organización y autonomía: estructura reproducible, decisiones justificadas, avance sin supervisión.
5. Calidad del código: separación front/back, legibilidad, validaciones y documentación clara.

---
Si el evaluador necesita más detalle, mis documentos técnicos cuentan el “por qué” y el “cómo” de cada decisión y los errores que superé durante el proceso.
