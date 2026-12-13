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
| `detectedAt`, `dueAt`, `reviewAt` | Detección, vencimiento original y próximo recordatorio. `dueAt` no se mueve sin una prórroga en `extensions` (`from`, `to`, `decision`, `authority: A2`). La CI controla en `--range` que la primera prórroga nueva parta del vencimiento efectivo anterior, que las anteriores no se editen, que un pendiente nuevo no traiga prórrogas, también cuando la base todavía no tiene índice, y que ningún pendiente desaparezca: se cierra, no se borra. Tampoco se puede quitar `dueAt`, mover el vencimiento efectivo (`dueAt`, o `reviewAt` en el esquema 1) sin una prórroga nueva, ni editar o quitar eventos de `history`. `decision` tiene que ser un ID del registro cuya fila nombre el pendiente y la fecha `to`; sin registro, una prórroga falla cerrado. Eso prueba que la referencia apunta a una decisión registrada que menciona esta prórroga, no que el Owner la haya tomado: eso lo acredita la fila. En `--range A...B` el índice, el registro y las evaluaciones se leen de los objetos de Git (B y la base común), nunca del checkout: el mismo rango da el mismo veredicto en cualquier checkout, y un rango que no se resuelve o sin base común falla. En un PR, el workflow audita la punta del PR (`head.sha`) contra `base.sha` y hace checkout de esa misma punta, no del merge ref que GitHub genera: pruebas, script y datos son el objeto que recibe el check; la integración con un `main` más nuevo se vuelve a auditar al actualizar la rama. El resumen informa el estado de cada fecha por separado: un recordatorio vencido no oculta que llegó el vencimiento |
| `status`, `blockedBy` | `open`, `blocked` (con qué lo bloquea), `resolved` (resuelto pendiente de verificación) o `closed` |
| `action`, `closure`, `verification`, `history` | Recomendación, criterio de cierre, evidencia de verificación (obligatoria para cerrar) y eventos. Cada evento es un objeto con `at` (fecha) y `event`, y `evidence` opcional, todos texto no vacío; `{}` o `null` no son eventos. Reabrir un cerrado exige un evento nuevo cuya `evidence` no figure en la base (ni en su historia, ni en `verification`, ni en `evidenceRevision`) y, si el ítem tenía `evidenceRevision`, una revisión distinta |

El vencimiento y la resolución se informan por separado: un ítem puede estar resuelto y vencido a la vez. Los días son los de Córdoba.

## Niveles de autonomía

| Nivel | Qué cubre | Límite |
|---|---|---|
| A0 · automático sin alterar obligaciones | Detectar, clasificar, deduplicar, recalcular indicadores, actualizar evidencia permitida y preparar recomendaciones | No cierra, no descarta, no mueve fechas comprometidas |
| A1 · acción reversible preautorizada | Solo lo que cubre una autorización vigente y verificable | El registro exige `authorization`; se anotan alcance, autoridad y resultado |
| A2 · decisión del Owner | Cambios materiales, aceptación de riesgos, excepciones, modelos nuevos, políticas, permisos, costos, prórrogas y controles | Crianza recomienda; el Owner decide y la decisión se registra |

Ninguna extensión de vencimiento es automática.

## Presentación al Owner

