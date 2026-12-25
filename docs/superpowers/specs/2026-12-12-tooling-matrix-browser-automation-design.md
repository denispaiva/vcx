# Automatización del navegador para la matriz de tooling

Fecha: 2026-12-12. Estado: **aprobado para implementar**. Extiende la vista de decisiones sin cambiar su contrato de datos ni agregar dependencias al producto.

## Objetivo

Reemplazar la parte repetible de la verificación visual manual por una prueba que abra `docs/exports/tooling-matrix.html` en un navegador Chromium real y compruebe las interacciones críticas. La inspección estética sigue siendo humana; el comportamiento deja de depender de ella.

## Alternativas

| Opción | Costo y cobertura | Decisión |
|---|---|---|
| Playwright | API madura, pero agrega paquetes, lockfile y potencialmente otra descarga de navegador | Descartada |
| Pruebas sin DOM | Sin dependencias, pero no prueba clics, diálogo ni integración con el navegador | Descartada |
| **Node + CDP + Chromium instalado** | Prueba el DOM real usando `WebSocket`, `fetch` y `node:test` nativos | **Elegida** |

## Arquitectura

`browser_session.mjs` es una utilidad de prueba, no código del HTML. Recibe una ruta de navegador explícita o usa una lista corta y declarada de instalaciones conocidas. Inicia un proceso aislado con perfil y puerto temporales, obtiene el endpoint de Chrome DevTools Protocol y expone operaciones mínimas para evaluar JavaScript y enviar teclas. Siempre detiene el proceso y elimina el perfil que creó.

`tooling_matrix_browser_test.mjs` abre el archivo generado y usa selectores de la interfaz existente. No llama directamente a `open()`, `render()` ni otras funciones internas: pulsa controles y observa resultados accesibles en el DOM. El test no consulta red ni modifica las fuentes.

## Contrato de entorno

- Node.js 22 o posterior, por `WebSocket` y `fetch` nativos. El entorno comprobado usa Node 26.
- Navegador por `TOOLING_MATRIX_BROWSER`, o una ruta incluida literalmente en la lista de candidatos de la utilidad.
- Brave y Chrome son compatibles por compartir CDP. No se descarga ningún navegador.
- La ausencia del navegador produce un diagnóstico accionable y código de salida distinto de cero; no se interpreta como éxito.

## Recorridos automatizados

1. La vista inicial es `Decisiones`; se puede cambiar a `Catálogo` y volver.
2. El filtro de admisión `Rechazada` deja diez elementos y no activa un filtro de vigencia.
3. El indicador `Sin evaluación` informa 31 elementos y, al pulsarlo, aísla 31 tarjetas únicas.
4. Una herramienta rechazada abre un diálogo con decisión, fecha, puntaje, riesgo, confianza y fuente, sin inventar vigencia.
5. Una herramienta con `eval === null` muestra `Sin evaluación registrada`.
6. Una capacidad sin clave `eval` no muestra bloque de evaluación.
7. La tecla `/` enfoca la búsqueda y `Escape` la limpia.
8. Los enlaces de evidencia navegables usan `https:` o una ruta `file:` contenida en el repositorio; los externos incluyen `noopener noreferrer`.

Los elementos concretos se eligen desde el contrato generado según sus propiedades, no por nombres fijados en el test, salvo los controles que forman parte de la interfaz en castellano.

## Límites

- No reemplaza la inspección de composición visual, contraste o desbordamiento a 320 px.
- No instala navegadores ni hace portable el repositorio a un motor que no implemente CDP.
- No agrega un servidor local: el navegador abre el `file:` generado.
- No convierte la raíz documental de VCX en una aplicación ni introduce una dependencia de ejecución para sus productos.

## Recuperación

La automatización vive íntegramente bajo `docs/exports/tests/` y en la documentación de ejecución. Puede retirarse sin cambiar el generador, la plantilla ni el HTML. El proceso de navegador se identifica por el objeto devuelto por `spawn`; el test no busca ni detiene procesos ajenos.
