# Revisión evidence-first de `brix-llm-council`

Fecha de observación: 2026-12-13. Alcance: segundo candidato del piloto definido en el [inventario](../inventory-report.md). Esta revisión no ejecuta el consejo, no modifica la skill, no implementa mejoras y no decide adopción.

## Conclusión ejecutiva

**Baseline orientativa: 6,6/10.** Es una baseline nueva para esta revisión; no existe una nota canónica previa de 1 a 10 para la capacidad y, por lo tanto, no es comparable con otras capacidades. Hay dos usos reales con consumo y consecuencia observables. El caso histórico fija exactamente la revisión de la skill; la corrida del 2026-12-13 confirma repetición y utilidad secundaria, pero no fijó el SHA de Brix.

La evidencia sostiene mantener la skill como herramienta excepcional, consultiva y autorizada por corrida. No sostiene ampliarla ni invertir todavía en cambios: falta demostrar que 11 asientos aportan hallazgos decisionales que una única revisión independiente no produciría. La mejora de mayor valor informativo es una comparación pareada y ciega; se propone al final, pero no se ejecutó.

## Procedencia y límites

### Hechos verificados

- Brix fue inspeccionado en solo lectura en `/Users/denis/conductor/workspaces/brix/jakarta`.
- `HEAD` observado: `1eedd1c7a033accb462bd3341441ea99ac29e3f9`, igual a la revisión fijada por el encargo.
- El único cambio local observado en Brix sigue siendo el plan suministrado por el usuario: `?? docs/superpowers/plans/2026-12-13-brix-catalog-vcx-fit.md`.
- Revisión histórica realmente usada: `vcx@b9bb57f:brix/.claude/skills/brix-llm-council/SKILL.md`.
- Fuentes primarias locales: [reporte de etapa 2](../../../superpowers/reports/2026-11-01-council-stage2-runs.md), [reporte consumido](../../../superpowers/reports/2026-11-01-council-inherited-debt-design.md), [evaluación de etapa 3](../../../superpowers/reports/2026-11-01-council-stage3-evaluation.md), [evaluación estructurada](../../evaluations/brix-llm-council.evaluation.json), commit de consecuencia `6934489fcae70085b81accd8c87bb96cc8b4a3de` y [sesión secundaria de Conductor](conductor://workspace?id=e010daea-6ca8-4a41-97a9-e25efdbec459&session=5bf875eb-9200-4831-905f-629a28392294).
- No se inspeccionaron Salmanazar ni Teyst. Las menciones que aparecen dentro de documentos ya producidos no se usaron como fuentes de esta revisión.

### Límites

- La relación entre una salida del consejo y una consecuencia no prueba causalidad exclusiva: la autoridad humana, otras fuentes y revisiones posteriores también intervinieron.
- La corrida secundaria leyó una copia local de la skill, pero su reporte no conservó el SHA de Brix. Sirve como evidencia de repetición, consumo y resultado; no valida por sí sola `1eedd1c7`.
- Los minutos de atención humana, los tokens y el costo monetario de la corrida secundaria no fueron expuestos. Una suscripción incluida no equivale a costo cero.
- No se reprodujo ninguna corrida y no se verificó empíricamente el comportamiento de las correcciones posteriores a `b9bb57f`.

## Continuidad entre la revisión usada y Brix actual

El procedimiento central permanece: una entrada Markdown con revisión y pregunta explícitas, cinco asesores independientes, cinco revisores con orden rotado, una síntesis, máximo de 11 invocaciones sin reintentos, hash de corrida, reporte consultivo, preservación de parciales y decisión reservada al humano. También permanece la limitación declarada: varias personas o asientos de una misma familia no prueban independencia entre modelos; el reporte debe marcar `decorrelated: false`.

Cambios materiales en `1eedd1c7` respecto de `b9bb57f`:

| Cambio actual | Límite histórico que atiende | Estado de evidencia |
|---|---|---|
| `disable-model-invocation: true` y metadatos de invocación explícita | Evitar activación implícita | Implementado; no probado por una corrida fijada a `1eedd1c7` |
| Estado `approved_with_exception`, autorización por corrida | La candidata no tenía admisión | Decisión documentada; no es mejora de calidad |
| Declaración del contexto cargado por el host y consigna de no usarlo | Un asesor histórico usó instrucciones del workspace fuera de referencias | Límite reconocido y mitigado por instrucción; el host todavía puede cargarlo |
| Conteo de palabras, sin truncar, descartar ni reintentar | 7 de 14 respuestas de asesores medidas excedieron el límite; también hubo excesos posteriores | Implementado como medición de calidad; no se probó en `HEAD` |
| Prohibición de autoidentificarse y recorte registrado de la mención | Cuatro asesores se autoidentificaron | Implementado; no se probó en `HEAD` |
| Revisores con encuadre mínimo y sin fuentes; evalúan soporte interno | Los revisores históricos denunciaron como “inventados” hechos que no podían verificar | Reformulado; no se probó en `HEAD` |
| Síntesis con documento y fuentes, declarada como único verificador factual | Verificación concentrada en un asiento | El riesgo quedó explícito, no eliminado |
| Reporte con presencia de contexto, conteos y recortes | Faltaba trazabilidad de esos límites | Implementado; no se probó en `HEAD` |
| Ruta canónica `.agents/skills/` y metadatos para hosts | Extracción de Brix y distribución a más de un host | Continuidad de empaquetado; no demuestra uso |

La evidencia histórica sigue aplicando al núcleo de 11 asientos, al guard de repetición, al tratamiento de parciales, a la advertencia sobre una sola familia y al orden de magnitud de consumo. No valida las mitigaciones nuevas. La frase actual “sin uso medido” en `SKILL.md` y `PROVENANCE.md` quedó desactualizada frente a los dos usos reconstruidos; es deriva documental, no ausencia de uso.

## Cadenas de uso atribuibles

### Caso 1 · Diseño de deuda heredada, revisión fijada

| Eslabón | Evidencia |
|---|---|
| Entrada | Diseño `7cf7b0b`, referencias cerradas y pregunta autorizada sobre el supuesto que podía heredar o agravar deuda |
| Ejecución | Skill `vcx@b9bb57f:brix/.claude/skills/brix-llm-council/SKILL.md`; 11 asientos completos; tres clases observadas de Claude 5.5, una sola familia; `decorrelated: false` |
| Salida | [Reporte completo del consejo](../../../superpowers/reports/2026-11-01-council-inherited-debt-design.md), `run_hash: dc0049e8b693`, 158.856 tokens de salida y 1.906.774 de entrada incluida caché; dinero `not_measured` |
| Consumo | El reporte fue leído como insumo explícito de revisión, no como aprobación ni decisión |
| Resultado | `6934489` corrigió el lugar de ejecución de T2, exigió hooks activos, fijó destino de tags, reconcilió cifras, agregó DH-25 y corrigió la visibilidad propuesta; la nota del **documento** bajó de 8 a 7 |

La atribución es fuerte porque entrada, revisión de la skill, reporte, consumidor y commit están identificados. No se afirma que el consejo haya sido la única causa de todos los cambios.

### Caso 2 · Session Bootstrap, evidencia secundaria

| Eslabón | Evidencia |
|---|---|
| Entrada | Informe de diagnóstico fijado como documento autocontenido `dc14c610a665`, pregunta explícita y referencias adicionales vacías |
| Ejecución | Una corrida autorizada, máximo 11, completó 5 asesores, 5 revisores y 1 síntesis sin reintentos; todos los asientos heredaron la misma familia/modelo OpenAI y se declaró `decorrelated: false` |
| Salida | Reporte completo local `2026-12-12-council-session-bootstrap-plan.md`; concluyó que faltaban diseño causal, taxonomía, denominadores y métricas coherentes |
| Consumo | El usuario preguntó cómo elevar la nota y luego autorizó seguir la recomendación; los hallazgos se incorporaron a `session-bootstrap-plan-v2.md` |
| Resultado | La versión 2 separó alerta, intervención y bloqueo, corrigió unidad de análisis y umbrales, agregó atribución, GRIS y puertas; la nota del **documento** pasó de 6 a 8 y después continuó a planificación y ejecución |

Esta cadena prueba consumo y consecuencia, pero no conserva la revisión de Brix en el reporte. Por eso refuerza repetición y utilidad, no la validez de `HEAD`.

## Mediciones existentes

| Dimensión | Observado | Lectura permitida |
|---|---|---|
| Invocaciones de uso real | 11 históricas + 11 secundarias = 22 | Dos corridas completas consumidas |
| Invocaciones de evaluación | 11 en fixture inyectado + 5 en fixture con fallo; repetición idéntica rechazada con 0 | La evaluación agrega 16 invocaciones, no uso |
| Total documentado | 38 invocaciones entre uso y evaluación | No mezclar con adopción: solo 22 fueron usos reales reconstruidos |
| Fallos/parciales en usos reales | 0 de 2 corridas | Muestra demasiado pequeña para estimar confiabilidad |
| Fallos/parciales en evaluación | 1 parcial de 2 corridas de evaluación iniciadas; cancelación antes de la primera respuesta del asiento fallido | Prueba preservación temprana, no recuperación de un fallo a mitad de salida; el uso histórico completo no integra este denominador |
| Reintentos | 0 automáticos; una repetición exacta fue bloqueada | El guard evita duplicar la corrida completa observada |
| Diversidad histórica | Haiku, Sonnet y Opus 5.5; todos Claude | Tres clases, una familia; no independencia entre proveedores |
| Diversidad secundaria | Un modelo/familia OpenAI para los 11 asientos | Personas distintas no son modelos distintos |
| Diversidad conjunta | Claude en una corrida y OpenAI en otra | No hubo diversidad entre familias **dentro** de una corrida |
| Repetición | Dos usos completos en problemas distintos | Confirma repetición del patrón, no reproducibilidad sobre una misma revisión |
| Utilidad decisional | Un diseño corregido y una versión 2 con criterios falsables | Consecuencias vinculables, sin causalidad exclusiva ni control comparador |
| Atención | Lectura y decisiones humanas observables; minutos no medidos | No se puede calcular ahorro ni costo de operador |
| Consumo histórico | Real: 158.856 salida / 1.906.774 entrada; fixture completo: 102.155 / 1.637.071; parcial: 36.053 / 542.015 | Consumo alto y variable; incluye caché en entrada |
| Consumo secundario | No expuesto | No inventar tokens ni equipararlo a cero |
| Dinero | `not_measured`; corrida secundaria sin API pay-per-use autorizada | Costo incremental monetario desconocido; suscripción y atención siguen siendo costo |

## Escalas que no deben mezclarse

1. **Motor de tooling:** `57,99046679815912/100`, presentado como 58,0; confianza `medium` (70,2), cobertura 56, riesgo `medium`, recomendación base `do_not_advance`. La autoridad registró `approved_with_exception`; no convirtió el resultado en cumplimiento. La evaluación fue sobre `vcx@45f961a:...`, no sobre `1eedd1c7`. La revisión humana del 2026-12-01 conservó la excepción, la autorización por corrida y las reservas —sin verificación automatizada, corrección `ce392b1` sin reverificar, un host/una familia y rúbrica asignada por el mismo modelo que escribió la skill—; `reviewAt` y vencimiento quedaron en 2027-01-31.
2. **Baseline de esta revisión:** **6,6/10**, juicio orientativo definido abajo. Es una escala nueva y no comparable con el motor ni con otras capacidades sin la misma rúbrica.
3. **Notas de documentos revisados:** 8→7 para el diseño de deuda heredada y 6→8 para Session Bootstrap. Miden esos documentos, no la skill.

## Rúbrica y baseline orientativa

Cada dimensión vale 2 puntos. Los descuentos se asignan a un solo defecto primario para no contarlo dos veces.

| Dimensión | Nota | Evidencia y descuento único |
|---|---:|---|
| Utilidad decisional observada | 1,8/2 | Dos salidas fueron consumidas y seguidas por cambios concretos. Descuento 0,2: falta un comparador que permita atribuir valor incremental; no se vuelve a descontar la misma falta en costo. |
| Trazabilidad, autoridad y alcance | 1,6/2 | El uso histórico fija entrada, skill, reporte, autoridad y consecuencia; la skill es consultiva y por corrida. Descuentos: 0,25 porque la secundaria no fijó SHA y 0,15 porque la documentación actual dice todavía “sin uso medido”. |
| Resiliencia y repetibilidad | 1,3/2 | Guard de repetición, parciales preservados y ausencia de reintentos automáticos comprobados. Descuentos: 0,5 porque no hay reanudación y 0,2 porque el único fallo inducido ocurrió antes de la primera respuesta. |
| Independencia y verificación epistémica | 0,9/2 | Orden rotado y anonimización reducen sesgos de presentación. Descuentos: 0,7 porque ninguna corrida tuvo familias independientes y 0,4 porque un único sintetizador concentra verificación factual. |
| Costo total y operabilidad | 1,0/2 | El procedimiento es explícito y no agrega una dependencia ejecutable a Brix. Descuentos: 0,5 por 11 invocaciones y consumo alto; 0,3 por dependencia operativa del host; 0,2 porque dinero y atención humana no se midieron. |
| **Total** | **6,6/10** | Baseline nueva, no canónica y no comparable sin esta rúbrica. |

## Oportunidades y alternativas

### Simplificar o no intervenir

Mantener la skill sin cambios y reservarla para decisiones transversales donde una revisión única pueda omitir perspectivas materiales. Usar una sola revisión independiente como opción predeterminada. Esta opción no eleva la nota de la capacidad, pero reduce gasto, atención y riesgo de falsa diversidad mientras falta evidencia incremental.

### Mejorar la skill

- Incorporar en el reporte la revisión exacta de la skill y su procedencia, provistas por el caller o verificadas por el host.
- Definir un checkpoint reanudable por asiento con identidad de operación, sin repetir asientos completos.
- Separar la síntesis de la verificación factual o registrar una verificación posterior independiente.
- Reemplazar “sin uso medido” por vínculos de evidencia, sin convertirlos en adopción general.

Son propuestas; no se modificó Brix y ninguna está aprobada.

### Adelgazar o mejorar el host/adaptador

El host puede resolver parte del problema sin incorporar política de VCX en Brix: fijar SHA de skill, identidad real de modelo, tiempos, tokens y costo; comprobar referencias autorizadas; y rechazar una configuración que anuncie diversidad no observable. Brix debe conservar el contrato, mientras el adaptador aporta datos del entorno que la skill no puede observar.

### Alternativa externa real

[`karpathy/llm-council`](https://github.com/karpathy/llm-council) resuelve el mismo núcleo —respuestas múltiples, revisión anónima y síntesis de un chairman— y permite diversidad real de proveedores mediante OpenRouter. Se observó `master` en [`92e1fccb1bdcf1bab7221aa9ed90f9dc72529131`](https://github.com/karpathy/llm-council/commit/92e1fccb1bdcf1bab7221aa9ed90f9dc72529131), versión de paquete [`0.1.0`](https://github.com/karpathy/llm-council/blob/92e1fccb1bdcf1bab7221aa9ed90f9dc72529131/pyproject.toml).

| Aspecto | Evidencia actual y consecuencia |
|---|---|
| Mantenimiento | El autor declara que no lo soportará ni pretende mejorarlo; el repositorio tiene cinco commits. Es referencia, no componente mantenido. |
| Licencia | No hay archivo de licencia en la revisión observada y el [pedido de licencia](https://github.com/karpathy/llm-council/issues/233) sigue abierto. Sin licencia explícita no se debe copiar ni redistribuir su código. |
| Privacidad | Cada entrada sale por OpenRouter hacia los proveedores elegidos; OpenRouter no entrena con los datos, pero advierte que las prácticas del proveedor varían. La [política oficial](https://openrouter.ai/privacy/) exige elegir proveedores/rutas compatibles; no equivale al cierre local de referencias. |
| Costo total | Requiere Python/uv, Node/npm, backend, frontend, clave y créditos de OpenRouter. La [tarifa oficial](https://openrouter.ai/pricing/) cobra tokens al precio de cada modelo y una comisión al comprar créditos en planes pagos; además agrega operación y mantenimiento. |
| Salida | Interfaz web con opiniones, ranking y respuesta final; persiste conversaciones como JSON. No produce el reporte gobernado con revisión documental, autoridad, lecturas y límites que exige el caso VCX. |

No es un reemplazo de menor costo total para este caso. Sí demuestra que la diversidad real es técnicamente posible, pero adoptarlo introduciría red, datos a terceros, dependencias, gasto variable y un formato de salida menos trazable. No se agregó ni ejecutó.

## Mapa de mejora justificable

Los aumentos son techos por defecto y no son aditivos: varias propuestas pueden mejorar la misma dimensión de la rúbrica. Ningún aumento se concede hasta obtener la evidencia indicada.

| Defecto observado | Cambio propuesto | Evidencia necesaria | Aumento máximo justificable |
|---|---|---|---:|
| La corrida secundaria no fija la revisión de Brix | Campo obligatorio de procedencia de la skill, proporcionado o verificado por el host | Dos reportes cuyo SHA y árbol coincidan con la fuente ejecutada | +0,3 |
| Mitigaciones posteriores a `b9bb57f` no verificadas | Reproducir fixtures de contexto, autoidentificación y límites sobre un SHA fijado | Resultados que demuestren conteo, recorte y declaración sin reintento ni pérdida | +0,3 |
| Una cancelación pierde continuidad y no hay resume | Checkpoints por asiento e identidad de corrida | Fallo inducido a mitad de fase, reanudación sin duplicados y reporte completo íntegro | +0,4 |
| No hubo diversidad independiente dentro de una corrida | Binding verificable de al menos dos familias o declaración estricta de no diversidad | Identidad observada de modelos y proveedores, con `decorrelated` coherente | +0,7 |
| Un solo asiento verifica hechos | Verificación separada de la síntesis, con fuentes cerradas | Fixture con afirmaciones sustentadas y falsas; precisión y trazabilidad predefinidas | +0,3 |
| Tokens, dinero y atención incompletos | Telemetría del host, no inferida por la skill | Tres corridas con tiempo, tokens, costo monetario y minutos de operador | +0,4 |
| El valor incremental de 11 asientos es desconocido | Comparación pareada contra una revisión independiente | Hallazgos únicos, válidos y decisionales, adjudicados a ciegas, con costo total | +0,8 |
| La documentación afirma “sin uso medido” | Actualizar procedencia con los usos reconstruidos | Enlaces estables a revisión, reporte, consumo y consecuencia | +0,1 |

## Único experimento propuesto — no ejecutado

**Pregunta:** ¿el consejo de 11 asientos encuentra al menos un defecto válido y capaz de cambiar una decisión que una sola revisión independiente no encuentra, a un costo aceptable?

**Diseño.** Sobre un próximo documento material y todavía no revisado, fijar documento, SHA, pregunta, referencias y skill. Ejecutar en sombra dos brazos: A, una revisión independiente; B, el consejo actual de 11 asientos. Un humano que no vea qué brazo originó cada hallazgo adjudica validez, novedad y capacidad de cambiar una decisión. No se modifica el documento hasta cerrar la adjudicación.

**Baseline.** Nota 6,6/10; consejo histórico de 11 invocaciones y 158.856 tokens de salida / 1.906.774 de entrada; no existe baseline canónica de una sola revisión ni de minutos humanos.

**Métrica primaria.** Cantidad de defectos válidos, únicos del consejo y capaces de cambiar una decisión. Secundarias: falsos positivos, alcance no autorizado, parcialidad, tokens, dinero, latencia y minutos de operador por brazo.

**Presupuesto.** Máximo 12 invocaciones —1 control + 11 consejo—, sin reintentos, una hora de ejecución y 30 minutos de adjudicación humana; cero dependencias nuevas y cero gasto incremental no autorizado. Si el host no expone consumo o no puede mantener el presupuesto, el experimento no empieza.

**Rollback.** Ambos reportes viven en un destino temporal autorizado; no cambian productos, decisiones ni documentos. Al cerrar, se conservan solo las métricas y el dictamen acordados o se eliminan los artefactos temporales según la autorización de la corrida.

**Criterio de descarte.** Descartar una ampliación o mejora del consejo si produce cero hallazgos válidos y decisionales exclusivos, si viola referencias, si termina parcial, o si la adjudicación requiere más del doble de atención que el control sin un hallazgo decisional adicional. Un resultado favorable autoriza como máximo una propuesta de implementación; no autoriza cambiar Brix ni adoptar la capacidad.

## Hipótesis y proyecciones

- **Hipótesis:** la rotación y las perspectivas aportan cobertura aun dentro de una familia. La evidencia de dos consecuencias es compatible con ella, pero no la aísla de una buena revisión individual.
- **Hipótesis:** fijar procedencia y telemetría en el host cerraría más riesgo con menos complejidad que incorporar lógica específica de VCX en la skill.
- **Proyección condicionada:** si el experimento produce al menos un hallazgo decisional exclusivo y cumple presupuesto, la nota podría aumentar hasta 0,8 por utilidad incremental; los demás aumentos requieren sus propias pruebas.

## Decisiones humanas pendientes

1. Mantener la excepción actual y el uso solo por autorización explícita.
2. Aprobar o rechazar el experimento pareado propuesto.
3. Solo tras su resultado, decidir entre no intervenir, abrir una propuesta acotada para Brix o mejorar únicamente el host/adaptador.

## Recomendación

**Mantener sin cambios y no ampliar por ahora.** La utilidad observada justifica conservar la capacidad; el costo alto, la falta de comparación y la falsa apariencia de diversidad impiden recomendar mejoras o uso general. El siguiente paso para aprobación humana es decidir si autoriza el único experimento pareado. Sin esa autorización, la opción de menor costo es una revisión independiente única y el consejo queda reservado para casos excepcionales.
