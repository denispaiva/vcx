# Revisión evidence-first de `tool-score`

Fecha de corte: 2026-12-13. Estado: análisis para aprobación humana; no adopta cambios ni modifica Brix o sus consumidores.

## Resumen y recomendación

**Hecho.** `tool-score` produjo dos evaluaciones que el gobierno de tooling de VCX consumió para continuar trabajo: una terminó diferida y otra rechazada. En Brix HEAD `1eedd1c7a033accb462bd3341441ea99ac29e3f9`, una repetición en seco y offline conservó los resultados observados —61,0 y 67,9— y los 22 tests del directorio `tests/scoring/` pasaron.

**Nota orientativa actual: 7,5/10.** No se encontró una nota canónica previa de la capacidad. La nota de 7/10 en el reporte de `mattpocock-grilling` califica esa candidata, no el motor. Esta baseline nueva no es comparable con otras capacidades mientras no compartan la misma rúbrica.

**Recomendación posterior al experimento.** Mantener Brix y el adaptador actuales. El experimento conservó resultados, hizo autocontenida la procedencia de evaluación y rechazó el caso stale, pero solo permitiría retirar uno de ocho controles observados del adaptador; el criterio aprobado exigía al menos dos. La propuesta experimental queda descartada y la baseline permanece en 7,5/10.

## Alcance, procedencia y límites

