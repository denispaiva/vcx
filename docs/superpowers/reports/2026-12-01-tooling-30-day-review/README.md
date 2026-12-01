# Revisión a 30 días de cuatro herramientas aprobadas con excepción

Fecha: 2026-12-01. Revisión del `reviewAt` 2026-12-02 de `brainstorming`, `writing-plans`, `brix-llm-council` y `eas-build-submit`, todas `approved_with_exception` según VCX-D035. La decidió Denis Paiva en el chat de Claude Code («Sí, registralas»), ante la propuesta de alinear las cuatro a su `expiresAt` con esta evidencia.

## Uso real desde la aprobación (2026-11-02 al 2026-12-01)

Medido con [`measure-usage.py`](measure-usage.py), en solo lectura sobre los transcripts locales de Claude Code (`~/.claude/projects/`) y las sesiones de Codex (`~/.codex/sessions/`). Cuenta sesiones con un uso efectivo:

- **Claude Code:** llamadas a la herramienta `Skill` con esa skill, o comandos Bash que ejecutan `eas`.
- **Codex:** llamadas a herramientas que abren el `SKILL.md`.

Una primera medición por texto contó 10, 30 y 26 sesiones, pero eran menciones en listados de skills y en búsquedas, no usos.

| Herramienta | Claude Code | Codex | Nota |
|---|---:|---:|---|
| `brainstorming` | 0 | 1 | |
| `writing-plans` | 0 | 0 | |
| `brix-llm-council` | 1 | 0 | Cada corrida sigue requiriendo autorización |
| `eas-cli` | 0 | 0 | El script marca 5 sesiones de Claude Code: son búsquedas o lecturas cuyo texto contiene `eas build` o `eas submit` dentro de un patrón con `\|`. Las 5 se revisaron a mano y ninguna ejecuta `eas` |

Límite: solo se cuentan sesiones en esta Mac. Un uso en otra máquina o en la nube no aparece.

## Hallazgos por herramienta

- **`brainstorming`.** La reserva de la aprobación pedía usar el companion visual con `SUPERPOWERS_DISABLE_TELEMETRY=1`, pero la variable no está definida en el entorno, en `~/.zshrc`, en `~/.zprofile` ni en `~/.codex/config.toml`. El script del companion (`skills/brainstorming/scripts/server.cjs`) sigue cargando el logo de `primeradiant.com` si no está la variable. La copia de Codex (`~/.codex/.tmp/plugins/plugins/superpowers`) declara la versión 6.3.0, mientras que la evaluación es sobre 7.0.1: falta confirmar cuál carga cada agente.
- **`writing-plans`.** Sin uso en el período.
- **`brix-llm-council`.** Los pedidos CR-1 a CR-4 del [plan de revisión](../../plans/2026-11-01-council-review-backlog-plan.md) siguen pendientes: corrida de verificación, verificador del reporte, versionado y medición de adopción. Sin ellos, CR-5 (reevaluar y decidir) no tiene con qué cambiar el resultado de 58,0.
- **`eas-build-submit`.** Ningún build de EAS. El candidato Android de Teyst se armó con Gradle local y se subió a Play a mano. `eas-cli` no está instalado globalmente en esta Mac. Las condiciones 1 a 4 no se pusieron a prueba.

## Decisión

| Herramienta | Decisión | `reviewAt` |
|---|---|---|
| `brainstorming` | Se conserva la excepción. Ajuste pendiente del Owner: definir `SUPERPOWERS_DISABLE_TELEMETRY=1` en su perfil y confirmar la versión que carga | 2027-01-31 (vencimiento) |
| `writing-plans` | No se renueva. Si llega al vencimiento sin uso, la admisión caduca | 2027-01-31 (vencimiento) |
| `brix-llm-council` | Se conserva la excepción con autorización por corrida. CR-5 queda para el vencimiento | 2027-01-31 (vencimiento) |
| `eas-build-submit` | Se conservan las condiciones. Se revisa con el primer build de EAS o al vencimiento, lo que ocurra primero | 2027-01-31, o antes con el primer build |

La decisión queda en `humanDecision` de cada [evaluación](../../../tooling/evaluations/), con la nota al final de `rationale` y el `reviewAt` nuevo. No se recalculó ningún puntaje ni se volvió a correr `brix tool score`.
