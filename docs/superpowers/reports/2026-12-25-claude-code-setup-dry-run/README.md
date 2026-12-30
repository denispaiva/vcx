# `claude-code-setup`: evaluación en seco y prueba comparativa

Fecha: 2026-12-25. Estado: **evidencia de evaluación en seco**. No es una admisión ni registra una decisión humana. No se instaló el plugin. Operador: Claude Code (`claude-opus-5-6`), a pedido del usuario.

Revisión evaluada: `anthropics/claude-plugins-official@c9308d8`, carpeta `plugins/claude-code-setup` (versión declarada 1.0.1, Apache-2.0). Contiene una skill, `claude-automation-recommender`.

## Resultados del motor

Política `ce6e1a31…`, Brix `591c25f`.

| Uso evaluado | Archivos | Score | Encaje | Riesgo | Confianza | Recomendación base |
|---|---|---|---|---|---|---|
| Herramienta general para VCX | `claude-code-setup.*` | 61,0 | 39,0 | high | high (95) | advance_with_reservations |
| Recomendador dentro de Brix | `claude-code-setup-brix-role.*` | 63,3 | 50,3 | high | high (97) | advance_with_reservations |

El sufijo `-brix-role` separa los dos usos de la misma candidata; no es otra herramienta. El riesgo `high` viene de `networkAccess`: la skill invita a buscar en la web.

**Límites.** `community` (79,1) mide el repositorio entero, no el plugin. Sin ese factor, el cálculo a mano da cerca de 56,5 y 59,3, ambos bajo el umbral de 60. Los puntajes de rúbrica los asignó el mismo agente que reunió la evidencia.

## Defectos comprobados

- `claude mcp add context7`, literal en la skill, falla en Claude Code 2.1.358 por falta de `commandOrUrl`. `--mcp-debug` no figura en la ayuda de esa versión.
- Recomienda `anthropic-agent-skills` y `mcp-builder`; ninguno figura como plugin entre los 316 de la copia local del marketplace oficial.
- La detección mira solo la raíz del proyecto.

## Prueba comparativa sobre Teyst

Dos subagentes `sonnet`, solo lectura, sin web, sobre un checkout local desactualizado de `solera/teyst`. Una corrida por brazo.

| | Con la skill | Pedido corto |
|---|---|---|
| Ideas en común | Prettier al editar, context7, revisor de seguridad, `typescript-lsp` | Las mismas |
| Aporte distintivo | Bloquear edición de `.env` y lockfiles | Bloquear comandos que las reglas del proyecto ya prohíben |
| Configuración de hooks | La skill no la trae; la escribió el agente | La escribió el agente |
| Consumo informado | 135.200 tokens, 80 s | 124.217 tokens, 102 s |

El bloqueo por expresión regular del segundo brazo se probó con cinco cadenas: detecta `--force` y `--no-verify`, deja pasar `git commit -n` (la forma corta de `--no-verify`) y bloquea por error un mensaje de commit que cite la regla. No sirve sin ajustes.

**Límites.** Una corrida por brazo, comparada sin ocultar el origen por el agente que coordinó la prueba. El brazo sin skill vio el plugin al leer el marketplace local. Es un indicio, no una demostración.

### Pedido corto usado

> Revisá el proyecto y recomendá skills, conectores (servidores MCP), hooks, subagentes y plugins que le sirvan a quien lo desarrolla con agentes de código. Hasta 2 por categoría; omití las categorías que no aporten. Leé primero las instrucciones del proyecto (AGENTS.md, CLAUDE.md) y mirá qué automatización ya existe, para no duplicarla ni contradecir sus reglas.
>
> Límites: solo lectura; no edites, instales ni ejecutes scripts del proyecto. No abras el contenido de archivos .env* ni credenciales (podés constatar que existen). No uses la web ni otros servicios externos. Ignorá .claude/worktrees y node_modules.
>
> Devolvé el informe en español. Para cada recomendación incluí la evidencia concreta del proyecto (archivo o línea), el beneficio, el riesgo o costo, y el comando o configuración exacta, marcando lo que no pudiste comprobar. Al final, en tres líneas: qué descartaste por estar ya cubierto o contradecir reglas, y qué archivos leíste.

## Consecuencia

Dio origen al [diseño de `brix-tool-scout`](../../specs/2026-12-25-brix-tool-scout-design.md). Las corridas en seco no cambiaron `docs/tooling/`.
