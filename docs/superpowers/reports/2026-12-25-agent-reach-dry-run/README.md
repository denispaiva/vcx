# `agent-reach`: evaluación en seco

Fecha: 2026-12-25. Estado: **evidencia de evaluación en seco**. La evaluación no es una admisión; la decisión del usuario está al final. No se instaló ni se ejecutó. Operador: Claude Code (`claude-opus-5-6`), a pedido del usuario.

Revisión leída: [`Panniantong/Agent-Reach@af15a76`](https://github.com/Panniantong/Agent-Reach/tree/af15a76c4a1debb6246e5d99cef1af0535bd56e3) (1.6.3, MIT).

## Resultados del motor

| Uso evaluado | Score | Sin comunidad (a mano) | Encaje | Riesgo | Confianza | Recomendación base |
|---|---|---|---|---|---|---|
| Completo, con canales de login (`agent-reach`) | 68,3 | 64,3 | 47,3 | high | high (94) | advance_with_reservations |
| Solo canales públicos (`agent-reach-public-only`) | 69,5 | 65,8 | 43,7 | high | high (94) | advance_with_reservations |

El sufijo separa dos usos de la misma candidata. El score mide sobre todo la salud del proyecto; el encaje es bajo en ambos. Los puntajes de rúbrica los asignó el mismo agente que reunió la evidencia.

## Hallazgos en el código

- Los canales con navegador prefieren CloakBrowser (`agent_reach/runtime/tools.py`, `browser.py`), que se describe en PyPI como «Stealth Chromium that passes every bot detection test». La documentación de Agent-Reach leída lo nombra sin explicar ese propósito.
- En el primer uso de un sitio, si Chrome está conectado a la extensión de OpenCLI, copia las cookies de ese sitio al navegador propio, sin una confirmación en el código leído (`runtime/session_reuse.py`). No copia otros sitios ni lee contraseñas.
- La extensión de OpenCLI se descarga de la última release sin comprobar un hash (`runtime/browser.py`, `refresh_extension`).
- La lectura web pasa por Jina y la búsqueda por Exa (`channels/web.py`): esos servicios ven la URL o la consulta.
- YouTube usa `yt-dlp` directamente (`channels/youtube.py`).
- Issue 1136 (2026-12-21): un tercero dice tener posibles hallazgos de seguridad por informar en privado. El canal privado de GitHub ya figura habilitado; no se conoce el contenido.
- Issue 1069: Reddit responde 403 aun con login, en Windows y 1.6.1. No se reprodujo.
- El reporte 802 («malware») se cerró como falso positivo; en el código leído no aparece `shell=True`.

## Decisión del usuario

2026-12-25: **descartarla** (`rejected`), sobre la revisión `af15a76`. Motivo: poco valor agregado frente a lo ya disponible, y riesgo para las cuentas en los canales con login. Reconsiderar solo ante una necesidad recurrente de leer Reddit o X, con una cuenta separada.

Registrada con el motor en [`agent-reach.evaluation.json`](../../../tooling/evaluations/agent-reach.evaluation.json) y en [VCX-D093](../../../decisions/README.md).
