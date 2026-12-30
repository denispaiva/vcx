# `egm-review` contra un pedido corto: prueba comparativa

Fecha: 2026-12-25. Operador: Claude Code (`claude-opus-5-6`); revisores `sonnet`. Regla aprobada por el usuario antes de correr: si `egm-review` no supera al pedido corto, se descarta.

**Caso.** Primera versión del diseño VCX-D040 (`fcc3bce`, 1.575 palabras), corregida después en `698fba2`. La [clave](clave.md) reúne nueve defectos corregidos y se fijó antes de correr (SHA-256 `9c5ebfba…`).

**Brazos.** `egm-review`, etapas 5 a 8, con siete revisores despachados directamente según sus personas y estándares (`google/elephant-goldfish-model@b60338c`). Pedido corto: un subagente sin contexto, dos corridas. Todos leyeron solo el diseño y, en EGM, su persona y su estándar. Un evaluador ciego (`claude-opus-5-6`) comparó los informes anonimizados.

| | EGM | Corto 1 | Corto 2 | Unión de los dos cortos |
|---|---|---|---|---|
| Defectos de la clave: detectado / parcial / no | 4 / 2 / 3 | 2 / 2 / 5 | 4 / 2 / 3 | 6 / 1 / 2 |
| Útiles fuera de la clave | 17 | 8 | 7 | sin agrupar |
| Menores | 19 | 2 | 2 | sin agrupar |
| Incorrectos | 0 | 0 | 0 | 0 |
| Hallazgos listados | 93 | 13 | 15 | 28 |
| Tokens | 589.686 | 82.195 | 82.706 | 164.901 |

Detectados: EGM K2, K4, K8, K9; corto 1 K4, K6; corto 2 K1, K2, K3, K8. Nadie detectó K5.

**Conclusión.** EGM igualó a la mejor corrida corta en la clave y no la superó, con unas siete veces sus tokens. Encontró más problemas útiles fuera de la clave, junto con más hallazgos menores. Dos corridas cortas detectaron más defectos conocidos con el 28 % de los tokens. Resultado según la regla: **descartar**.

**Límites.** Un solo diseño, una corrida de EGM y dos cortas. La clave la preparó el mismo agente que diseñó la prueba. No se instaló el plugin: se siguieron sus archivos, sin las rondas repetidas de `egm-review-loop`, sin documentos enlazados y sin etapa 9, porque el diseño no trae plan de implementación. Las instrucciones del host podían estar presentes en todos los revisores. No se probaron `egm-draft`, `egm-brainstorm` ni `egm-drift-report`. Los tokens del evaluador no se incluyen.
