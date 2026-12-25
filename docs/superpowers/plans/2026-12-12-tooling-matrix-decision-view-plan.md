# Plan de implementación de la vista de decisiones de tooling

> **Para el agente:** ejecutar este plan con `superpowers:executing-plans`, aplicando TDD a cada cambio de comportamiento.

**Objetivo:** convertir la exportación estática de tooling en una vista orientada a decisiones, sin perder el catálogo ni crear una nueva fuente editable.

**Arquitectura:** `docs/architecture/tooling-matrix.md` continúa como fuente. El generador Python parsea y deriva un contrato JSON explícito, incluida la atención. La plantilla presenta dos modos sobre el mismo contrato. El HTML se regenera y nunca se modifica manualmente.

**Tecnología:** Python 3 estándar, `unittest`, HTML/CSS/JavaScript sin dependencias y `git` de solo lectura.

---

## Tarea 1: Hacer comprobable el contrato del generador

**Archivos:**

- Crear: `docs/exports/tests/test_tooling_matrix_view.py`
- Modificar: `docs/exports/build_tooling_matrix_view.py`

1. Escribir una prueba que importe el generador sin producir archivos y clasifique literalmente una herramienta con candidato + decisión pendiente como `decision`, una brecha como `coverage` y una evaluación vencida como `expired`.
2. Ejecutar `python3 -m unittest docs.exports.tests.test_tooling_matrix_view` y comprobar el fallo por API inexistente.
3. Extraer funciones puras para parsear la fuente y derivar `attention`; dejar escritura, `git` y mensajes bajo `main()`.
4. Repetir la prueba hasta verde y ejecutar `python3 -m unittest discover -s docs/exports/tests -p 'test_*.py'`.
5. Confirmar que `python3 -I docs/exports/build_tooling_matrix_view.py` todavía produce 62 elementos y una segunda ejecución no cambia el HTML.

## Tarea 2: Separar Decisiones de Catálogo

**Archivos:**

- Modificar: `docs/exports/tests/test_tooling_matrix_view.py`
- Modificar: `docs/exports/build_tooling_matrix_view.py`
- Modificar: `docs/exports/tooling-matrix.template.html`
- Generar: `docs/exports/tooling-matrix.html`

1. Agregar pruebas del contrato que verifiquen deduplicación por elemento y múltiples motivos conservados.
2. Ejecutarlas y observar el fallo esperado.
3. Implementar la derivación mínima y pasar el contrato a `DATA`.
4. Agregar navegación nativa «Decisiones / Catálogo», resumen de atención y grupos accionables; reutilizar las tarjetas y el diálogo existentes.
5. Reagrupar filtros bajo rótulos de dimensión sin cambiar sus valores canónicos.
6. Regenerar y comprobar con la prueba de integración que ambos modos existen y la salida es repetible.

## Tarea 3: Hacer navegable la evidencia con lista permitida

**Archivos:**

- Modificar: `docs/exports/tests/test_tooling_matrix_view.py`
- Modificar: `docs/exports/build_tooling_matrix_view.py`
- Modificar: `docs/exports/tooling-matrix.template.html`
- Generar: `docs/exports/tooling-matrix.html`

1. Escribir casos con enlace relativo, `https:`, `javascript:` y `data:`; los dos primeros deben producir destinos permitidos y los otros quedar sin destino navegable.
2. Ejecutar la prueba y observar el fallo por función ausente.
3. Extraer los enlaces en el contrato con una función Python de lista permitida y renderizarlos desde la plantilla escapando texto y destino.
4. Ejecutar toda la suite y regenerar dos veces para confirmar determinismo.

## Tarea 4: Registrar `brix-image-intake` sin sobreafirmar

**Archivos:**

- Modificar: `docs/architecture/tooling-matrix.md`
- Modificar: `docs/exports/tests/test_tooling_matrix_view.py`
- Generar: `docs/exports/tooling-matrix.html`

1. Agregar una prueba de fixture que exija ubicación y uso explícitos para `brix-image-intake` y que no permita derivar «Observado» ni admisión sin evidencia.
2. Incorporar la herramienta en «Dónde vive» y su asignación pertinente para imágenes compartidas en sesiones de trabajo, excluyendo explícitamente Salmanazar y Teyst.
3. Commit de la fuente para que el generador pueda citar una revisión identificable.
4. Regenerar el HTML y comprobar que la herramienta aparece como propia de Brix con el estado respaldado.

## Tarea 5: Frescura, accesibilidad y regresión visual

**Archivos:**

- Modificar: `docs/exports/tests/test_tooling_matrix_view.py`
- Modificar: `docs/exports/tooling-matrix.template.html`
- Generar: `docs/exports/tooling-matrix.html`

1. Agregar una prueba de integración para metadatos de revisión identificables y rechazo de fuente sucia.
2. Ajustar el texto de frescura para no prometer sincronización remota y exponer la revisión de generación.
3. Verificar en navegador: claro/oscuro, escritorio/320 px, teclado, cambio de vista, búsqueda, filtros, diálogo y enlaces.
4. Guardar capturas de comprobación en `.context/tmp/` y registrar los defectos encontrados; corregirlos con un test cuando sean de comportamiento.

## Tarea 6: Verificación final y entrega

1. Ejecutar `python3 -m unittest discover -s docs/exports/tests -p 'test_*.py'`.
2. Ejecutar `python3 -I docs/exports/build_tooling_matrix_view.py` dos veces y verificar `git diff --exit-code` después de la segunda.
3. Revisar enlaces Markdown modificados y `git diff --check`.
4. Contrastar uno por uno los ocho criterios del diseño.
5. Revisar el diff contra `origin/main`, commitear en unidades coherentes y solicitar revisión independiente antes de abrir el PR.
