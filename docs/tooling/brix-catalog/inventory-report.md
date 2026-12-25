# Inventario observado del catálogo Brix y propuesta piloto

Fecha de observación: 2026-12-13. Alcance: Task 1 y selección del conjunto piloto del plan de revisión; no evalúa ni propone mejoras, no adopta capacidades y no autoriza pilotos. Fuente estructurada: [catalog.json](catalog.json).

## Procedencia y precondiciones

- Checkout Brix inspeccionado en solo lectura: `/Users/denis/conductor/workspaces/brix/jakarta`.
- Revisión evaluada: `1eedd1c7a033accb462bd3341441ea99ac29e3f9`.
- `origin/main` observado: `591c25f4aed01f0f68f25f1f7a59c9b21959bd66`.
- Node.js observado: `v26.13.0`; el paquete declara `>=24`.
- `git status --short` en Brix devolvió solo `?? docs/superpowers/plans/2026-12-13-brix-catalog-vcx-fit.md`. Es el plan suministrado por el usuario y su propia baseline declara que el árbol estaba limpio antes de agregarlo. No se encontró otra diferencia local atribuible al producto.
- El `HEAD` coincide con la revisión que el plan observó al redactarse. La diferencia contra `origin/main` es la serie de diez commits de `image-intake`; no se incorporó silenciosamente como si estuviera en `main`.
- Fuentes de implementación: router `packages/cli/bin/brix.js`, manifiesto `packages/cli/package.json`, directorios empaquetados, schemas, contrato de drivers, tres `SKILL.md` y documentos objetivo de Brix, todos en la revisión fijada.
- Fuentes propietarias de uso: archivos versionados de este repositorio VCX, su historia Git y búsquedas exactas en chats no archivados de los repositorios VCX y Brix en Conductor. No se enumeraron conversaciones generales ni otros repositorios.

Barenboim · adecuación del modelo · 3/3 · Adecuada. Se conservaron el agente y el nivel disponibles: el trabajo exige integrar procedencia documental, Git y sesiones; no se delegó porque el alcance acotado y la prohibición de ampliar la revisión hacían más barato verificar directamente. El entorno no expuso contadores de consumo, por lo que no se afirma ahorro.

## Método y significado de la evidencia

El inventario separa implementación, ciclo de vida, evaluación, adopción y uso. `implementationStatus` describe si la interfaz está implementada, es un objetivo documental o histórica; `lifecycleStatus` distingue activa, candidata y deprecada. `evaluationStatus` y `adoptionStatus` conservan decisiones del contexto propietario sin reescribir el estado técnico.

La evidencia se interpreta en tres planos:

- **Implementación:** router, módulo, schema, driver, skill o contrato documental observable en la revisión fijada.
- **Evaluación:** prueba o informe que examina comportamiento o controles. No cuenta como uso por sí mismo.
- **Uso:** una salida real fue consumida para continuar trabajo y produjo una consecuencia vinculable, con consumidor y revisión identificables.

`usageEvidenceStrength` usa solo dos valores en este primer snapshot:

- `strong`: existe una cadena reconstruible `entrada → ejecución → salida → consumo → consecuencia`, con consumidor y revisión de la capacidad.
- `none`: no se encontró esa cadena. También se usa cuando solo hay documentación, código, tests, fixtures, evaluaciones o una señal cuyo comando no puede atribuirse sin inferencia.

No se agregó un nivel intermedio porque no cambia la decisión de elegibilidad de esta etapa y ampliaría el esquema sin necesidad demostrada.

## Inventario observado

| Capacidad | Superficie | Implementación | Ciclo de vida | Evaluación/adopción | Uso | Piloto elegible |
|---|---|---|---|---|---|---|
| `image-intake` | CLI y motor | `implemented` solo en `HEAD` | `active` | evaluada / sin decisión durable | `none` | No |
| `tool-score` | CLI y motor | `implemented` | `active` | evaluada / sin decisión de catálogo | `strong` | Sí |
| `spec-generator` | CLI `brix idea` actual | `implemented` | `active` | no evaluada / sin decisión | `none` | No |
| `graduate` | CLI | `implemented` | `active` | no evaluada / sin decisión | `none` | No |
| `ci` | CLI | `implemented` | `active` | no evaluada / sin decisión | `none` | No |
| `finops-validate` | CLI y motor | `implemented` | `active` | evaluada técnicamente / sin decisión | `none` | No |
| `seeding` | CLI, motor y driver | `implemented` | `active` | evaluada técnicamente / sin decisión | `none` | No |
| `brix-image-intake` | Skill | `implemented` solo en `HEAD` | `active` | evaluada / sin decisión durable | `none` | No |
| `brix-killer-questions` | Skill | `implemented` | `candidate` | evaluada con casos ficticios / sin decisión | `none` | No |
| `brix-llm-council` | Skill | `implemented` como procedimiento | `active` | evaluada / `approved_with_exception` | `strong` | Sí |
| `idea-intake` | CLI/conversación objetivo | `documented_target` | `candidate` | no evaluada / sin decisión | `none` | No |
| `council-by-file` | CLI/conversación objetivo | `documented_target` | `candidate` | no evaluada / sin decisión | `none` | No |
| `reference-architecture-cost-base` | Objetivo documental | `documented_target` | `candidate` | no evaluada / sin decisión | `none` | No |

