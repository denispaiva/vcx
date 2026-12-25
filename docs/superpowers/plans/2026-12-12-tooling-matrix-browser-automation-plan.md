# Plan de implementación de automatización del navegador

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** automatizar en un Chromium real los recorridos críticos de la matriz de tooling sin agregar dependencias ni red.

**Architecture:** una utilidad de prueba inicia y controla un navegador aislado mediante Chrome DevTools Protocol. Un test de integración pulsa la interfaz pública del HTML generado y afirma resultados observables en el DOM.

**Tech Stack:** Node.js 22+, `node:test`, `node:assert`, `WebSocket`, `fetch`, Chromium/Brave instalado y Python `unittest` para la suite existente.

**Spec:** `docs/superpowers/specs/2026-12-12-tooling-matrix-browser-automation-design.md`

## Global Constraints

- No agregar paquetes, lockfiles, servidor local ni descarga automática de navegador.
- No consultar red; abrir `docs/exports/tooling-matrix.html` mediante `file:`.
- Aceptar una ruta explícita en `TOOLING_MATRIX_BROWSER`; limitar la detección a candidatos literales documentados.
- Detener solo el proceso iniciado por el test y eliminar su perfil temporal aun cuando falle una aserción.
- Interactuar mediante controles del DOM; no invocar funciones internas de la matriz.

## Review Focus

- Navegador ausente o ruta inválida: debe fallar rápido con un diagnóstico que indique `TOOLING_MATRIX_BROWSER`.
- Browser que inicia pero no publica `DevToolsActivePort`: debe vencer con tiempo acotado y limpiar el proceso.
- Respuesta CDP fuera de orden o con error: cada solicitud debe resolverse por ID y propagar el error correcto.
- Test que falla después de abrir Chromium: el `finally` debe cerrar WebSocket, proceso y perfil temporal.
- Cambios de orden o nombres de herramientas: los escenarios deben elegir elementos por propiedades del contrato, no por nombres de fixtures.

---

### Task 1: Sesión CDP aislada

**Files:**
- Create: `docs/exports/tests/browser_session.mjs`
- Create: `docs/exports/tests/browser_session_test.mjs`

**Interfaces:**
- Produces: `findBrowser(env): string`, `startBrowserSession({browserPath, url, timeoutMs}): Promise<BrowserSession>`; `BrowserSession` expone `evaluate(expression)`, `press(key)` y `close()`.

- [ ] **Step 1: Write the failing test**

Crear pruebas que importen la API aún inexistente y exijan: ruta explícita válida; diagnóstico ante ruta inválida; apertura de una página `file:`; evaluación de `document.readyState`; y cierre idempotente.

- [ ] **Step 2: Run test to verify it fails**

Run: `node --test docs/exports/tests/browser_session_test.mjs`
Expected: FAIL porque `browser_session.mjs` todavía no existe.

- [ ] **Step 3: Implement the minimal CDP session**

Implementar las firmas indicadas con `spawn`, `mkdtemp`, lectura acotada de `DevToolsActivePort`, `fetch` del target y `WebSocket` nativo. Correlacionar respuestas CDP por ID y limpiar recursos en orden inverso.

- [ ] **Step 4: Run test to verify it passes**

Run: `node --test docs/exports/tests/browser_session_test.mjs`
Expected: PASS y ningún proceso Chromium perteneciente al test activo.

- [ ] **Step 5: Commit**

```bash
git add docs/exports/tests/browser_session.mjs docs/exports/tests/browser_session_test.mjs
git commit -m "test: add isolated browser session"
```

### Task 2: Recorridos de la matriz

**Files:**
- Create: `docs/exports/tests/tooling_matrix_browser_test.mjs`
- Modify: `README.md`

**Interfaces:**
- Consumes: `startBrowserSession()` y las operaciones de `BrowserSession` de Task 1.
- Produces: comando `node --test docs/exports/tests/tooling_matrix_browser_test.mjs` que verifica los ocho recorridos del diseño.

- [ ] **Step 1: Write the browser interaction assertions**

Crear casos separados para navegación; admisión/vigencia; indicador y deduplicación; tres estados del diálogo; teclado; y enlaces. Cada aserción debe leer el DOM después de un clic o tecla real enviados por CDP.

- [ ] **Step 2: Run the test against the current generated HTML**

Run: `node --test docs/exports/tests/tooling_matrix_browser_test.mjs`
Expected: el runner ejecuta los recorridos reales; cualquier fallo describe el resultado observable que no coincide con el diseño.

- [ ] **Step 3: Fix only behavior exposed by a failing scenario**

Si aparece una regresión, agregar primero el caso mínimo que la reproduce y cambiar la plantilla; commitear la plantilla antes de regenerar porque el generador exige una revisión limpia. Si todo pasa, no modificar producción.

- [ ] **Step 4: Document the command and environment override**

Agregar al párrafo de la matriz en `README.md` el comando y `TOOLING_MATRIX_BROWSER`, aclarando que no instala ni descarga navegador.

- [ ] **Step 5: Run both suites**

Run: `python3 -m unittest discover -s docs/exports/tests -p 'test_*.py' && node --test docs/exports/tests/browser_session_test.mjs docs/exports/tests/tooling_matrix_browser_test.mjs`
Expected: PASS, sin diferencias en el HTML generado y sin proceso del test activo.

- [ ] **Step 6: Commit**

```bash
git add README.md docs/exports/tests/tooling_matrix_browser_test.mjs
git commit -m "test: automate tooling matrix interactions"
```

### Task 3: Verificación independiente

**Files:**
- Verify only: all files in Tasks 1–2

**Interfaces:**
- Consumes: both Node test commands and the existing Python suite.
- Produces: evidence that the branch is clean, deterministic and independently reviewed.

- [ ] **Step 1: Run final verification**

Ejecutar ambas suites, `python3 -I docs/exports/build_tooling_matrix_view.py`, `node --check` sobre el script generado y `git diff --check origin/main...HEAD`.

- [ ] **Step 2: Check cleanup by counterexample**

Ejecutar un caso deliberadamente fallido con timeout acotado y comprobar que no queda el PID iniciado ni su perfil temporal.

- [ ] **Step 3: Request independent review**

Pedir revisión solo lectura con foco en límites de proceso, timeouts, ausencia de red y que las aserciones prueben comportamiento real.

- [ ] **Step 4: Commit documentation or fixes, if any**

Aplicar TDD a cualquier corrección y repetir toda la verificación antes de declarar el plan completo.
