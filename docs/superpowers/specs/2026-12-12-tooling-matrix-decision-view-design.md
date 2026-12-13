# Vista de decisiones de la matriz de tooling

Fecha: 2026-12-12. Estado: **diseño aprobado para implementar**. El usuario eligió conservar la vista actual como catálogo, agregar una entrada orientada a decisiones, separar las dimensiones que hoy se leen como un único estado y comenzar la ejecución. No cambia admisiones, responsables ni permisos; solo mejora una vista derivada y actualiza hechos ya adoptados en sus fuentes.

Etiquetas: [H] hecho comprobado; [I] interpretación; [P] propuesta aprobada.

## Problema

- [H] `docs/architecture/tooling-matrix.md` es la fuente editable y `docs/exports/tooling-matrix.html` es una vista generada sin dependencias externas.
- [H] La vista agrupa 62 elementos por ubicación, permite buscar y filtrar, y expone consumidores, evaluaciones y reemplazos.
- [H] El filtro «Estado» corresponde al estado de la asignación producto · fase → herramienta. En la misma pantalla aparecen decisión de admisión, vencimiento, cobertura, procedencia y ubicación. Son dimensiones distintas aunque visualmente compitan al mismo nivel.
- [H] Los enlaces Markdown se convierten en texto plano, por lo que la evidencia no se puede abrir desde el detalle.
- [H] La instantánea declara la revisión de la fuente, pero no informa si esa revisión sigue siendo la última disponible al abrir un checkout actualizado.
- [I] La pantalla responde bien «¿dónde vive y quién consume esto?», pero obliga a recorrer el catálogo para responder «¿qué requiere una decisión o revisión ahora?».

## Objetivo

La primera pantalla debe permitir localizar en no más de dos interacciones:

1. asignaciones que necesitan una decisión;
2. brechas de cobertura;
3. evaluaciones vencidas o próximas a vencer;
4. herramientas sin evaluación registrada.

El catálogo actual permanece disponible para explorar ubicación, consumidores, reemplazos y detalle. La vista sigue siendo informativa: no admite, rechaza, instala ni autoriza nada.

## Alternativas

| Opción | Resultado | Decisión |
|---|---|---|
| Solo retocar colores y tarjetas | Mejora lectura, no reduce el recorrido para decidir | Descartada |
| Reemplazar todo por una grilla producto × fase | Hace literal el nombre «matriz», pero densifica 62 elementos y oculta evidencia y vencimientos | Diferida hasta demostrar la necesidad |
| **Entrada «Decisiones» + catálogo existente** | Reusa el modelo actual, separa dimensiones y mantiene el detalle | **Elegida** |

## Modelo de información

No se agrega otro estado canónico. La vista presenta por separado:

| Dimensión | Fuente | Valores relevantes |
|---|---|---|
| Asignación | Columna `Estado` de la matriz | Observado, Asignado, Candidato, Brecha, Sin herramienta, Rechazado |
| Admisión | Evaluación de tooling | Aprobada, aprobada con excepción, pendiente, diferida, rechazada, sin evaluación |
| Vigencia | Fechas de evaluación, calculadas al abrir | Vencida, vence en 30 días, vigente, sin fecha |
| Cobertura | Asignación | Cubierta, brecha, sin herramienta por diseño |
| Procedencia | Tabla «Dónde vive» | VCX, terceros o precursor |
| Ubicación | Tabla «Dónde vive» | Brix, Blends, Cellar u otra ubicación declarada |

`attention` es una clasificación derivada para ordenar la interfaz, no una decisión nueva:

- `decision`: candidato o evaluación con decisión pendiente/diferida;
- `coverage`: estado Brecha;
- `expired`: admisión o revisión vencida;
- `due`: revisión dentro de 30 días;
- `unevaluated`: herramienta sin evaluación;
- `none`: no requiere atención según esos datos.

Una herramienta puede tener más de un motivo. La vista muestra todos y no suma el mismo elemento dos veces en el total «requiere atención».

## Interfaz

### Navegación

Dos controles nativos al comienzo:

- **Decisiones**, selección inicial;
- **Catálogo**, la vista actual por ubicación.

La búsqueda se conserva en ambas. Los filtros se agrupan y rotulan por dimensión: consumidor, asignación, vigencia y procedencia. Cambiar de vista no borra la búsqueda.

