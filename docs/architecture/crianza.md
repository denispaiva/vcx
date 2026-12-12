# Crianza

Ficha de la capacidad transversal de aprendizaje continuo de VCX. Nombre visible aprobado por el Owner el 2026-12-11 ([VCX-D086](../decisions/README.md)); identificador técnico `continuous-learning`. El ciclo de cierre de hallazgos que la sostiene es [VCX-D087](../decisions/README.md).

**Misión.** Transformar la experiencia operativa y la evolución tecnológica en mejoras verificables para los componentes de VCX, mediante observación, aprendizaje, exploración, recomendación y evaluación posterior de resultados.

## Qué es y qué no es

Crianza es una capacidad, no un producto, un servicio central ni un agente permanente. No agrega una dependencia ejecutable a la raíz ni invoca modelos por su cuenta. La ejerce el agente que trabaja, con instrumentos que corren a pedido. Observa y recomienda; decidir es de la autoridad de cada ámbito.

| Pieza | Dueño | Qué conserva | Hoy |
|---|---|---|---|
| Método: ciclo de hallazgos, niveles de autonomía y criterios de cierre | Blends | La regla, que vale para cualquier instancia | Definido en VCX-D087 y en esta ficha; pasa al estándar de Blends cuando el piloto lo sostenga, como la regla de Barenboim (VCX-D076) |
| Instrumentos reutilizables | Brix, según VCX-D077 | El código que calcula | Por ahora adaptadores de cada instancia; se extraen con un segundo consumidor |
| Continuidad y memoria de cada instancia | Cellar | Pendientes, decisiones y estado | Índice de pendientes en [`pending-triggers.json`](../decisions/pending-triggers.json) de VCX y, en Solera, su propio registro |
| Evidencia operativa privada | Solera | Observaciones, resultados y correcciones | `~/.vcx/crianza/` en la Mac, fuera de los repositorios, e instrumentos en `.github/scripts/crianza/` de Solera |

Nada privado de Solera se traslada a VCX de forma automática. VCX registra decisiones y hallazgos de nivel organizativo; el detalle queda en Solera y se enlaza.

## Ciclo de un hallazgo

Detección → clasificación → asignación → recomendación → decisión → ejecución → verificación → cierre → reconsideración ante evidencia nueva.

Cada hallazgo vive como un ítem de [`pending-triggers.json`](../decisions/pending-triggers.json) (esquema 2), el mismo índice de VCX-D058, sin duplicar el texto de la decisión que lo origina:

| Campo | Para qué |
|---|---|
| `id`, `decision`, `title` | Identidad estable, decisión de origen y nombre |
| `fingerprint`, `evidenceRevision` | El evento que lo detectó: el mismo evento no genera otro hallazgo; uno cerrado se reabre solo con evidencia distinta |
| `owner`, `responsible`, `origin` | Componente dueño, quien responde y de dónde vino |
| `severity`, `authority` | `alta`, `media` o `baja`; `A0`, `A1` o `A2` |
| `detectedAt`, `dueAt`, `reviewAt` | Detección, vencimiento original y próximo recordatorio. `dueAt` no se mueve sin una prórroga en `extensions` (`from`, `to`, `decision`, `authority: A2`). La CI controla en `--range` que la primera prórroga nueva parta del vencimiento efectivo anterior, que las anteriores no se editen, que un pendiente nuevo no traiga prórrogas y que ningún pendiente desaparezca: se cierra, no se borra. `decision` tiene que ser un ID que exista en el registro: eso prueba que la referencia apunta a una decisión registrada, no que el Owner la haya tomado; eso lo acredita la fila |
| `status`, `blockedBy` | `open`, `blocked` (con qué lo bloquea), `resolved` (resuelto pendiente de verificación) o `closed` |
| `action`, `closure`, `verification`, `history` | Recomendación, criterio de cierre, evidencia de verificación (obligatoria para cerrar) y eventos |

