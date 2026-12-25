# Auditoría de diseño (egm-design, Mode: REVIEW)

Alcance activo: `pilot/input/design.md` (archivo completo). Estándar: `feature-spec-standard.md`. Sin contexto de solo lectura: los documentos enlazados no estaban disponibles, así que no se verificaron las afirmaciones que dependen de ellos.

Resultado: la spec no cumple todavía el estándar. 3 Blocker, 17 Major, 3 Nit.

## Estándar y problema (documento completo, §1, §2)

**F1 · §documento completo (estándar: Risks & Mitigations)**
- Severidad: Blocker
- Alcance: `design.md` (líneas 1-117, documento completo). Subsistema: gobierno de la regla.
- Hallazgo y recomendación: no hay sección de riesgos y mitigaciones. Los únicos riesgos declarados aparecen como descuentos de la nota (línea 98), sin mitigación. No se tratan disparadores no detectados, evaluaciones sin terminar, autoaprobación, exposición de información sensible ni carga de evaluación. Agregar una sección con cada modo de falla, su mitigación o su aceptación explícita.

**F2 · §1-§2 (Goals & Non-Goals)**
- Severidad: Nit
- Alcance: `design.md` (líneas 7-21, §1 y §2). Subsistema: definición del alcance.
- Hallazgo y recomendación: hay problema y "fuera de alcance", pero no objetivos ni resultado esperado. Tampoco se muestra un caso en que la falta del procedimiento haya causado daño o una decisión tardía; la única evidencia es la ausencia de texto (línea 9). Declarar objetivos observables y, si existe, un caso concreto; si no existe, decir que la regla es preventiva.

## Disparadores (§3.1)

**F3 · §3.1**
- Severidad: Blocker
- Alcance: `design.md` (líneas 27-39, §3.1). Subsistema: detección de disparadores.
- Hallazgo y recomendación: el problema declarado es que nada conecta un cambio de supuestos con una evaluación (línea 9), y la regla no dice quién observa los supuestos, con qué señal ni cuándo. Un fin de soporte, un cambio de licencia o una carga fuera de rango solo disparan si alguien los nota por casualidad; la brecha sigue abierta. Definir un responsable de detección y al menos un punto de control barato ya existente (revisión de dependencias, cierre de incidente, actualización de FinOps, cambio de contrato), o registrar explícitamente que la detección queda sin resolver y que el riesgo se acepta.

**F4 · §3.1 (supuestos no declarados)**
- Severidad: Blocker
- Alcance: `design.md` (líneas 27 y 41, §3.1). Subsistema: modelo de arquitectura vigente.
- Hallazgo y recomendación: el disparador principal exige que deje de cumplirse un supuesto "declarado", pero los proyectos existentes no declaran supuestos (línea 98) y se documentan recién en la primera reconsideración, "a partir del disparador". Es circular: sin supuesto declarado esa clase no puede activarse. Además, nada obliga a declarar supuestos en ADR nuevos ni al graduar, así que el defecto no se corrige hacia adelante. Exigir supuestos verificables (con umbral) en todo ADR de arquitectura nuevo y al graduar, y para los heredados definir como disparador también un supuesto implícito demostrado con evidencia.

**F5 · §3.1 y §6 (definición y clases)**
- Severidad: Major
- Alcance: `design.md` (líneas 27, 29-35 y 110). Subsistema: clasificación de disparadores.
- Hallazgo y recomendación: la línea 27 define dos causas (supuesto refutado o cambio de frontera), pero la tabla agrega Riesgo, Incidente y Pedido, que pueden no ser ninguna de las dos. La línea 110 remite a "la clase genérica de §3.1", que no existe como clase en la tabla. No queda claro si la tabla amplía la definición o la ejemplifica. Separar la condición normativa de los ejemplos y nombrar la cláusula residual.

**F6 · §3.1 (Pedido frente a preferencia)**
- Severidad: Major
- Alcance: `design.md` (líneas 35 y 39). Subsistema: admisión de disparadores.
- Hallazgo y recomendación: "El PO lo solicita con un motivo" convierte cualquier preferencia o novedad en disparador válido si la pide el PO, contra la línea 39. Exigir que el motivo señale un supuesto, frontera o riesgo, o declarar que el pedido del PO es una excepción deliberada.

