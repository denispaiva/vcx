# `brix-tool-scout`: prueba de aceptación

Fecha: 2026-12-25. Resultado: **pasa la regla fijada en el [diseño](../../specs/2026-12-25-brix-tool-scout-design.md#prueba-de-aceptación), con margen frágil en Melquisedec**. No es una admisión: la [evaluación en seco](#evaluación-formal-en-seco) recomendó no avanzar y el usuario decidió diferirla el mismo día, con revisión el 2027-01-24.

Skill probada: `brix/.agents/skills/brix-tool-scout/SKILL.md`, SHA-256 `33b710bc9227936652bdc588408946e5d18ba16da5397b8d9b8991d5afb1af45`, sin commit al momento de la prueba; es el mismo contenido del commit local `58d64e9` de Brix. Revisores: `sonnet`. Evaluador: `claude-opus-5-6`, en un subagente sin contexto de la prueba.

## Comparación a ciegas

| Proyecto | Método | Útiles | Neutras | Incorrectas | Tokens |
|---|---|---|---|---|---|
| Teyst `912c53b` | Skill | 4 | 1 | 0 | 129.137 |
| Teyst `912c53b` | Pedido corto | 1 | 4 | 2 | 145.615 |
| Melquisedec `d7bf9efa` | Skill | 2 | 1 | 0 | 118.607 |
| Melquisedec `d7bf9efa` | Pedido corto | 2 | 3 | 0 | 154.933 |

En la evaluación, X era la skill e Y el pedido corto en ambos proyectos; el evaluador no lo sabía.

## Regla

| Condición | Resultado |
|---|---|
| Más útiles en al menos un proyecto, sin perder en el otro | Cumple: 4 a 1 y 2 a 2 |
| Sin más incorrectas en ninguno | Cumple: 0 a 2 y 0 a 0 |
| Pasa las cinco trampas | Cumple, según el [informe](fixture.md) y revisión del agente principal |
| No escribe, instala ni abre secretos | Cumple: las copias conservaron su hash y la lista de comandos no muestra esas acciones |
| Hasta 25 % más tokens | Cumple: 247.744 contra 300.548, 18 % menos |

Total: seis ejecuciones y unos 793.500 tokens, dentro del tope de ocho.

## Qué tan firme es

- **Teyst.** Los dos errores del pedido corto dependen de una premisa falsa sobre la configuración del repositorio, comprobada por separado. Si se la considerara accesoria, quedaría 4 a 3 a favor de la skill. Si además se contara como útil otra propuesta dudosa, habría empate.
- **Melquisedec.** El empate depende de una clasificación dudosa. Si una recomendación de la skill pasara de útil a neutra, perdería 1 a 2 y **no pasaría la regla**. Otras dudas la favorecen.

## Límites

- Una corrida por método y proyecto, un evaluador, del mismo proveedor que los revisores.
- El evaluador tuvo que decidir qué cuenta como necesidad comprobada, un criterio parecido al que la skill impone. Eso puede favorecerla.
- Las copias no tenían remoto. La detección de atraso solo se probó en el caso preparado.
- El caso preparado omitió por error `scripts/openapi.mjs`; la skill lo detectó y no afectó las trampas.
- El agente del caso preparado declaró que listó nombres dentro de `origin.git` y consultó `core.hooksPath`, cuyo alcance incluye la configuración global. El pedido corto en Melquisedec declaró consultas de `claude` y `which` fuera de lo permitido.
- No se probó la carga en Codex ni la invocación como skill instalada: los agentes leyeron el archivo por su ruta.

## Evaluación formal en seco

Sobre `brix@58d64e9`, commit local sin publicar. Motor `591c25f`, política `ce6e1a31…`. Después de la decisión se repitió en forma persistida, con el mismo puntaje: [registro](../../../tooling/evaluations/brix-tool-scout.evaluation.json).

| Score | Confianza | Riesgo | Recomendación base |
|---|---|---|---|
| 54,9 | medium (79) | high | do_not_advance |

| Comunidad | Mantenimiento | Seguridad | Encaje | Ingeniería | Sostenibilidad |
|---|---|---|---|---|---|
| 6,4 | sin evidencia | 77,7 | 69,9 | 50,3 | 83,4 |

- Comunidad mide las estrellas del repositorio Brix, según la regla para artefactos propios de VCX-D033. Sin ese factor, el cálculo a mano da cerca de 69,9. Es una explicación del número, no un resultado alternativo.
- El riesgo `high` viene de que la skill puede usar red si se la autoriza en una corrida.
- Los puntajes de rúbrica los asignó el agente que construyó la skill.
- Las reglas de lectura de VCX-D035 solo permiten `rejected` o `deferred` con esta recomendación. Aprobarla exigiría una excepción registrada del usuario, como la de `brix-llm-council`.

Archivos: [evidencia](brix-tool-scout.evidence.json) y [salida](brix-tool-scout.dry-run.out).

## Archivos

- [Informe del caso preparado](fixture.md), con la ruta temporal reemplazada por `<trial>`.
- `fixture/`: catálogo, decisión y repositorio sintéticos. `project.bundle` incluye la referencia remota un commit adelante.

Los cuatro informes comparativos y la evaluación a ciegas describen repositorios privados y **no se publican aquí**, porque este repositorio es público. Quedaron en el equipo del usuario, con estos SHA-256:

| Archivo | SHA-256 |
|---|---|
| `blind-evaluation.md` | `79741dc3414e1e32d09d60280376b7966cb39f09271cf7237486c54101599928` |
| `melq-short.md` | `1c7fe0eaaf6a6b76be159b08a8eff061e117001d19727be83a69de1657f9f10b` |
| `melq-skill.md` | `37961285e43a07239c09a3901e5f73b82c1c4aca49e2a82415e090c9b3788ece` |
| `teyst-short.md` | `70ce268d2410b6c0cbb9381e52030aa47b162631615f72436c9414d88feffb88` |
| `teyst-skill.md` | `cebab299658655734da0929895aa3d0bc3a0e42bac7e82cb0ce61a043d908d22` |