No hay una superficie pública actual con `implementationStatus: historical`. Los antecedentes históricos aparecen como procedencia de usos o evaluaciones, no como capacidades actuales adicionales.

### Superficies empaquetadas

`packages/cli/package.json` distribuye `bin`, `src`, `scoring`, `finops`, `seeding` e `image-intake`. El inventario asocia los schemas públicos con su capacidad en vez de crear falsas capacidades separadas:

- `scoring/subfactor-evidence.schema.json` → `tool-score`.
- `finops/billing-ledger.schema.json` → `finops-validate`.
- `seeding/scenario.schema.json` y `seeding/lib/driver-contract.mjs` → `seeding`.
- `image-intake/drivers/macos-vision.mjs` → driver de referencia opcional de `image-intake`, no selección implícita.

## Derivas y contradicciones observadas

1. **`image-intake` no está en `origin/main`.** Está implementado en el `HEAD` fijado y forma parte del paquete de esa revisión, pero los diez commits que lo agregan todavía están por encima de `origin/main`.
2. **`brix idea` tiene dos semánticas incompatibles.** El router actual genera `SPEC.md`; `docs/commands.md` y `docs/idea-intake.md` reservan el nombre objetivo para preparar propuestas. VCX-D055 acuerda el futuro nombre `brix spec`, todavía no implementado.
3. **`brix council` y `/council` están documentados pero no tienen ruta CLI.** `brix-llm-council` es un procedimiento ejecutable por el host; no convierte el objetivo por archivo en un comando público implementado.
4. **Arquitectura de referencia es solo objetivo.** El motor FinOps existente no demuestra generación de arquitectura, precios o presupuestos.
5. **Documentación de requisito inconsistente.** El README de la raíz aclara que `tool score` no necesita Gemini; `packages/cli/README.md` afirma que `brix tool score` y `brix idea` la necesitan. El router y el motor de scoring sostienen la primera descripción.
6. **Skills y CLI no son equivalentes por proximidad.** `brix-image-intake` sí remite al contrato CLI; `brix-llm-council` declara que no existe un driver público; `brix-killer-questions` sigue candidata.

## Evidencia de uso que sí califica

### `tool-score`

Caso reproducible sobre Brix `591c25f4aed01f0f68f25f1f7a59c9b21959bd66`:

1. Entrada: evidencia versionada para `mattpocock-to-spec` y `mattpocock-grilling`.
2. Ejecución: `brix tool score evaluate`, registrada en [score-runs.jsonl](../score-runs.jsonl) líneas 36 y 38.
3. Salida: evaluaciones `decision_pending`, con score, riesgo y recomendación base.
4. Consumo: la autoridad humana tomó decisiones y `brix tool score decide` las registró en las líneas 37 y 39.
5. Resultado: `mattpocock-to-spec` quedó diferida en `fd0a4d2`; `mattpocock-grilling` quedó rechazada en `16059c6`. Los archivos de evaluación y el log quedaron versionados.

Consumidor: gobierno de tooling de VCX. La salida apoyó y conservó la decisión; no la sustituyó. La [verificación de salida externa](../../superpowers/reports/2026-11-01-scoring-engine-external-output-check.md) es evaluación, no uso, pero documenta límites pertinentes de procedencia y reemplazo de decisiones.

### `brix-llm-council`

Caso reproducible sobre la revisión histórica identificada `vcx@b9bb57f:brix/.claude/skills/brix-llm-council/SKILL.md`:

1. Entrada: diseño de deuda heredada `7cf7b0b` y pregunta autorizada.
2. Ejecución: corrida completa de 11 asientos, registrada en el [reporte de la etapa 2](../../superpowers/reports/2026-11-01-council-stage2-runs.md).
3. Salida: [reporte de consejo](../../superpowers/reports/2026-11-01-council-inherited-debt-design.md) completo, con consumo y límites medidos.
4. Consumo: el reporte fue leído como insumo explícito de revisión; no como aprobación.
5. Resultado: el commit `6934489` corrigió el lugar de ejecución de T2, agregó el prerrequisito de hooks, fijó destino de tags, concilió cifras y agregó DH-25. La nota bajó de 8 a 7 por defectos encontrados.

Consumidor: revisión del diseño de deuda heredada de VCX. La revisión es anterior a la extracción del repositorio independiente, pero identifica de forma exacta la fuente de la skill bajo Brix.

