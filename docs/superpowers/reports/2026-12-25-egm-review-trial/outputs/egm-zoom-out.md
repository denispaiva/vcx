# Revisión Zoom Out (Arquitecto escéptico)

Alcance: `design.md` completo (líneas 1-117). El objetivo y su motivo se entienden (§1), así que la revisión procede. No se pudo comprobar la alineación con la documentación raíz ni el contenido de los enlaces, porque no forman parte de la entrada. El documento no propone código ni utilidades nuevas, y la búsqueda de reutilización en el repositorio queda fuera del alcance permitido.

## Hallazgos

### 1. [Major] §3.1: el criterio y la tabla de disparadores no coinciden
`design.md` (líneas 25-39 y 110, §3.1 y §6).
La regla fija dos condiciones: supuesto refutado o cambio de frontera. La tabla agrega Riesgo, Incidente y Pedido, que indican el origen o la gravedad y no exigen ninguna de las dos. Un «Pedido del PO con un motivo» admite como motivo una preferencia, que la línea 39 excluye. Además, §6 remite a una «clase genérica de §3.1» que la tabla no tiene; si se refiere a la frase de la línea 27, el documento no lo dice.
Más simple: dejar las dos condiciones como único criterio, presentar incidentes, riesgos y pedidos como vías por las que llega la evidencia, y nombrar la línea 27 como el caso genérico.

### 2. [Major] §3.1: la clase Riesgo obliga a evaluar sin que haya cambiado nada
`design.md` (línea 33, §3.1; línea 75, §3.4).
Toda decisión N3 que toque la arquitectura (secretos, permisos, datos, migraciones o publicación) dispara una reconsideración con cinco elementos y evaluador distinto del autor, aunque no refute ningún supuesto. Según §1, N3 ya exige un decision record, por lo que se duplica el registro y se amplía la regla de «cuándo reconsiderar» a «todo cambio delicado».
Más simple: eliminar la clase, o limitarla a las decisiones N3 que además contradigan un supuesto declarado o cambien una frontera.

### 3. [Major] §§1 y 3.1: no dice quién detecta el disparador ni en qué momento
`design.md` (líneas 9 y 25-41).
El problema enunciado es que nada conecta un cambio de supuestos con una evaluación. La regla define qué cuenta como disparador, pero no quién lo observa ni dónde se comprueba. Sin revisión periódica (§2 y §5), un supuesto puede dejar de cumplirse sin que nadie lo note, y la conexión que falta sigue faltando.
Más simple: enganchar una sola pregunta a momentos que ya existen (cierre de incidente, actualización de FinOps, decisión N3 o cambio de dependencia) y asignarla al PO. No requiere calendario ni automatización.

### 4. [Major] §3.3: las dos rutas de registro se solapan y suponen un ADR que puede no existir
`design.md` (líneas 41, 59-62, §§3.1 y 3.3).
Un ajuste N3 que no ata trabajo futuro cumple la primera viñeta («se ajusta sin atar trabajo futuro») y la segunda («o es N3»). Además, ambas rutas parten de un «ADR de arquitectura vigente», pero la línea 41 admite arquitecturas sin supuestos declarados y §1 indica que no siempre corresponde un ADR. No se dice dónde va la entrada si no hay ninguno, ni cómo elegirlo si hay varios.
Más simple: una sola regla («si cambia la decisión, ADR nuevo; si no, nota fechada») y definir el destino cuando no existe ADR.

### 5. [Major] Documento completo: se formaliza un procedimiento completo antes del primer caso
`design.md` (líneas 9, 98, 102, 117; §§1, 5, 6 y 7).
La evidencia del problema es la ausencia de un procedimiento en una búsqueda acotada; no se cita ningún caso en que su falta haya causado un daño. El propio texto reconoce que la regla no se probó y que los proyectos no declaran supuestos. Aun así fija clases, cinco campos, dos rutas de registro, RACI e independencia del evaluador. La verificación de §6 comprueba la forma de los registros con un caso sintético, no que la regla haga falta.
Alternativa opuesta: adoptar un párrafo (disparador, resultado y autoridad, anotados en el ADR o en una decisión) y ampliarlo con el primer caso real, por ejemplo el de Teyst de §7.

### 6. [Major] §4: la regla no tiene destino operativo para los proyectos del precursor
`design.md` (líneas 84-85, §4).
El destino está bloqueado hasta el clon de autoría. La salida es «preparar como propuesta», sin decir dónde vive esa propuesta (no puede ir en la raíz pública), o pedir una excepción de escritura por cada caso. Es un rodeo local que puede dejar reconsideraciones sin registrar o exponer contenido privado.
Más simple: fijar que la regla entra en vigor para esos proyectos cuando exista el destino, o nombrar un único lugar privado provisorio.

### 7. [Nit] §§3.4 y 3.5: ceremonia de roles
`design.md` (líneas 66-79).
La tabla RACI con consultados e informados y el §3.5 repiten la matriz ya citada en §1. Consultar a Brix en cada reconsideración agrega un paso, incluso cuando el resultado es «sigue adecuada», y el documento no muestra que sus instrumentos estén disponibles.
Más simple: conservar «quién evalúa, quién autoriza, un agente nunca autoriza», consultar a Brix solo cuando haga falta y eliminar §3.5.

### 8. [Nit] §3.2: tres revisiones obligatorias
`design.md` (línea 52, §3.2).
«Revisión evaluada» pide arquitectura, modelo de referencia y FinOps. Un proyecto puede no tener alguno, o no ser pertinente.
Más simple: exigir la revisión de la arquitectura y las otras dos solo si se usaron.

### 9. [Nit] §§5 y 7: detalle que no decide la regla
`design.md` (líneas 94-95 y 114-116).
Las herramientas y repositorios de §5 no son alternativas a la política de reconsideración (el texto dice que no definen disparadores o no cubren el caso). La numeración de ADR y el formato de §7 ya están fuera de alcance por §2.
Más simple: mover los antecedentes a las fuentes y los pendientes a su registro.

### 10. [Nit] §§1 y 3.3: N1, N2 y N3 sin definición
`design.md` (líneas 14, 33, 62).
La regla depende de estos niveles para disparar y para elegir el registro, pero solo los remite a un documento del precursor que el propio texto declara no vigente en VCX (línea 14). Una regla nueva no debería apoyarse en una clasificación no adoptada.
Corrección: definir N3 en una línea o reemplazarlo por «secretos, permisos, datos, migraciones o publicación».
