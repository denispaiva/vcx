# Revisión Zoom Out intermedia (Arquitecto escéptico)

Modo: REVIEW. Alcance: `design.md` completo (líneas 1-117). Antecedente: el informe `a-zoom-out.md`, sobre el mismo texto.

El objetivo y su motivo se entienden (§1), así que la revisión procede. No se pudo comprobar la alineación con la documentación raíz ni el contenido de los enlaces. El documento no propone código nuevo y la búsqueda de reutilización queda fuera del alcance permitido.

Resultado: 14 hallazgos vigentes. Sin bloqueantes, 9 Major y 5 Nit. Los hallazgos 1 a 9 vienen del informe anterior (ajustados donde se indica) y los 10 a 14 son nuevos. Se retira un hallazgo anterior.

## Hallazgos confirmados del informe anterior

### 1. [Major] §3.1 y §6: el criterio y la tabla de disparadores no coinciden
`design.md` (líneas 27-39 y 110).
La línea 27 fija dos condiciones: supuesto refutado o frontera cambiada. La tabla suma Riesgo, Incidente y Pedido, que no exigen ninguna de las dos. Un «Pedido del PO con un motivo» puede entrar con una preferencia, que la línea 39 excluye. §6 remite a una «clase genérica de §3.1» que no está nombrada como tal.
Más simple: las dos condiciones son el único criterio; incidentes, riesgos y pedidos son vías por las que llega la evidencia.

### 2. [Major] §3.1 y §3.4: la clase Riesgo obliga a reconsiderar aunque nada haya cambiado
`design.md` (líneas 33 y 75).
Toda decisión N3 que toque la arquitectura dispara los cinco elementos y un evaluador distinto del autor, aunque no refute ningún supuesto ni cambie una frontera. La regla pasa de «cuándo reconsiderar» a «todo cambio delicado».
Más simple: eliminar la clase o limitarla a decisiones N3 que además cumplan el criterio de la línea 27.

### 3. [Major] §1 y §3.1: no dice quién detecta el disparador ni cuándo
`design.md` (líneas 9 y 25-41).
El problema es que nada conecta un cambio de supuestos con una evaluación. La regla define qué cuenta, pero no quién lo mira. Sin revisión periódica (§2, §5), la conexión que falta sigue faltando.
Más simple: una pregunta en momentos que ya existen (cierre de incidente, actualización de FinOps, cambio de dependencia o de contrato), a cargo del PO.

### 4. [Major] §3.3: las rutas de registro se solapan y suponen un ADR que puede no existir
`design.md` (líneas 14, 41 y 59-62).
Un ajuste N3 que no ata trabajo futuro cumple las dos viñetas. Ambas presuponen un «ADR de arquitectura vigente», aunque la línea 14 indica que no siempre hay ADR. No se dice dónde registrar si no hay ninguno, ni cuál elegir si hay varios.
Más simple: si cambia la decisión, ADR nuevo; si no, nota fechada. Definir el destino cuando no hay ADR.

### 5. [Major] §§1, 3, 5 y 6: procedimiento completo antes del primer caso
`design.md` (líneas 9, 43-75, 98 y 117).
No se cita un caso en que la falta de la regla haya causado un daño, y el texto reconoce que no se probó. Aun así fija clases, cinco campos, dos rutas, RACI e independencia. Hay un atenuante: es una propuesta sin ratificar y §6 pide una prueba previa.
Alternativa: un párrafo (disparador, resultado, revisión y autoridad) y ampliarlo con el primer caso real.

### 6. [Nit] §4: la salida «mientras tanto» queda incompleta
`design.md` (líneas 84-85). Antes Major.
La restricción de destino es heredada y el texto ya prohíbe escribir en la raíz pública, por lo que no es un defecto de la regla. Falta decir dónde vive la propuesta mientras no hay destino.
Más simple: nombrar un lugar privado provisorio o diferir la vigencia para esos proyectos.