Una corrida adicional del 2026-12-13 en [Conductor](conductor://workspace?id=e010daea-6ca8-4a41-97a9-e25efdbec459&session=5bf875eb-9200-4831-905f-629a28392294) produjo un reporte completo, fue consumida para una versión 2 y continuó hasta un plan y una ejecución. Confirma repetición y consecuencia, pero su reporte no fijó el SHA de Brix; por eso no se usa para satisfacer por sí solo el criterio de revisión identificable.

## Propuesta de conjunto piloto

La autoridad humana decide si adopta este conjunto. La propuesta contiene dos capacidades, no tres:

| Orden | Capacidad | Salida consumida | Consecuencia | Revisión y consumidor | Acceso sin datos sensibles |
|---:|---|---|---|---|---|
| 1 | `tool-score` | Evaluación y registro de decisión | Diferimiento y rechazo versionados | Brix `591c25f`; gobierno de tooling VCX | Sí; evidencia en este repositorio |
| 2 | `brix-llm-council` | Reporte de asesoramiento | Diseño corregido y nota reducida | Skill `vcx@b9bb57f`; diseño VCX | Sí; reportes y commit sin contenido sensible |

El orden refleja fuerza y facilidad de reconstrucción, no una evaluación de mejoras. `tool-score` aporta el caso determinista; `brix-llm-council`, el generativo. No se fuerza una capacidad de integración o drivers: ninguna demostró los cuatro criterios dentro del alcance autorizado.

## Candidatos excluidos

- **`image-intake` y `brix-image-intake`:** implementación, tests, fixtures y evaluación no prueban que una cápsula haya sido consumida en una sesión real. La evaluación existente se conserva y no se repitió para obtener un resultado distinto.
- **`brix-killer-questions`:** los casos localizados son ficticios o de evaluación. No apareció un uso posterior con decisión o cambio atribuible.
- **`spec-generator`:** no se localizó un `SPEC.md` consumido con revisión de Brix y consecuencia vinculada. La colisión de nombre es deriva de contrato, no evidencia de uso.
- **`graduate`:** la extracción E1 usó `git subtree split` y `git filter-branch` directamente. Compartir el mecanismo no demuestra invocación de `brix graduate`.
- **`ci`:** existen implementación y workflows, pero no una traza que atribuya un workflow consumido al comando `brix ci`.
- **`finops-validate`:** el reporte E5 dice que un ledger fue válido durante el recambio de un paquete, pero no fija el comando ni su salida. Atribuirlo al CLI sería inferencia; además no se inspeccionó el repositorio consumidor.
- **`seeding`:** hay tests, fake driver y una validación de escenario mencionada en E5; el mismo reporte declara no cubierto `brix seed run`. No se inspeccionó el consumidor y no se atribuyó la salida al CLI.
- **`idea-intake`, `council-by-file` y `reference-architecture-cost-base`:** son objetivos documentados. El uso de la skill de consejo no implementa el comando por archivo.

## Límites

- La búsqueda de sesiones se restringió a chats no archivados de VCX y Brix y a nombres exactos de capacidades. Puede haber usos en chats archivados, otra máquina o un consumidor no enlazado; la ausencia encontrada no prueba inexistencia global.
- No se inspeccionaron repositorios de Salmanazar ni Teyst, no se modificaron y no se usaron como fuente primaria. Las menciones a verificaciones de consumidores provienen de reportes ya versionados en VCX.
- No se leyó el precursor archivado ni carpetas personales de forma indiscriminada. Las únicas fuentes externas al checkout actual fueron el checkout Brix explícito y sesiones/artifacts vinculados por nombre de capacidad.
- Los hashes de commit prueban continuidad de artefactos, no valor causal exclusivo. En particular, la autoridad humana y otros insumos también participaron en las decisiones.
- No se calcularon notas actuales, alternativas ni mejoras. Esos productos pertenecen a una etapa posterior y la orden actual los excluye.
- No se cambiaron decisiones, notas, matriz de tooling ni registros de adopción.

## Verificación de los entregables

- `python3 -m json.tool docs/tooling/brix-catalog/catalog.json`: JSON válido.
- Verificador local sin dependencias: 13 entradas y 13 IDs únicos; 12 de 12 rutas CLI; 3 de 3 skills; estados separados, revisión, fuentes y enlaces locales válidos.
- `betterleaks docs/tooling/brix-catalog --no-banner --no-color --redact --exit-code 1`: sin hallazgos; no se habilitó validación de credenciales ni red.
- Comprobación de whitespace: sin espacios finales. Los dos archivos nuevos suman 494 líneas; `git status --short` no muestra otros entregables.
- No se ejecutaron tests de producto: esta etapa no modifica comportamiento ejecutable. No se hizo commit, PR ni merge.
