# Style Goldfish: revisión de `design.md`

Modo REVIEW. Alcance: `input/design.md` completo. Los enlaces del documento no están disponibles, así que no se verificó su contenido.

Resumen: 0 Blocker, 9 Major, 10 Nit.

## Hallazgos

### 1. [Major] `input/design.md` (línea 9, §1)
La primera oración afirma como hecho [H] que "no hay un procedimiento", y la última admite que la búsqueda acotada no demuestra la inexistencia. Además, el alcance de la búsqueda (carpetas y términos cubiertos por "ni equivalentes") no está declarado. **CALIBRATE**: afirmar que la búsqueda no encontró un procedimiento y declarar qué se buscó.

### 2. [Major] `input/design.md` (líneas 27-35 y 110, §3.1 y §6)
La definición del disparador tiene dos condiciones (supuesto que deja de cumplirse o frontera que cambia), pero la tabla agrega Riesgo, Incidente y Pedido, que no requieren ninguna de las dos. La línea 110 remite a "la clase genérica de §3.1", que no está identificada: ninguna clase de la tabla lleva ese nombre. El lector no puede decidir qué cuenta como disparador ni ejecutar el contraejemplo de §6.

### 3. [Major] `input/design.md` (líneas 14 y 33, §1 y §3.1; también líneas 62 y 93)
La regla usa "nivel N3" como criterio de disparo y de registro sin definirlo. La única definición a la que remite es un estándar del precursor que la línea 14 declara "no regla vigente en VCX". Definir N3 en esta propuesta o sustituirlo por los criterios que enumera (secretos, permisos, datos, migraciones, publicación).

### 4. [Major] `input/design.md` (líneas 61-62, §3.3)
"Atar trabajo futuro" es jerga sin criterio verificable y decide entre agregar una entrada al ADR o crear un ADR nuevo. La frase "o se ajusta de un modo que ata trabajo futuro o es N3" admite además dos lecturas sobre qué es N3 (el ajuste o el disparador). Definir el criterio y separar las condiciones en una lista.

### 5. [Major] `input/design.md` (línea 75, §3.4)
"Disparador de seguridad o datos" no corresponde a ninguna clase de la tabla de §3.1. La restricción sobre el evaluador depende de esa categoría no definida. Usar los nombres de clase o definir qué disparadores son de seguridad o datos.

### 6. [Major] `input/design.md` (línea 84, §4)
La línea lleva [D] (hecho documentado en una fuente identificada), pero "ese destino está bloqueado hasta el clon de autoría" no identifica fuente. "Clon de autoría" no está definido. **CALIBRATE**: citar la fuente o cambiar la etiqueta, y decir qué es el clon y qué lo habilita.

### 7. [Major] `input/design.md` (línea 86, §4)
"Los proyectos graduados no deben evaluarse ahora" se lee como una prohibición. La segunda oración indica que el sentido probable es que no hay obligación de evaluar retroactivamente. Reemplazar por "no se requiere evaluar..." o declarar la prohibición de forma explícita.

### 8. [Major] `input/design.md` (línea 98, §5)
"Supuestos ausentes en los proyectos existentes" generaliza a todos los proyectos sin evidencia en el documento: §1 describe una búsqueda de procedimientos, no una revisión de las arquitecturas. La línea 41 lo trata como condicional ("Si no los declara"). **CALIBRATE**: indicar qué proyectos se revisaron o escribir "no verificado".

### 9. [Major] `input/design.md` (líneas 102-108, §6)
"Con un caso sintético" no es preciso frente a cinco criterios que exigen resultados incompatibles entre sí (cambio de tarifa sin efecto, "sigue adecuada", reemplazo). Indicar cuántos casos se necesitan y cuál cubre cada criterio.

### 10. [Nit] `input/design.md` (línea 5, encabezado)
La etiqueta [U] se define y no se usa en el documento. **DROP**.

### 11. [Nit] `input/design.md` (líneas 21 y 115, §2 y §7)
"Productos del grupo A" no está definido. La línea 115 da los nombres (Blends, Brix, Cellar) solo de forma implícita. Nombrarlos en la primera mención. "Como proyectos" también requiere precisar que se refiere a aplicarles la regla igual que a un proyecto graduado, si ese es el sentido.

### 12. [Nit] `input/design.md` (línea 31, §3.1)
La clase "Supuesto refutado" incluye ejemplos que son eventos nuevos (fin de soporte, retiro de un servicio, requisito nuevo) y no necesariamente supuestos declarados que se refutan. Renombrar la clase o redactar los ejemplos como supuestos que dejan de cumplirse.

### 13. [Nit] `input/design.md` (línea 39, §3.1)
"Desviación aislada sin evidencia" es confuso: una desviación observada ya es un dato. Precisar qué falta (por ejemplo, repetición, magnitud o fuente).

### 14. [Nit] `input/design.md` (línea 79, §3.5; líneas 15 y 66)
§3.5 repite el reparto ya expuesto en §1 y §3.4, y "Coincide con la matriz" no agrega una decisión para el lector. La matriz enlazada en §3.4 se identifica además como "propuesta", lo que §3.5 omite. **DROP**, o fusionar en §3.4.

### 15. [Nit] `input/design.md` (líneas 88-96, §5)
La fila recomendada figura en una tabla cuya segunda columna es "Por qué no se elige", con el valor "Recomendada". Cambiar el encabezado a "Evaluación" o sacar la fila de la tabla.

### 16. [Nit] `input/design.md` (líneas 94-95, §5)
Las afirmaciones [H] sobre repositorios externos ("sin licencia declarada", "Ninguno cubre") no tienen enlace ni revisión consultada. La fecha se infiere solo de la leyenda [H]. **CALIBRATE**: agregar enlace y revisión.

### 17. [Nit] `input/design.md` (línea 117, §7)
"No se asume que lo haga" repite la cautela que ya expresa "podría" y no cambia ninguna decisión. **DROP**.

### 18. [Nit] `input/design.md` (líneas 1, 25, 66-70 y 117)
El documento alterna "reconsideración", "evaluación" (incluido "Evaluar no autoriza") para el mismo acto, y se llama "propuesta" y "spec". Fijar un término para cada concepto o declarar la equivalencia.

### 19. [Nit] `input/design.md` (líneas 3, 83, 117)
Registro informal o anglicismos: "commitear", "sin commitear", "Dónde vive la regla". Usar "confirmar en Git" o "hacer commit" y "Ubicación de la regla".