### 7. [Nit] §3.4 y §3.5: ceremonia de roles
`design.md` (líneas 66-79).
El RACI con consultados e informados y el §3.5 repiten la matriz ya citada.
Más simple: conservar quién evalúa, quién autoriza y que un agente nunca autoriza; consultar a Brix solo cuando haga falta.

### 8. [Nit] §3.2: tres revisiones obligatorias
`design.md` (línea 52).
El modelo de referencia o FinOps pueden no existir o no haberse usado.
Más simple: exigir la revisión de la arquitectura; las otras dos, solo si se usaron.

### 9. [Nit] §1, §3.1 y §3.3: niveles N1 a N3 tomados de un estándar no vigente
`design.md` (líneas 14, 33 y 62).
La regla depende de N3 para disparar y para elegir el registro, y remite a un documento que declara no vigente en VCX. La línea 33 enumera temas, pero no define el nivel.
Corrección: reemplazar «N3» por la lista de temas.

## Hallazgos nuevos

### 10. [Major] §3.3: un ajuste parcial obliga a sustituir el ADR entero
`design.md` (línea 62).
La viñeta que incluye «se ajusta» (si ata trabajo futuro o es N3) pide un ADR nuevo que sustituye al anterior y marca el anterior como sustituido. Un cambio de un solo punto obliga a reescribir toda la arquitectura, o deja como «sustituidas» decisiones que siguen vigentes. Es una vía muerta para mantener la historia a medida que se acumulan ajustes.
Más simple: permitir un ADR que enmienda una parte del anterior y reservar «sustituido» para el reemplazo.

### 11. [Major] §3.4: la independencia del evaluador depende del resultado
`design.md` (línea 75).
La exigencia aplica si el resultado es «sigue adecuada» ante seguridad o datos, algo que solo se sabe después de evaluar. El autor puede evaluar, concluir que sigue adecuada y entonces hay que repetir con otra persona o agente. Además, permite que el autor concluya «se ajusta» sobre el mismo disparador sin revisión independiente.
Más simple: decidir la independencia solo por el tipo de disparador (seguridad, datos, permisos), antes de evaluar.

### 12. [Major] §3.1: no pide declarar supuestos en las arquitecturas futuras
`design.md` (líneas 27, 41 y 98).
El criterio principal depende de supuestos declarados y §5 descuenta dos puntos, en parte por su ausencia. La línea 41 solo los documenta después de un disparador, cuando ya es tarde para comprobar contra qué se diseñó. Se trata el síntoma y no la causa.
Más simple: sin retroactividad, exigir que todo ADR de arquitectura nuevo o sustituto liste sus supuestos y fronteras en pocas líneas. No obliga a definir un formato (excluido en §2).

### 13. [Major] §6: la verificación no prueba las partes que deciden
`design.md` (líneas 100-110).
Los cinco criterios cubren Supuesto refutado, tarifas y forma del registro. No prueban el cambio de frontera, la exclusión de preferencias (línea 39), la independencia del evaluador (línea 75), la ruta de «se ajusta» (líneas 61-62) ni la detección. El contraejemplo pide «un disparador real», pero la prueba es un caso sintético.
Más simple: un caso real, o un caso por cada decisión que la regla toma, incluido un negativo que no deba disparar.

### 14. [Nit] §2 y §3.1: el ejemplo de frontera está fuera del alcance
`design.md` (líneas 21 y 32).
El ejemplo es un ADR de Brix, un producto del grupo A que §2 excluye. Confunde sobre a qué se aplica la regla.
Corrección: usar un ejemplo de un proyecto graduado o quitar la referencia.

## Hallazgo anterior retirado

El hallazgo 9 del informe anterior (§§5 y 7, «detalle que no decide la regla») se retira: registrar las alternativas descartadas y los pendientes separados es contenido normal de una propuesta de decisión y no agrega complejidad a la regla.

## Prioridad para decidir

Primero los hallazgos 3 y 12 (sin detección ni supuestos declarados, la regla no se activa), después 1, 2, 4, 10 y 11 (contradicciones del texto) y por último 5 y 13.
