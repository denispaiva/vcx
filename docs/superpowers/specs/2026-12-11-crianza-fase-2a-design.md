# Crianza · diseño de la fase 2A y del registro de aprendizaje

Fecha: 2026-12-11. Autoridad: implementación de Crianza v1 autorizada por el Owner ese día (fases 0, 1 y 2A; [VCX-D086](../../decisions/README.md)). Este documento fija lo que quedó **diseñado y no ejecutado**; lo implementado está en la [ficha](../../architecture/crianza.md#estado-de-la-implementación-2026-12-11). Ninguna observación de este documento es una aprobación: el catálogo vigente sigue siendo el de [VCX-D078](../../../finops-policy.md#catálogo-vigente).

## Descubrimiento de modelos

Cada observación conserva proveedor, harness, versión del cliente, modelo, alias si existe, niveles de razonamiento, visibilidad, disponibilidad, fecha, fuente y estado de aprobación.

| Orden | Fuente de Codex | Estado al 2026-12-11 | Qué falta |
|---|---|---|---|
| 1 | `model/list` de Codex App Server | No consultada | Iniciar App Server usa la sesión autenticada: requiere autorización expresa del Owner, con alcance (una lectura) y sin crear sesiones de trabajo |
| 2 | Selector nativo | No consultada | Lo mira el Owner en la app y se registra a mano; costo cero |
| 3 | `codex debug models` | No ejecutado | Experimental; puede refrescar el catálogo con la sesión. Misma autorización que el punto 1 |
| 4 | `~/.codex/models_cache.json` | Consultada: solo slug, visibilidad y razonamiento | — |
| 5 | Catálogo del binario | No consultada | Sin interfaz estable para extraerlo |

**Evidencia del día sobre la caché.** En 13 minutos la caché pasó de la escritura del cliente 0.172.0 (01:26 UTC) a la del 0.177.1 (01:39 UTC) y luego a otra, con apariciones y desapariciones como la de `gpt-6.3-astra`. La reescriben los clientes que corren en la Mac, cada uno con su catálogo; ninguna escritura vino de los instrumentos de Crianza, que leen la hora antes de ejecutar binarios. Conclusión: la caché sirve como indicio y nunca como única fuente; un hallazgo de modelo se confirma en el selector o en `model/list`.

En Claude Code no hay una interfaz soportada que liste modelos sin invocar uno; rige el catálogo y la autoidentificación ya registrada (F004).

## Vigilancia de versiones

Situación revalidada el 2026-12-11 con `observe.mjs`:

| Herramienta | Instalación | Versión | Publicado | Lectura |
|---|---|---|---|---|
| Claude Code | CLI local | 2.1.346 | `latest` y `next` 2.1.346; `stable` 2.1.332 | Al día con `latest`, delante de `stable` |
| Claude Code | Conductor 0.105.0 | 2.1.341 | — | 5 parches detrás; la actualiza Conductor |
| Claude Code | App de Claude | 2.1.341 | — | Ídem; la actualiza la app |
| Codex | Conductor 0.105.0 | 0.177.1 | `latest` 0.177.3; `alpha` 0.178.0-alpha.3 | 2 parches detrás; la actualiza Conductor |
| Codex | App de ChatGPT | 0.176.0-alpha.10 | — | Preliminar, una versión menor detrás; la administra la app |
| Codex | CLI propia | No instalada | — | — |
| opencode, antigravity, muse | Conductor | 2.4.6, 1.5.22, 1.4.28 | Sin canal identificado | Se registran, no se comparan |

**Recomendaciones.** No hay acción urgente: ninguna diferencia está asociada a un defecto observado. En el piloto de Conductor, cada resultado declara la versión de su harness, y una diferencia de comportamiento se atribuye primero a la versión. Si se necesita una novedad de Codex 0.177.3, la vía sin tocar apps de terceros es instalar la CLI propia: es una instalación y la decide el Owner (A2). Los binarios integrados no se sustituyen.

## Candidatos

| Candidato | Clase pensada | Anunciado | Observado | Disponible | Desempeño | Aprobación |
|---|---|---|---|---|---|---|
| `gpt-6.2-sol` | `balanced` de Codex | La página oficial de deprecaciones de OpenAI lo recomienda como reemplazo de `gpt-5` | Listado en la caché de Codex (clientes 0.172.0 y 0.177.1), con razonamiento `low` a `ultra` | Sin confirmar en el selector | Sin evidencia propia | No aprobado |
| `gpt-6.1-terra` | Especializado: tareas visuales y uso de computadora | Recomendado como reemplazo de `gpt-5-mini`; Teyst ya lo usa por API para leer etiquetas | Listado en la caché | Sin confirmar en el selector | Uso de Teyst por API, no como agente | No aprobado |
| `gpt-6.3-astra` | `frontier` de Codex | No consultado | Apareció y desapareció de la caché el mismo día según el cliente | No confirmada | Sin evidencia | No aprobado |

Recomendación: el Owner confirma en el selector nativo cuáles se ofrecen (costo cero). Con `gpt-6.2-sol` confirmado, la decisión de `balanced` en Codex puede tomarse con el experimento de abajo o, si el Owner lo prefiere, como aceptación sin medición, igual que VCX-D078. Mientras tanto rige la sustitución hacia `frontier`.

## Experimento de seis pares (no ejecutado)

Objetivo: decidir si `gpt-6.2-sol` sirve como `balanced` de Codex frente a la sustitución vigente (`gpt-6.2-astra`).

- **Pares.** Seis tareas reales y ya resueltas, del historial de Solera y Teyst, con su resultado aceptado como referencia: dos `conventional-implementation`, dos `derived-docs` o `mechanical-edit` y dos de revisión sobre un PR con hallazgos conocidos. Cada tarea corre una vez con el candidato y otra con la referencia, en worktrees separados, con el mismo brief y el mismo nivel de razonamiento (`medium`).
- **Medida.** Aceptación contra el resultado de referencia, retrabajo, hallazgos encontrados en las revisiones y tokens informados por el harness cuando existan. No se convierten a dinero ni a cuota.
- **Presupuesto absoluto.** 12 ejecuciones más 2 reintentos por fallas externas, 14 como máximo, dentro del cupo incluido del plan de Codex. Sin API facturada.
- **Interrupción.** Se detiene ante cualquiera de estos casos:
  - el medidor del plan supera el 80 % de la ventana o el semanal;
  - el medidor no es visible;
  - una ejecución escribe fuera de su worktree;
  - aparece un cargo no cubierto por el plan;
  - el candidato falla dos pares seguidos por causa propia.
- **Decisión.** Si el candidato iguala la aceptación de la referencia en al menos 5 de 6 pares, sin más retrabajo, se propone como `balanced`. Si no, se mantiene la sustitución y se registra el resultado. La decide el Owner.
- **Autorización pendiente.** Ejecutarlo es un benchmark con invocaciones adicionales: no está autorizado en esta etapa.

No se adopta un presupuesto recurrente del 10 % para exploración.

## Registro mínimo de aprendizaje

Implementado en Solera (`.github/scripts/crianza/ledger.mjs`, solera#140). Distingue tarea (identificador existente), ejecución, modelo y nivel recomendados, modelo y nivel efectivos (con `observed` en falso si es autodeclarado), resultado, retrabajo, intervención humana y evidencia de aceptación. No pide trailers en los commits. No guarda conversaciones, prompts, secretos ni credenciales, y los tokens informados no se presentan como cuota consumida.

### Captura automática futura

Evaluadas como mecanismo futuro, sin instalar:

- **Hooks de Claude Code.** `SessionEnd` y `Stop` a nivel de proyecto podrían registrar tarea, rama, SHA y modelo de sesión. Toca configuración de agentes, así que dispara `settings-static-review` (VCX-D058) y requiere decisión del Owner.
- **`notify` de Codex.** No se modifica en esta etapa.
- **Eventos de PR.** Integrado, revertido y CI dan la aceptación sin intervención del agente; leerlos con `gh` es A0.

Criterio para proponer la captura: diez registros manuales que muestren qué campos se llenan de verdad.

## Correcciones del Owner

Implementado en el mismo instrumento. Pesan impacto, recurrencia, confianza, transferibilidad, reversibilidad y autoridad. Una corrección aislada de impacto alto ya da una propuesta. Tres del mismo tema con confianza media o alta también. La repetición no vuelve transversal lo que no es transferible. La propuesta nombra la fuente editable (el `AGENTS.md` del proyecto o del componente, o el estándar de Blends) y la decide el Owner. No hay límite arbitrario de líneas ni edición automática de `AGENTS.md` o `CLAUDE.md`.

## Piloto local de Conductor

Conductor se trata como consola visual opcional, gestor de workspaces, entorno para sesiones combinadas e instrumento de revisión cruzada. No se habilitan Cloud, API keys, servidores MCP ni conexiones autenticadas nuevas. Conductor API y MCP quedan como alternativas futuras.

1. **Tarea.** Una tarea acotada y reversible de Solera, con issue y criterios de aceptación, y sin rutas sensibles.
2. **Implementación.** Claude Code implementa en un workspace de Conductor sobre su propio worktree. Se registran la versión de su harness y el SHA resultante.
3. **Revisión independiente.** Codex revisa ese SHA en otro workspace, sin el contexto de la sesión autora, y deja hallazgos en el PR.
4. **Aislamiento de escrituras.** Antes y después se compara `git status` de los checkouts compartidos de Solera y Teyst y de los demás worktrees. Cualquier escritura fuera del workspace propio detiene el piloto.
5. **Continuidad portable.** Se corta la sesión y se retoma en otra con solo el issue, el SHA y `resume.mjs` como contrato. Se comprueba que no haga falta el historial del chat.
6. **Registro.** Un resultado en `ledger.mjs` con retrabajo e intervención, y un hallazgo en el índice si algo falló.

Autorizado como L1 en VCX-D088. Corrección del 2026-12-11: esta sección pedía `settings-static-review` antes del piloto «porque agrega configuración de agentes», sin decisión que lo sostuviera. Conductor guarda su configuración en la app, no en las rutas de SEC-25, así que esa revisión no bloquea el piloto. Lo que sí rige: antes de una sesión escritora, el Owner mira en Settings el modo de aprobación de herramientas y que no haya MCP agregados. Los agentes nuevos (`conductor-new-agents`) quedan fuera del piloto.