El vencimiento y la resolución se informan por separado: un ítem puede estar resuelto y vencido a la vez. Los días son los de Córdoba.

## Niveles de autonomía

| Nivel | Qué cubre | Límite |
|---|---|---|
| A0 · automático sin alterar obligaciones | Detectar, clasificar, deduplicar, recalcular indicadores, actualizar evidencia permitida y preparar recomendaciones | No cierra, no descarta, no mueve fechas comprometidas |
| A1 · acción reversible preautorizada | Solo lo que cubre una autorización vigente y verificable | El registro exige `authorization`; se anotan alcance, autoridad y resultado |
| A2 · decisión del Owner | Cambios materiales, aceptación de riesgos, excepciones, modelos nuevos, políticas, permisos, costos, prórrogas y controles | Crianza recomienda; el Owner decide y la decisión se registra |

Ninguna extensión de vencimiento es automática.

## Presentación al Owner

`python3 -I scripts/pending_triggers.py --digest` ordena lo que necesita al Owner: decisiones, riesgos importantes, bloqueos, resueltos pendientes de verificación y acciones registradas desde la última revisión. Con `--state <archivo local> --mark-seen` muestra solo lo nuevo; sin novedades, una línea. «Nuevo» incluye lo que cambia con el día sin tocar el archivo (próximo, vence hoy, vencido, en la fecha de Córdoba) y los cambios de severidad, autoridad, recomendación, bloqueo, evidencia, resolución o cierre; un estado que se mantiene no se repite. En Solera, `resume.mjs --vcx <checkout>` agrega esa sección al retomar un proyecto. Es opcional y sin `--vcx` no ejecuta nada de otro checkout. No se crean issues públicos con información privada.

## Estado de la implementación (2026-12-11)

| Capacidad | Estado | Dónde |
|---|---|---|
| Catálogo de Barenboim con fuente única y vista derivada con huella; detección de deriva | Implementado | Solera, `resume/catalog*.mjs` (solera#138) |
| Barenboim falla cerrado y aplica todos los pisos | Implementado | Solera#138 |
| model-watch distingue ausencia, estructura, fuente inaccesible y respuesta incompleta | Implementado | Solera#139 |
| Ciclo de hallazgos: estados, fechas, prórrogas, deduplicación, reapertura y resumen | Implementado | VCX, `scripts/pending_triggers.py` |
| Versiones de herramientas: CLI local, integradas en apps y canales publicados | Implementado, validado en vivo | Solera, `crianza/observe.mjs` (solera#140) |
| Modelos de Codex desde la caché | Implementado; evidencia auxiliar | Solera#140 |
| Modelos de Codex desde App Server, el selector o `codex debug models` | Diseñado, no consultado: requiere autorización o una persona | [Diseño 2A](../superpowers/specs/2026-12-11-crianza-fase-2a-design.md) |
| Registro de resultados y de correcciones, línea base y propuestas | Implementado, validado con fixtures; sin datos reales todavía | Solera#140 |
| Captura automática por hooks o eventos del harness | Diseñado, no implementado | [Diseño 2A](../superpowers/specs/2026-12-11-crianza-fase-2a-design.md#captura-automática-futura) |
| Evaluación de candidatos y experimento de seis pares | Diseñado, no ejecutado | [Diseño 2A](../superpowers/specs/2026-12-11-crianza-fase-2a-design.md) |
| Piloto de Conductor | Protocolo preparado, no ejecutado | [Diseño 2A](../superpowers/specs/2026-12-11-crianza-fase-2a-design.md#piloto-local-de-conductor) |

## Fuera de esta etapa

No se crea VCX-P10. VCX-D040 sigue como propuesta independiente. No se adopta un presupuesto recurrente de exploración. No se modifican `notify`, hooks globales, `AGENTS.md` ni `CLAUDE.md` por aprendizaje automático.
