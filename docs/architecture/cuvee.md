# Cuvée

Ficha de la capacidad de optimización de recursos de inteligencia artificial de VCX. Nombre visible aprobado por el Owner el 2026-12-15 ([VCX-D091](../decisions/README.md)); identificador técnico `ai-resource-optimization`.

**Misión.** Recomendar el recurso autorizado que mejor satisface una tarea con la capacidad incluida disponible, preservando aptitud, continuidad, privacidad, permisos, independencia de revisión y costo incremental de USD 0.

## Frontera y responsabilidades

Cuvée es una capacidad técnica reusable de Brix, no un producto, servicio central, agente permanente ni autoridad. Evoluciona el resolver de `model-resolution` con señales de capacidad y costo; no crea otro motor de selección.

| Pieza | Responsabilidad |
|---|---|
| Barenboim · Blends | Define cuándo consultar, los pisos de clase y riesgo, y cómo asignar o escalar. Conserva la decisión de orquestación. |
| Cuvée · Brix | Normaliza observaciones soportadas, filtra candidatos obligatorios y calcula una recomendación determinista y explicable. |
| Conductor | Expone agentes y modelos y ejecuta sesiones mediante sus interfaces soportadas; no se presume control sobre chats creados manualmente. |
| Crianza | Conserva resultados, correcciones y evidencia de calidad; muestras pequeñas no cambian políticas productivas. |
| Mirador | Presenta exportaciones versionadas; la vista no sustituye la fuente. |
| Cellar e instancia | Conserva configuración adoptada, decisiones, autorizaciones y evidencia de cada tarea. |

Los adaptadores que conocen una suscripción, un harness o una instancia pertenecen al consumidor correspondiente. Brix conserva puertos, contratos y lógica pura, sin descubrir credenciales, rutas privadas o instalaciones.

## Contrato objetivo

Una observación declara proveedor, modalidad de autenticación sin secreto, ventanas y límites conocidos, renovación, consumo, disponibilidad, procedencia, timestamp, frescura y confianza. Mantiene separados:

- capacidad incluida en una suscripción;
- tokens procesados y créditos;
- costo real facturado por uso y costo equivalente estimado;
- capacidad adicional paga.

Una ausencia no se completa por inferencia: `unknown` significa que la fuente no permite concluir, `unavailable` que la fuente soportada no está accesible y `stale` que la evidencia superó su vigencia. Porcentajes o tokens de proveedores distintos no se comparan sin una normalización explícita y comprobable.

Antes de puntuar, Cuvée excluye candidatos que no cumplen seguridad, privacidad, permisos, disponibilidad o costo. Entre los elegibles, la hipótesis inicial pondera capacidad restante 30 %, presión y renovación 20 %, aptitud 20 %, calidad histórica 15 %, continuidad 10 % y disponibilidad 5 %. Los pesos son configuración y deben validarse con simulaciones; no son evidencia de eficacia.

La respuesta identifica proveedor, agente, modelo, nivel de razonamiento, alternativas, motivo, confianza, evidencia, costo incremental previsto, impacto estimado en las ventanas, fallback y autorización requerida. Una recomendación no autoriza ejecución.

## Modalidades y activación

| Modo | Comportamiento | Estado autorizado |
|---|---|---|
| `observe` | Normaliza y exporta observaciones sin asignar trabajo | Implementación y prueba local autorizadas |
| `recommend` | Produce una recomendación sin efectos externos | Implementación y prueba local autorizadas |
| `auto` | Solicitaría una asignación mediante un adaptador autorizado | Solo contrato y pruebas de rechazo; debe quedar desactivado |

La activación de `auto` exige otra decisión del Owner sobre revisión exacta, alcance, permisos, recuperación y certificación. Integrar código no equivale a activar ninguna modalidad en una instancia.

## Integración y recuperación

El punto de entrada preferido es una consulta de Barenboim antes de crear o reutilizar una sesión. Si Conductor no permite interceptar un chat creado manualmente, el adaptador debe declarar la limitación y ofrecer un punto de entrada explícito; no puede afirmar balanceo automático.

Toda operación con efecto necesita identidad estable, revisión evaluada, preflight de sesión y checkout, registro durable antes del efecto, reconciliación de respuestas inciertas y deduplicación. `agent-coordination.v1` es el contrato de referencia de Brix para estos controles; no concede por sí mismo permisos de creación, envío, checkout o restauración.

El rollback de la primera etapa consiste en dejar de invocar Cuvée y volver a la regla consultiva de Barenboim vigente. Como `auto` permanece desactivado y el núcleo es puro, no hay sesiones ni asignaciones que deshacer por integrar la capacidad.

## Estado

El núcleo v1 está implementado y verificado en [Brix PR 13](https://github.com/denispaiva/brix/pull/13), revisión remota `82818b0a424d35c0e049792f1a3e680c11bd3b2a`, sin integrar. La revisión local equivalente fue `eac86e7763dcf795ce4bd6069b20f0828970f18f`; los SHA difieren porque la publicación se realizó mediante la interfaz soportada de GitHub ante la falta de permiso de escritura de la cuenta activa de `gh`. Se restauró en un segundo commit el modo ejecutable que esa publicación había normalizado y se comprobó que ambos árboles finales son `efe3c7aac959ce3df892e5d3294e579196b37987`.

Esta ficha registra la arquitectura acordada y la revisión evaluada; no declara telemetría disponible, integración activa ni eficacia productiva del balanceo. El [informe de cierre](../superpowers/reports/2026-12-15-cuvee-v1.md) clasifica cada parte como `IMPLEMENTED`, `VERIFIED`, `ACTIVE`, `PARTIAL`, `BLOCKED` o `NOT_AVAILABLE`, con evidencia.