**F7 · §3.1 (umbrales y triaje)**
- Severidad: Major
- Alcance: `design.md` (líneas 27, 37 y 39). Subsistema: triaje.
- Hallazgo y recomendación: "evidencia", "desviación aislada" y "afecta la viabilidad" no tienen umbral ni decisor, y un disparador descartado no deja rastro. Una deriva gradual de costo o carga puede descartarse siempre como aislada. Indicar quién decide si hay disparador y registrar el descarte en una línea con su motivo.

**F8 · §3.1 y §3.4 (incidentes y urgencias)**
- Severidad: Major
- Alcance: `design.md` (líneas 33-34 y 64-75). Subsistema: respuesta a incidentes y seguridad.
- Hallazgo y recomendación: no hay plazo ni vía para casos urgentes, como un incidente arquitectónico o una vulnerabilidad en un servicio retirado. No se sabe si la mitigación puede ejecutarse antes del registro ni quién la autoriza si el PO no está. Definir plazo por severidad y permitir mitigación de emergencia con registro posterior, sin ampliar la autoridad de los agentes.

## Registro (§3.2, §3.3)

**F9 · §3.2 (resultados y criterios)**
- Severidad: Major
- Alcance: `design.md` (líneas 47-55). Subsistema: evaluación.
- Hallazgo y recomendación: solo hay tres resultados y no hay criterio para elegir entre ellos. La fila admite "lo que no pudo verificarse", pero obliga a concluir, así que una evaluación con evidencia insuficiente puede terminar como "sigue adecuada". Agregar "no concluyente" (con prueba pendiente, fecha y responsable) y criterios mínimos para cada resultado.

**F10 · §3.2 (ciclo de vida del registro)**
- Severidad: Major
- Alcance: `design.md` (líneas 45-55). Subsistema: estado y trazabilidad.
- Hallazgo y recomendación: el registro no tiene identificador ni estado. No se distingue una evaluación abierta, terminada, aprobada o rechazada por A, ni una con consecuencias ejecutadas; tampoco se tratan disparadores duplicados o simultáneos. "Autoridad" nombra quién autoriza, no si autorizó. Agregar identificador, estado, decisión de A con fecha y revisión, y regla de deduplicación.

**F11 · §3.2 (revisiones obligatorias y Brix)**
- Severidad: Major
- Alcance: `design.md` (líneas 52 y 72). Subsistema: dependencias de la evaluación.
- Hallazgo y recomendación: se exige la revisión del "modelo de referencia" y de FinOps, y se da por hecho que Brix aporta instrumentos. La spec no define el modelo de referencia ni demuestra que esos instrumentos existan para proyectos graduados. No hay comportamiento si faltan. Confirmar su existencia o permitir "no disponible" con motivo y sin bloquear la evaluación.

**F12 · §3.3 (ADR vigente)**
- Severidad: Major
- Alcance: `design.md` (líneas 59-62). Subsistema: persistencia documental.
- Hallazgo y recomendación: se presume que existe un único ADR de arquitectura vigente. El propio texto dice que en N1 no hay ADR y en N2 solo a veces (línea 14), y un proyecto puede tener varios o ninguno (línea 41). Definir dónde se escribe sin ADR, cómo se elige cuando hay varios y si el reemplazo parcial deja al anterior "sustituido".

**F13 · §3.3 (proporcionalidad del destino)**
- Severidad: Major
- Alcance: `design.md` (líneas 61-62). Subsistema: persistencia documental.
- Hallazgo y recomendación: "o es N3" es ambiguo: no queda claro si una evaluación N3 con resultado "sigue adecuada" va como entrada o como ADR nuevo, y el criterio 3 (línea 106) asume siempre entrada. Todo disparador de clase Riesgo es N3 (línea 33), por lo que el caso es frecuente. Reemplazar las dos viñetas por una tabla resultado x nivel x destino.

**F14 · §1 y §3 (niveles N1-N3)**
- Severidad: Major
- Alcance: `design.md` (líneas 14, 33 y 62). Subsistema: clasificación de riesgo.
- Hallazgo y recomendación: la línea 14 aclara que la proporcionalidad del precursor no es regla vigente en VCX, pero la propuesta usa N3 para disparar y para decidir el destino del registro. La regla depende de una definición no adoptada. Definir N3 en la spec o declarar la conciliación (VCX-D011) como precondición de la ratificación.

## Evaluación y autoridad (§3.4)