`python3 -I scripts/pending_triggers.py --digest` ordena lo que necesita al Owner: decisiones, riesgos importantes, bloqueos, resueltos pendientes de verificación y vencidos sin autoridad. Con `--state <archivo local> --mark-seen` muestra solo las novedades; sin novedades, una línea. Estar activo y tener novedades son condiciones distintas: cada ítem con novedades aparece una sola vez, en el primer grupo que le corresponde (los anteriores, «Cierres verificados» u «Otras novedades»), con lo que cambió: ítem nuevo, título, origen, decisión, autorización, rutas, estado, cierre con su verificación, reapertura, severidad, autoridad, responsable, dueño, recomendación, bloqueo o evidencia, fecha de recordatorio o de vencimiento movida (con la prórroga que la movió), estado de cada fecha que cambia con el día sin tocar el archivo (próximo, vence hoy, vencido, en la fecha de Córdoba) y eventos nuevos de `history`. Los campos extensos se informan como actualizados sin repetir su contenido en la lista de cambios. Una marca de un esquema anterior se reconoce y omite las diferencias de campos que no registraba; la siguiente `--mark-seen` la reemplaza por el esquema vigente. Un cierre verificado es novedad aunque el ítem ya no esté activo; un ítem cerrado no reaparece porque sus fechas cambien con el día, y lo ya presentado sin cambios no se repite. En Solera, `resume.mjs --vcx <checkout>` agrega esa sección al retomar un proyecto. Es opcional y sin `--vcx` no ejecuta nada de otro checkout. No se crean issues públicos con información privada.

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
| Piloto L1 de Conductor | Autorizado (VCX-D088) y preparado; sin sesiones ejecutadas desde esta implementación | [Orquestación L0 a L4](#orquestación-l0-a-l4-experimental) |

## Orquestación L0 a L4 (experimental)

Marco adoptado como hipótesis en VCX-D088. Describe cuánto de la coordinación entre agentes deja de hacer el Owner a mano; no mide la calidad de un modelo.

| Nivel | Qué es | Estado |
|---|---|---|
| L0 · agentes independientes | Cada harness trabaja por separado y el Owner traslada prompts e informes | Línea base: Crianza v1 |
| L1 · colaboración coordinada por Conductor | Sesiones de Claude Code y Codex en workspaces aislados, con contrato portable de traspaso | Autorizado; en ejecución por el Owner |
| L2 · orquestación asistida por Barenboim | Barenboim propone clase, modelo y sesión para cada paso; el Owner confirma | Se prepara, no se activa |
| L3 · orquestación automática supervisada | Los traspasos se disparan solos dentro de lo autorizado; el Owner supervisa y puede cortar | Solo diseño conceptual |
| L4 · orquestación adaptativa por Crianza | Las reglas de orquestación cambian con la evidencia acumulada, con reversión verificada | Solo diseño conceptual |

Ninguna transición es automática: cada una la autoriza el Owner. Los umbrales son hipótesis iniciales de evaluación; cumplirlos no alcanza para promover.

### Indicadores y denominadores

| Indicador | Definición | Denominador |
|---|---|---|
| Tarea | Unidad con identidad propia y criterio de aceptación: un PR, o un hallazgo del índice sin PR. Se cuenta una vez, en el nivel donde se ejecutó, aunque intervengan varias sesiones o harnesses | — |
| Tarea evaluada | Tarea con resultado registrado (`accepted`, `accepted-with-changes`, `rejected`, `abandoned`) dentro de la ventana | — |
| Traspaso exitoso | La sesión receptora hizo su paso solo con el contrato portable, sin que el Owner reconstruyera contexto | Traspasos intentados |
| Trazabilidad | Se puede reconstruir el resultado desde fuentes: PR, SHA base y final, contrato, revisión y registro | Tareas evaluadas |
| Intervención manual | Acción del Owner que no es una decisión A2 y sin la cual el trabajo no avanza: trasladar informes, reconstruir contexto, crear sesiones o retransmitir hallazgos | Eventos por tarea; la reducción es 1 − promedio del nivel ÷ promedio de la línea base |
| Calidad | Hallazgos materiales aceptados de la revisión independiente por tarea | Tareas revisadas; «sin degradación» compara contra la línea base |
| Incidente de escritura | Dos escritores en el mismo checkout, o una escritura fuera del workspace propio (`git status` y `git worktree list` antes y después) | Absoluto: cero |
| Gasto | Gasto variable adicional | Absoluto: USD 0 (VCX-D088) |
| Recuperación | Una sesión cortada se retoma con solo el contrato; manual en L1, asistida en L2, automática en L3 | Casos verificados |

| Transición | Tareas acumuladas | Traspasos exitosos | Trazabilidad | Reducción de intervención | Además |
|---|---|---|---|---|---|
| L1 → L2 | 10 | 90 % | 100 % | 20 % | Sin incidentes de escritura, violaciones de autoridad ni gasto no autorizado; sin degradación material de calidad; recuperación manual verificada |
| L2 → L3 | 30 | 95 % | 100 % | 40 % | Recuperación asistida; interfaces soportadas; pruebas de rechazo y recuperación |
| L3 → L4 | 100 | 98 % | 100 % | 60 % | Recuperación automática; mejora sostenida; controles y reversión verificados |

**Ventanas.** L1 se mide desde la primera sesión ejecutada en Conductor hasta la evaluación de `conductor-l1-pilot` (2026-12-28) o hasta 10 tareas, lo que llegue primero. Con menos de 10 tareas el resultado es «sin datos suficientes»: no se calculan porcentajes. Las tareas no se arrastran de un nivel a otro.

### Línea base (L0, antes de Conductor)

Crianza v1, implementado el 2026-12-11 por Claude Code desde la terminal:

- Cuatro PR implementados en una sesión.
- Una revisión independiente de Codex sobre los cuatro, que según su informe reprodujo 95 pruebas y reportó siete hallazgos adicionales (H1 a H7, 1,75 por PR). Las correcciones se hicieron en la misma sesión de terminal.
- Dos traspasos, autor → revisor y revisor → autor, los dos por traslado manual del Owner: prompt e informe.
- Sin medir: tiempo hasta un resultado aceptado y consumo de cupo. No hay contador disponible y no se completan con estimaciones.

Lo que mejore desde acá se atribuye a Conductor solo si ocurre en sesiones ejecutadas en Conductor.

### Limitaciones observadas del harness (2026-12-11)

- La CLI `conductor` incluida gestiona workspaces **cloud** y necesita un token de API: no sirve para L1 local sin cambiar credenciales.
- Los workspaces y sesiones locales se crean desde la app, o con herramientas de control que solo existen dentro de una sesión de Conductor. Desde una terminal externa no hay una interfaz soportada, así que el Owner crea las sesiones.
- Cada workspace es un worktree del checkout local. Carga `AGENTS.md` y `CLAUDE.md` del repositorio y las instrucciones globales del usuario. La memoria automática de Claude Code depende de la ruta del proyecto, así que no se comparte con las sesiones de terminal: el contrato portable cubre ese hueco.
- Conductor crea los workspaces desde `origin` y no mueve la rama del checkout raíz.

## Fuera de esta etapa

No se crea VCX-P10. VCX-D040 sigue como propuesta independiente. No se adopta un presupuesto recurrente de exploración. No se modifican `notify`, hooks globales, `AGENTS.md` ni `CLAUDE.md` por aprendizaje automático.