### Vista Decisiones

Un resumen superior muestra cantidades de elementos únicos:

- requiere decisión;
- brechas;
- vencidas;
- por vencer;
- sin evaluación.

Debajo, cada grupo lista tarjetas compactas con motivo, elemento, ubicación y consumidor afectado. La tarjeta abre el mismo detalle del catálogo. Los grupos vacíos no ocupan espacio; si todos están vacíos se explicita que no hay atención derivada, sin afirmar que el sistema está completo o correcto.

Los rechazos ya resueltos y sus reemplazos permanecen en Catálogo. Solo aparecen en Decisiones si el reemplazo tiene además un motivo de atención.

### Detalle y evidencia

El diálogo conserva su contenido, pero separa visualmente:

1. identidad y ubicación;
2. evaluación y vigencia;
3. usos por producto;
4. evidencia y notas.

Los enlaces Markdown se renderizan como anclas. Solo se admiten rutas relativas del repositorio y URLs `https:`; cualquier otro esquema se muestra como texto. Los enlaces externos llevan `rel="noopener noreferrer"`.

### Frescura

La vista generada conserva el SHA y la fecha de la fuente y de las evaluaciones. El generador agrega también la revisión de generación. En un archivo estático no se puede saber si el remoto avanzó; por eso la interfaz distingue:

- **instantánea identificada**: siempre, si la generación cumplió los controles actuales;
- **checkout modificado**: el generador se niega a producir una vista con la matriz o las evaluaciones sin commit;
- **remoto más nuevo**: fuera de alcance sin red. No se presenta la instantánea como «actualizada».

## Fuente canónica y actualización de Brix

La fila de `brix-image-intake` se incorpora en `docs/architecture/tooling-matrix.md` con procedencia y uso explícitos, porque ya existe en Brix. El HTML se regenera; no se edita a mano. Esta incorporación no demuestra admisión ni uso medido: debe conservar el estado que respalde la evidencia disponible.

## Pruebas y verificación

- Pruebas unitarias con biblioteca estándar para el contrato derivado: motivos de atención, deduplicación y enlaces permitidos/rechazados.
- Prueba de integración del generador sobre la fuente real: genera el HTML, incluye ambas vistas y no deja diferencias al repetirlo.
- Verificación visual en tema claro y oscuro, ancho de escritorio y móvil, navegación por teclado, apertura/cierre del diálogo y enlaces.
- Comprobación documental de enlaces relativos y de que la fuente y el HTML generado quedan coherentes.

## Criterios de aceptación

1. La vista inicial es «Decisiones» y permite abrir cualquier elemento señalado con un máximo de dos interacciones.
2. Asignación, vigencia, admisión y cobertura no se presentan bajo un único rótulo de estado.
3. Los totales de atención deduplican elementos y cada tarjeta explica el motivo.
4. «Catálogo» conserva búsqueda, filtros, agrupación por ubicación, reemplazos y detalle.
5. Los enlaces de evidencia válidos son navegables; `javascript:`, `data:` y otros esquemas no se convierten en enlaces.
6. El generador sigue usando solo Python estándar y `git`, y produce una salida determinista desde una fuente commiteada.
7. `brix-image-intake` figura sin atribuirle admisión o uso que no estén demostrados.
8. La vista funciona con teclado y a 320 px sin desplazamiento horizontal de la página.

## Fuera de alcance

- Cambiar decisiones de admisión o responsables.
- Instalar herramientas o agregar dependencias frontend.
- Consultar GitHub al abrir el HTML.
- Crear una aplicación o servicio en la raíz de VCX.
- Construir la grilla completa producto × fase antes de medir que la vista elegida no alcanza.

## Riesgos y recuperación

- **Clasificación engañosa:** `attention` podría leerse como política. Se rotula «atención derivada» y cada motivo enlaza a sus datos originales.
- **Totales inflados:** una herramienta puede cumplir varios motivos. Cada grupo la cuenta una vez y el total general usa IDs únicos.
- **Enlaces inseguros:** lista permitida cerrada; lo no permitido queda como texto.
- **Regresión del catálogo:** la vista actual se conserva como modo separado y se cubre con una prueba de integración más verificación visual.

La recuperación consiste en revertir el generador, la plantilla y el HTML generado en el mismo commit; la fuente Markdown sigue siendo legible por sí sola.