**F15 · §3.4 (independencia del evaluador)**
- Severidad: Major
- Alcance: `design.md` (línea 75). Subsistema: control de revisión.
- Hallazgo y recomendación: una de las condiciones depende del resultado ("sigue adecuada"), que se conoce después de elegir evaluador. "Se ajusta" con un cambio mínimo evita la independencia, y un requisito nuevo de seguridad (línea 31) o un incidente no la exigen al inicio. Para agentes no se define qué significa ser el autor (otra sesión o el mismo modelo). Decidir la independencia por la materia del disparador (seguridad, datos, permisos), antes de evaluar.

**F16 · §3.4 (RACI)**
- Severidad: Major
- Alcance: `design.md` (líneas 68-73). Subsistema: autoridad.
- Hallazgo y recomendación: R es el equipo del proyecto y A es su PO, que pueden ser la misma persona. La A cambia según el resultado, sin decir quién determina que afecta presupuesto u otros proyectos ni si el PO conserva la A o se duplica; el responsable del portfolio figura además como I. Nombrar una sola A por caso, el criterio de escalada y qué pasa si A no responde.

**F17 · §3 (costo y esfuerzo)**
- Severidad: Major
- Alcance: `design.md` (líneas 57-75). Subsistema: economía operativa.
- Hallazgo y recomendación: se gradúa el formato del registro, no la profundidad de la evaluación, y no hay estimación de atención humana ni consumo de agentes, aunque el calendario se rechaza por costo (línea 92). Definir un tiempo o presupuesto máximo por defecto según riesgo y quién autoriza ampliarlo.

## Transición (§4)

**F18 · §4 (proyectos con destino bloqueado)**
- Severidad: Major
- Alcance: `design.md` (líneas 84-85). Subsistema: integración con el precursor.
- Hallazgo y recomendación: la reconsideración "se prepara como propuesta" sin lugar asignado (la raíz está prohibida), sin plazo y sin responsable de trasladarla; puede perderse. Fijar un almacén privado provisional, el estado del registro y el disparador del traslado.

**F19 · §4 y §3.2 (información sensible)**
- Severidad: Major
- Alcance: `design.md` (líneas 49-52 y 83-85). Subsistema: seguridad y privacidad.
- Hallazgo y recomendación: el único control es no escribir en la raíz pública. Los registros y borradores pueden contener vulnerabilidades no corregidas o detalles de incidentes, y los ejemplos sintéticos o reglas futuras en la raíz podrían arrastrarlos. Prohibir secretos y detalles explotables en el registro, y definir dónde va la evidencia sensible.

**F20 · §4 (sin retroactividad)**
- Severidad: Nit
- Alcance: `design.md` (línea 86). Subsistema: transición.
- Hallazgo y recomendación: "desde el primer disparador posterior" deja fuera condiciones ya conocidas que sigan vigentes al ratificar, por ejemplo un fin de soporte ya anunciado. Aclarar que no hay barrido retroactivo, pero que una condición vigente conocida sí puede disparar.

## Alternativas (§5)

**F21 · §5**
- Severidad: Major
- Alcance: `design.md` (líneas 88-98). Subsistema: decisión de diseño.
- Hallazgo y recomendación: faltan alternativas viables y obvias: solo exigir supuestos con umbral en los ADR; fecha o condición de revisión por ADR; híbrido de eventos con control en hitos existentes; no intervenir. El calendario se rechaza con "no hay hoy una necesidad" sin comparar su capacidad de detección, que es el punto débil de la opción por eventos (F3). La recomendada no declara sus costos en la tabla, y los rechazos [H] de las herramientas no dan revisión consultada. Agregar esas opciones y comparar detección, costo y complejidad.

## Verificación (§6)

**F22 · §6**
- Severidad: Major
- Alcance: `design.md` (líneas 102-110). Subsistema: criterios de aceptación.
- Hallazgo y recomendación: un solo caso sintético no puede producir a la vez "sigue adecuada" (criterio 3) y reemplazo (criterio 4). Faltan pruebas negativas: preferencia que no dispara, independencia del evaluador, evidencia insuficiente, proyecto sin ADR y disparador no detectado. No hay criterio para saber después de ratificar si la regla funciona. Definir una matriz mínima de casos con resultado esperado y una condición de revisión o retiro de la regla.

## Legibilidad (documento completo)

**F23 · §documento completo (lector nuevo)**
- Severidad: Nit
- Alcance: `design.md` (líneas 1-117). Subsistema: documentación.
- Hallazgo y recomendación: "grupo A", "clon de autoría", "excepción como VCX-D027", N1-N3 y "ADR 0008 de Brix" no se explican en el texto. Con los enlaces no disponibles, un lector nuevo no puede aplicar la regla. Agregar una definición de una línea para los términos de los que depende.