Se reutilizaron el [inventario](../inventory-report.md#tool-score) y sus dos cadenas de uso. Se inspeccionaron, sin modificar:

- Brix en `/Users/denis/conductor/workspaces/brix/jakarta`, HEAD exacto `1eedd1c7a033accb462bd3341441ea99ac29e3f9`; el único cambio local era el plan no versionado indicado por el usuario.
- La implementación fijada de [`engine.mjs`](https://github.com/denispaiva/brix/blob/1eedd1c7a033accb462bd3341441ea99ac29e3f9/packages/cli/scoring/engine.mjs), [`decision-registry.mjs`](https://github.com/denispaiva/brix/blob/1eedd1c7a033accb462bd3341441ea99ac29e3f9/packages/cli/scoring/lib/decision-registry.mjs), [política](https://github.com/denispaiva/brix/blob/1eedd1c7a033accb462bd3341441ea99ac29e3f9/packages/cli/scoring/default-scoring-policy.json), schema, router y tests.
- El adaptador [`score-run.mjs`](../../score-run.mjs), el [log de corridas](../../score-runs.jsonl), las evaluaciones persistidas y los commits que conservaron sus consecuencias.
- La [verificación histórica de salida externa](../../../superpowers/reports/2026-11-01-scoring-engine-external-output-check.md), que es evaluación y no evidencia de uso.

La revisión observada en las dos corridas reales fue Brix `591c25f4aed01f0f68f25f1f7a59c9b21959bd66`. Entre esa revisión y HEAD no cambió `packages/cli/scoring/` ni `tests/scoring/`; el único cambio en `packages/cli/bin/brix.js` agrega y aísla el despacho de `image intake`, sin alterar la rama `tool score`. La revisión actual del árbol completo de CLI sí es distinta, por lo que una corrida nueva debe registrar el nuevo `cliTree` aunque el scoring no haya cambiado.

**Límite de inferencia.** Dos decisiones demuestran uso y utilidad puntual, no rendimiento sostenido, reducción de atención ni mejora de la calidad de selección. No se inspeccionaron Salmanazar, Teyst ni otros consumidores, y no se analizaron incidentes fuera de los artefactos vinculados explícitamente.

## Implementación, evaluación y uso

| Clase | Evidencia | Qué permite afirmar |
|---|---|---|
| Implementación | CLI `evaluate`/`decide`, política 1.6.0, schema, historial y tests | Existe un motor determinista con validación, score, riesgo, recomendación y registro de decisión. |
| Evaluación | Verificación de salida externa del 2026-11-01; tests actuales; repeticiones offline de esta revisión | Se conocen contratos, límites y resultados reproducibles bajo las condiciones observadas. No prueba consumo. |
| Uso | `score-runs.jsonl` líneas 36–39, evaluaciones finales y commits `fd0a4d2`/`16059c6` | La salida fue leída y continuada mediante decisiones humanas con consecuencias versionadas. |

## Comportamiento actual y límites históricos

`evaluate` valida evidencia, obtiene o reutiliza comunidad, calcula seis factores, confianza, riesgo y recomendación, y deja `decision_pending`. `decide` valida campos por estado, impide `approved` simple desde riesgo `high`, conserva el estado anterior en un historial inmutable y adjunta la decisión humana. Sin configuración, Brix usa la política embebida y el directorio de invocación; no necesita Gemini.

| Límite observado el 2026-11-01 | Estado en HEAD | Evidencia y atribución |
|---|---|---|
| Política y motor sin procedencia dentro de la evaluación | **Abierto en Brix; mitigado por VCX** | Brix persiste `formulaVersion`, pero no hashes de política o motor. `score-run.mjs` registra `brixHead`, `cliTree`, `policySha256` y `evaluationSha256`. |
| `evidenceInputRef` dependiente del cwd y `sourceEvidence` heredado | **Parcialmente corregido** | Brix deriva `evidenceInputRef` del `toolingRoot`, pero sigue relativo al cwd. `sourceEvidence` continúa como `../../docs/tooling/evaluations.md#<id>` y ese archivo no existe en VCX. El adaptador obliga a ejecutar desde la raíz y fija rutas. |
| Una decisión puede reemplazar otra | **Abierto en Brix; mitigado por VCX** | Brix archiva el estado previo, pero `decide` no exige precondición sobre estado o hash. El adaptador bloquea si ya hay `humanDecision` salvo confirmación explícita con `--replace-decision`. |
| Dependencia del precursor y layout fijo | **Corregido en Brix** | Política embebida, `brix.config.json`, `toolingRoot` y narrativa opcional permiten uso standalone; VCX consume el clon canónico de Brix. |
| Comunidad podía quedar `null` silenciosamente | **Corregido en Brix** | Desde `9eafbf1`, el CLI falla sin comunidad salvo `--offline` o `--allow-missing-community`, deja nota y reutiliza snapshot vigente. |
| Contrato de subfactores no autocontenido | **Corregido en Brix** | Schema propio y test de paridad desde `3f7a104`; el input inválido falla antes de puntuar. |
| Cobertura limitada del smoke histórico | **Mejorada, no completa** | La suite observada cubre router, layout standalone, comunidad ausente/reutilizada y paridad de schema. No prueba una precondición de re-decisión —no existe— ni corridas concurrentes o recuperación transaccional. |
| Salidas del smoke eran efímeras | **Corregido para estos usos** | Las entradas, salidas, historiales y consecuencias de ambos casos quedaron versionados en VCX. |

El control lento sobre todo el precursor fue costo del procedimiento histórico, no del CLI; no hay medición actual que permita trasladarlo a la baseline.

## Dos cadenas reales reconstruidas

### 1. `mattpocock-to-spec`

1. **Entrada.** Evidencia versionada sobre `mattpocock/skills@d1478fcb140db0b93c0c8df17bcfd311844749d0`, con 23 subfactores, snapshot de comunidad disponible, confiabilidad 85 y flags `localWriteReversible`, `networkAccess` y `remoteWrite`: [`mattpocock-to-spec.evidence.json`](../../evaluations/mattpocock-to-spec.evidence.json).
2. **Ejecución.** `brix tool score evaluate` con Brix `591c25f`, `cliTree af14043f…`, política SHA-256 `ce6e1a31…` y reloj fijo `2026-11-21T15:00:00Z`; registrada en el [log](../../score-runs.jsonl), línea 36.
3. **Salida.** 61,0/100; cobertura 95; confianza `high` (94); riesgo `high`; recomendación `advance_with_reservations`; estado inicial `decision_pending`.
4. **Consumo.** La autoridad humana eligió `deferred`; `tool score decide` registró quién, fundamento y revisión al 2026-12-21, línea 37 del log.
5. **Resultado.** La [evaluación final](../../evaluations/mattpocock-to-spec.evaluation.json) quedó diferida y fue versionada por [`fd0a4d24`](https://github.com/denispaiva/vcx/commit/fd0a4d24b51281788e5f60aadcdd65e15b97a382). La adaptación preparada no fue admitida ni usada.

### 2. `mattpocock-grilling`

1. **Entrada.** Evidencia versionada sobre el mismo ref, con 23 subfactores, snapshot disponible, confiabilidad 85 y solo `scopedLocalReadOnly`: [`mattpocock-grilling.evidence.json`](../../evaluations/mattpocock-grilling.evidence.json).
2. **Ejecución.** `evaluate` con Brix `591c25f`, la misma política y reloj fijo `2026-11-22T02:08:33Z`; línea 38 del log.
3. **Salida.** 67,9/100; cobertura 97; confianza `high` (94,9); riesgo `low`; recomendación `advance_with_reservations`; estado inicial `decision_pending`.
4. **Consumo.** La autoridad humana rechazó la candidata porque el encaje estaba cubierto y existían objeciones posteriores; `decide` lo registró en la línea 39.
5. **Resultado.** La [evaluación final](../../evaluations/mattpocock-grilling.evaluation.json) quedó rechazada y fue versionada por [`16059c60`](https://github.com/denispaiva/vcx/commit/16059c60c2a2b7c506187aee3d88200ed7a8d5a7). No se instaló la skill.

En ambos casos la recomendación automática fue igual y la decisión humana distinta. Eso prueba que la salida apoyó el gobierno sin sustituir la autoridad.

## Rúbrica y baseline

La rúbrica puntúa cinco dimensiones de 0 a 2. Cada descuento vive en una sola dimensión; las mitigaciones del consumidor se declaran, pero no se acreditan como correcciones de Brix.

| Dimensión | Criterio para 2,0 | Nota | Descuento con evidencia |
|---|---|---:|---|
| Valor y consecuencia observable | Salida usada repetidamente para decisiones con resultados trazables | 1,8 | Dos casos con consecuencias distintas, pero sin medición de resultado posterior ni repetición temporal; descuento 0,2 solo por amplitud de evidencia. |
| Reproducibilidad y procedencia | Registro autocontenido, referencias estables y reproducción exacta | 1,3 | La repetición fue exacta y hay snapshots/historial; faltan hash de política y revisión del motor dentro del registro, y `sourceEvidence` está roto. Descuento 0,7 solo aquí. |
| Autoridad y control de decisión | Separación humano/motor y reemplazo sujeto a precondición explícita | 1,5 | Estados, racionales y gate de riesgo son claros; Brix permite re-decidir sin hash/estado esperado. El adaptador mitiga, no corrige el motor. Descuento 0,5 solo aquí. |
| Fallos, recuperación e integridad | Degradación visible, operación reintentable y escritura consistente ante concurrencia/fallo parcial | 1,5 | Comunidad fail-closed, offline e historial inmutable están implementados; evaluación, evidencia, narrativa y log no forman una transacción y el adaptador declara que no bloquea concurrencia. Descuento 0,5 solo aquí. |
| Simplicidad, portabilidad y costo total | Uso standalone, sin dependencia innecesaria y atención medida/baja | 1,4 | No llama a un LLM y funciona standalone; armar 23 subfactores y sostener motor + adaptador + log agrega atención no medida. Descuento 0,6 solo aquí. |
| **Total** |  | **7,5/10** | Baseline orientativa, nueva y no comparable. |

## Puntos débiles y riesgos

- **Hecho:** una evaluación Brix aislada no prueba por sí misma con qué política y árbol de motor se produjo. La cadena VCX lo resuelve en un segundo artefacto.
- **Hecho:** Brix conserva historia, pero no rechaza una decisión construida sobre un estado que cambió entre lectura y escritura. El adaptador tampoco tiene lock; solo detecta divergencias antes y después.
- **Hecho:** `sourceEvidence` no resuelve en VCX. El `humanDecision.rationale` contiene la procedencia útil, pero no repara la referencia estructurada.
- **Hipótesis:** llevar los dos primeros controles al motor podría simplificar consumidores. No está demostrado que reduzca atención total; podría duplicar gobierno específico de VCX o endurecer una API que otros consumidores usan de otro modo.
- **Hipótesis:** automatizar más subfactores reduciría costo, pero también podría degradar la calidad de los factores contextuales `fit` y `sustainability`. No se recomienda sin medir desacuerdo y falsos positivos.

## Alternativas de intervención

### Simplificar o no intervenir

Mantener Brix y el adaptador sin cambios es la opción recomendada hoy. Costo incremental cero y rollback nulo; conserva el comportamiento probado. Su límite es aceptar dos fuentes de procedencia y un control de concurrencia incompleto.

### Mejorar Brix

La mejora mínima plausible sería agregar al registro procedencia autocontenida —hash de política y revisión/árbol del motor provistos por el caller— y una precondición opcional `expectedEvaluationSha256` para `decide`/re-evaluate. No se propone mover autoridad o política de VCX a Brix. Una escritura transaccional completa puede esperar hasta que exista un fallo o concurrencia observada; implementarla ahora sería más compleja y no está justificada por los dos casos.

### Adaptar el consumidor

VCX ya fija cwd, política, output, revisión, hashes y reemplazo consciente. Si Brix incorporara controles equivalentes, el consumidor debería adelgazar eliminando duplicación, no mantener dos implementaciones. Mientras tanto, agregar más lógica al wrapper aumentaría la deuda sin evidencia de beneficio.

### Candidatos externos comprobados y excluidos

Se verificaron candidatos reales al 2026-12-13, pero ninguno resuelve el mismo problema completo; por eso no se propone una alternativa externa.

| Candidato | Revisión, licencia y mantenimiento | Privacidad, costo total y salida | Motivo de exclusión |
|---|---|---|---|
| [OSS Review Toolkit (ORT)](https://github.com/oss-review-toolkit/ort) | Release [101.0.0](https://github.com/oss-review-toolkit/ort/releases/tag/101.0.0), 2026-12-10; [Apache-2.0](https://github.com/oss-review-toolkit/ort/blob/101.0.0/LICENSE); releases activas y proyecto Linux Foundation. | CLI/Docker autogestionado, sin tarifa de licencia; requiere cómputo, configuración y operación. Advisor consulta servicios configurados, por lo que los identificadores de paquetes pueden salir del entorno. Produce resultado ORT, violaciones de política, SBOM CycloneDX/SPDX y reportes HTML/Markdown/PDF según [documentación oficial](https://oss-review-toolkit.org/ort/docs/intro). | Evalúa dependencias, licencias, vulnerabilidades y reglas de compliance; no puntúa encaje/sostenibilidad/adopción de una herramienta ni registra la decisión humana equivalente. |
| [OpenSSF Scorecard](https://github.com/ossf/scorecard) | Release [v5.7.0](https://github.com/ossf/scorecard/releases/tag/v5.7.0), 2026-11-19, tag verificado; [Apache-2.0](https://github.com/ossf/scorecard/blob/v5.7.0/LICENSE); proyecto activo. | CLI/binario/contenedor sin tarifa de licencia; requiere cómputo y atención, y consulta forge/OSV para varios checks. Publicar en la API es opt-in mediante `publish_results`; las salidas CLI documentadas son texto y JSON según la [documentación oficial](https://github.com/ossf/scorecard#using-scorecard). | Mide postura de seguridad del repositorio. Puede aportar evidencia a `security`/`engineering`, pero no reemplaza la rúbrica contextual ni el flujo de decisión de `tool-score`. |

No se agregaron dependencias ni se ejecutaron estas herramientas.

## Mapa de mejora y evidencia necesaria

Los aumentos son topes orientativos sobre esta misma rúbrica; no son promesas ni se suman automáticamente.

| Defecto observado | Cambio propuesto | Evidencia necesaria | Aumento máximo justificable |
|---|---|---|---:|
| Registro Brix sin procedencia autocontenida y referencia `sourceEvidence` inválida | Agregar bloque de procedencia proporcionado por el caller y referencias relativas al artefacto o URI explícita | Repetición exacta de ambos casos desde solo el registro + evidencia; hashes verificados; todos los enlaces resolviendo | +0,5 |
| Re-decisión sin precondición de estado/hash | `--expected-evaluation-sha256` opcional y rechazo de escrituras stale | Test que reproduce dos escritores y demuestra rechazo sin perder historial; compatibilidad del flujo normal | +0,3 |
| Escrituras de evaluación/evidencia/narrativa/log separadas | Definir frontera transaccional mínima o protocolo de recuperación explícito | Inyección controlada de fallo en cada paso; reintento sin duplicado ni estado ambiguo | +0,3 |
| Atención de autoría y doble registro no medida | Medir tiempo, correcciones y artefactos; adelgazar el adaptador solo si Brix absorbe controles generales | Al menos tres casos adicionales, tiempo de operador, reintentos y divergencias antes/después | +0,3 |
| Solo dos consecuencias observadas | Ampliar observación, no el producto, antes de afirmar eficacia general | Resultados posteriores de decisiones aceptada/diferida/rechazada con revisión y consumidor fijados | +0,2 |

## Experimento en sombra ejecutado

La autoridad humana autorizó este experimento el 2026-12-13. Se ejecutó en un worktree detached descartable fijado a Brix `1eedd1c7a033accb462bd3341441ea99ac29e3f9`, bajo `.context/tmp` de este workspace. La red quedó deshabilitada en las corridas mediante `--offline` y variables de autenticación vacías; los tests usan fixtures locales e inyección controlada. No se instalaron dependencias ni se incurrió en gasto incremental.

### Método y patch experimental

Se aplicó TDD estricto: dos tests de proceso real fallaron primero por los comportamientos ausentes y pasaron después del cambio mínimo. El patch temporal —SHA-256 `47e689d8b7e0b430466167fb39497221b37144baa43252b6c1833b71b24b3e18`— tocó solo tres archivos de Brix y no se conservó:

- `engine.mjs`: aceptó en conjunto `engineRevision`, `engineTree` y `policySha256` proporcionados por el caller y los incorporó como `runProvenance` al registro.
- `decision-registry.mjs`: comparó opcionalmente `expectedEvaluationSha256` con el archivo vigente antes de archivar o escribir.
- `cli-wiring.test.mjs`: agregó un test de procedencia y otro que compara evaluación, evidencia e historial antes/después de una escritura stale.

Tamaño observado: 171 inserciones y 3 eliminaciones, incluidas 121 líneas de tests. No se incorporó política de VCX, lock, transacción ni dependencia nueva.

### Invocaciones locales

El conteo incluyó cada ejecución de tests, replay, auditoría o medición. La creación, inspección y eliminación del worktree no se contaron como invocaciones del experimento.

| # | Invocación | Resultado |
|---:|---|---|
| 1 | Suite baseline `tests/scoring/*.test.mjs` | 22/22 pass en HEAD limpio. |
| 2 | Tests nuevos dirigidos, RED | 0/2 pass: faltaban `runProvenance` y rechazo stale, las dos causas esperadas. |
| 3 | Tests nuevos dirigidos, GREEN | 2/2 pass. |
| 4 | Suite de scoring posterior | 24/24 pass. |
| 5 | Replay offline persistido de `mattpocock-to-spec` | 61,0; riesgo `high`; `advance_with_reservations`. |
| 6 | Replay offline persistido de `mattpocock-grilling` | 67,9; riesgo `low`; `advance_with_reservations`. |
| 7 | Auditoría de los dos registros sin leer `score-runs.jsonl` | 2/2 con score, riesgo, recomendación y tres campos de procedencia verificados. |
| 8 | Re-evaluación válida con hash vigente | Aceptada; creó un estado posterior distinto para el caso stale. |
| 9 | `decide` con el hash anterior | Rechazado con exit 1; hash agregado del árbol idéntico antes/después (`22eb197d…`). |
| 10 | Medición del adaptador | 8 controles observados; 1 control retirable; 4 campos duplicados; 0 artefactos persistentes retirables. |
| 11 | Suite final de scoring | 24/24 pass. |
| 12 | Cierre de presupuesto y alcance | 12/12 invocaciones; patch limitado a los tres archivos indicados. |

Tiempo de operador medido desde la creación del worktree hasta el cierre del presupuesto: 266 segundos, redondeados conservadoramente a **5 minutos**. Presupuesto consumido: 5/120 minutos, 12/12 invocaciones, USD 0 incrementales y 0 dependencias.

### Resultados y límites

**Hechos comprobados:**

- 2/2 resultados originales conservaron exactamente `overallScore`, riesgo y recomendación.
- 2/2 evaluaciones incluyeron HEAD, árbol de CLI y SHA-256 de política, verificables sin `score-runs.jsonl`.
- 1/1 intento stale fue rechazado antes de modificar cualquier archivo del output temporal.
- De ocho controles observados en `score-run.mjs`, solo la comparación del registro vigente con el hash del último log podría trasladarse al motor. Los campos `brixHead`, `cliTree`, `policySha256` y `formulaVersion` podrían dejar de duplicarse en el log, pero eliminar campos no equivale a retirar controles.
- Ningún artefacto persistente completo puede retirarse: `score-runs.jsonl` aún conserva comando, operador, autorización implícita, estado previo y procedencia de cada `decide`.

Los ocho controles y el denominador usado en el criterio de descarte son:

| # | Control del adaptador | Evidencia en `docs/tooling/score-run.mjs` | Efecto del patch experimental |
|---:|---|---|---|
| 1 | Ejecutar desde la raíz explícita de VCX | líneas 148–151 | Se conserva; el motor no conoce el contexto propietario. |
| 2 | Impedir flags/configuración que desvíen rutas fijadas | líneas 153–160 | Se conserva. |
| 3 | Exigir tiempo, operador e identidad de candidato válidos | líneas 162–185 | Se conserva; son autoridad y procedencia del consumidor. |
| 4 | Verificar motor/política limpios y capturar su fingerprint antes de correr | líneas 187–191 | Se conserva; `runProvenance` acepta la afirmación del caller, no la comprueba. |
| 5 | Comparar el hash del registro vigente con la última línea del log | líneas 193–207 | **Retirable:** `expectedEvaluationSha256` permite mover la precondición de escritura al motor. |
| 6 | Exigir confirmación antes de reemplazar una decisión humana | líneas 209–223 | Se conserva; es política de gobierno de VCX. |
| 7 | Verificar disponibilidad/ausencia autorizada de evidencia comunitaria antes y después | líneas 225–242 y 316–325 | Se conserva; depende de la política y del colector del consumidor. |
| 8 | Comprobar que motor y política no cambiaron durante la corrida | líneas 295 y 305–313 | Se conserva; el patch no vuelve atómica la corrida. |

Clasificación aplicada: un control cuenta como retirable solo si el adaptador puede eliminar su gate completo sin perder la propiedad que protege. Quitar del log `brixHead`, `cliTree`, `policySha256` o `formulaVersion` reduce campos duplicados, pero no elimina los controles 4 u 8; por eso el resultado es 1/8 y no 5/8. Las referencias de línea corresponden a VCX `c9310cac859e1e42ea3f5fbd1cad458838308155`, la revisión base de esta captura.

**Límites:**

- La procedencia es una afirmación del caller; Brix no la recomputa. El consumidor todavía debe calcularla y comprobar que motor/política no cambien durante la corrida.
- `decide` conserva la procedencia de la evaluación, pero no registra por separado la revisión del motor que ejecutó la decisión.
- La comparación del hash y la escritura no son atómicas; persiste una ventana TOCTOU y no se probó concurrencia real.
- La rama temprana por conflicto de identidad no recibió `runProvenance` en este patch mínimo; los dos casos reales no ejercitan esa rama.
- El experimento cubrió una escritura stale secuencial, no recuperación de fallo parcial ni transacciones, fuera del alcance aprobado.

### Criterio de descarte y nota posterior

| Condición de descarte | Resultado |
|---|---|
| Cambia un score, riesgo o recomendación | No. |
| No rechaza la escritura stale | No; la rechazó sin cambios de archivos. |
| Duplica política de VCX en Brix | No. |
| No permite retirar al menos dos controles del adaptador | **Sí: solo permite retirar uno.** |
| Supera dos horas o doce invocaciones | No; consumió 5 minutos y exactamente 12 invocaciones. |

**Decisión del experimento:** descartar este patch como propuesta de implementación. El beneficio de procedencia es real, pero no alcanza el umbral de simplificación aprobado y deja sin resolver la procedencia de `decide`, la confianza en el caller y la ventana TOCTOU. La baseline se conserva en **7,5/10**; no hay aumento justificable de nota.

### Rollback e aislamiento

El worktree experimental y `.shadow-output/` fueron eliminados mediante `git worktree remove --force` después de capturar la evidencia; la ruta validada ya no existe ni figura en `git worktree list`. Brix canónico permaneció en `1eedd1c7a033accb462bd3341441ea99ac29e3f9` y conservó como único cambio local el plan no versionado preexistente.

Los tres worktrees preexistentes conservaron sus rutas y branches. Durante el experimento, el worktree ajeno de Chicago avanzó de `4e4c79b` a `5a2e0f2`; esta sesión no ejecutó comandos ni escribió allí. Se registra la diferencia en vez de atribuirla al experimento.

## Verificación realizada

- Brix HEAD y estado local comprobados; scoring sin diferencias respecto de la revisión usada en los dos casos.
- `node --test tests/scoring/*.test.mjs`: 22 tests, 22 pass, 0 fail.
- Dos `evaluate --offline --dry-run` en HEAD: 61,0 y 67,9; ambos exit 0 y sin escritura.
- Hash actual de la política: `ce6e1a319f1f296cdf491fe38dfa32ee08306f9ba6dedcadac21f9cd5ad49161`, igual al registrado en ambos usos.
- Experimento TDD: RED 0/2 por causas esperadas; GREEN 2/2; suite final 24/24.
- Presupuesto experimental: 5/120 minutos, 12/12 invocaciones, red offline, 0 dependencias y USD 0 incrementales.
- Rollback: patch y outputs limitados al worktree temporal y eliminados; Brix canónico intacto y worktrees preexistentes conservados en sus rutas/branches.

## Decisiones humanas pendientes y siguiente paso

1. Aprobar o rechazar la recomendación de **mantener Brix y el adaptador actuales**.
2. No abrir una propuesta de implementación basada en este patch: activó el criterio de descarte.
3. Reconsiderar una mejora solo ante evidencia nueva de incidentes, costo de atención o un diseño que retire al menos dos controles sin perder procedencia de `decide` ni protección contra carreras.

No se tomó ninguna decisión de adopción ni se evaluó `brix-llm-council`.
