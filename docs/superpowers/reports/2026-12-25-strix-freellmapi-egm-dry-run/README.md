# `strix`, `freellmapi` y `elephant-goldfish-model`: evaluación en seco

Fecha: 2026-12-25. Estado: **evidencia de evaluación en seco**; las decisiones están al final. No se instaló ni se ejecutó ninguna. Operador: Claude Code (`claude-opus-5-6`), a pedido del usuario.

| Candidata | Revisión leída | Score | Encaje | Riesgo | Recomendación base | Recomendación del agente |
|---|---|---|---|---|---|---|
| `strix` (hardening) | `usestrix/strix@1435efc` (1.8.1, Apache-2.0) | 75,3 | 64,0 | critical | advance | Diferir, con condiciones |
| `freellmapi` | `tashfeenahmed/freellmapi@e7950f7` (0.16.86, MIT) | 66,5 | 28,7 | high | advance_with_reservations | Descartar |
| `elephant-goldfish-model` | `google/elephant-goldfish-model@b60338c` (0.2.0, Apache-2.0) | 76,1 | 64,8 | medium | advance | Piloto comparado, solo la revisión |

Confianza high (94) en las tres. Los puntajes de rúbrica los asignó el mismo agente que reunió la evidencia. La recomendación base no incorpora el nivel de riesgo.

## Strix

- Ejecuta ataques reales desde un contenedor Kali y valida con pruebas de concepto. Trae una guía de Firebase (`strix/skills/technologies/firebase.md`).
- Monta el código local **con escritura** (`docs/usage/cli.mdx`): usar una copia descartable.
- Agrega `NET_ADMIN` y `NET_RAW`, y abre acceso al host (`strix/runtime/docker_client.py`). La red solo se cambia si se configura.
- Requiere clave de API paga o modelo local. La vía con suscripción de ChatGPT no tiene soporte oficial de OpenAI, según `strix/config/codex.py`.
- `--max-budget` se controla después de cada respuesta y usa un costo estimado; sin él no hay límite.
- Telemetría activa por defecto; se apaga con `STRIX_TELEMETRY=0`.
- XBEN 100/104 es un benchmark publicado por el proyecto, medido en la v0.4.0, sobre retos tipo CTF.

Condiciones propuestas para un piloto: autorización de gasto con importe; emuladores locales de Teyst con datos ficticios, nunca `dev-teyst` ni `prod-teyst`; copia descartable del código sin secretos; telemetría apagada; tope por corrida; comparación con una revisión de código sobre la misma revisión.

## FreeLLMAPI

- Reúne cupos gratuitos de unos 87 proveedores. El README lo limita a experimentación personal, no producción.
- Su propia revisión de condiciones (mayo de 2026) marca Cohere como «evitar» y Gemini, NVIDIA y Z.ai con cautela; cubre 13 proveedores.
- Los prompts pueden ir a muchos terceros; en Kilo se registran para entrenamiento (`docs/en/providers/01-supported-platforms.md`).
- Con Claude Code, el nombre «Claude» es un alias: por defecto responde un modelo gratuito.

## Elephant-Goldfish Model

- Nueve skills y diez agentes en Markdown; sin hooks, sin telemetría propia. Pide Claude Code 2.1.271 o posterior; la instalada es 2.1.358.
- Se solapa con `brainstorming`, `writing-plans`, `spec-kit-*` y `brix-llm-council`. Lo distinto: prueba de comprensión sin contexto y `egm-drift-report`.
- En lo leído no apareció una medición de eficacia; el README muestra un caso propio con 11 hallazgos.

Piloto propuesto: un mismo diseño con defectos conocidos, `egm-review` contra un subagente sin contexto con un pedido corto. Se compara hallazgos útiles, falsos y tokens. Si no supera al pedido corto, se descarta.

## Costo estimado de un piloto de Strix (2026-12-25)

- Benchmark XBEN del proyecto: promedio de 668.000 tokens de entrada y 3,37 USD por reto. Con la tarifa de GLM-5.3 en OpenRouter (0,45 y 2 USD por millón), sin descuento por caché, unos 0,31 USD.
- Corrida grande del issue 1667, según la API de uso de OpenAI: 114,3 millones de entrada (111,4 en caché), 0,5 de salida y 864 pedidos. Unos 22 USD con GPT-6.1 Sol; hasta 52 USD con GLM-5.3 sin descuento por caché.
- Tope propuesto: 10 USD, escaneo rápido de las Functions, con límite en la clave de OpenRouter. El tope de Strix no basta (issues 1007 y 1951, abiertos).
- Modelo local: inviable en el equipo actual (Apple M4, 16 GB). Strix desaconseja modelos de menos de 30B para uso de herramientas.

## Decisiones del usuario

- 2026-12-25 · `freellmapi`: **descartar** (`rejected`), según la recomendación.
- 2026-12-25 · `elephant-goldfish-model`: piloto aprobado con regla de descarte. [Resultado](../2026-12-25-egm-review-trial/README.md): no superó al pedido corto; **descartada** (`rejected`).
- 2026-12-25 · `strix`: **diferir**. Primero, una revisión de código dentro de la suscripción; un piloto con gasto necesita autorización propia. Revisión el 2027-01-24, fecha propuesta por el agente.

Registradas con el motor en [`evaluations/`](../../../tooling/evaluations/) y en [VCX-D093](../../../decisions/README.md).
