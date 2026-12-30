# Comprehension Goldfish, modo REVIEW

Alcance: `design.md` (líneas 1-117). Sin archivos de contexto. No se siguieron enlaces.

## Lo que propone

Una regla de trabajo para volver a evaluar la arquitectura de un proyecto ya graduado cuando ocurre un evento (un supuesto refutado, un cambio de frontera, una decisión riesgosa, un incidente o un pedido del PO), no por calendario. Cada evaluación registra cinco elementos y concluye que la arquitectura sigue adecuada, se ajusta o se reemplaza; según el resultado queda como entrada en el ADR vigente o como un ADR nuevo. Evaluar no autoriza ejecutar. Es una propuesta sin ratificar, aplicable solo hacia adelante y por probar con un caso sintético.

## Cómo funciona el sistema existente, según este documento

Antes de graduar (tramo de idea), los cambios de arquitectura, carga o tarifas obligan a actualizar FinOps y revisar la aprobación. Después de graduar no hay procedimiento de reevaluación; existe un estándar del precursor, no vigente en VCX, sobre cuándo documentar una decisión. Según una matriz de responsabilidades, Blends define el método, Cellar conduce cada proyecto graduado con su PO y Brix aporta instrumentos. El documento no dice qué son esos tres componentes ni qué significa graduar.

## Hallazgos

### 1. [Major] §3.1 y §6: la «clase genérica» no existe
`design.md` (líneas 29-35 y 110). El contraejemplo de §6 confía en «la clase genérica de §3.1», pero la tabla tiene cinco clases específicas (Supuesto refutado, Cambio de frontera, Riesgo, Incidente, Pedido) y ninguna se llama genérica. Puede referirse a la condición general de la línea 27 o a «Ejemplos, no exhaustivos», pero el lector no lo puede saber y el criterio de prueba no se puede aplicar.

### 2. [Major] §3.1: la condición general no coincide con las clases de la tabla
`design.md` (líneas 27-35 y 39). La línea 27 exige evidencia de un supuesto incumplido o un cambio de frontera. Riesgo (una decisión N3 «toca la arquitectura»), Incidente y Pedido («con un motivo») no requieren ninguna de las dos cosas. No se dice si las filas son casos de la condición o disparadores adicionales. Tampoco cómo un Pedido con motivo se distingue de «una preferencia», que la línea 39 excluye.

### 3. [Major] §3.2: el campo «Disparador» no cubre todas las clases
`design.md` (línea 49). Pide «qué supuesto dejó de cumplirse o qué frontera cambió». No queda claro qué se escribe ante un disparador de Riesgo, Incidente o Pedido.

### 4. [Major] §3.1 y §3.3: dónde se registra si no hay ADR de arquitectura
`design.md` (líneas 41 y 61-62). La línea 41 admite que la arquitectura vigente puede no declarar supuestos y que la primera reconsideración los documenta. §3.3 da por hecho que existe un único «ADR de arquitectura vigente» donde agregar la sección. No se dice dónde se documentan los supuestos, qué hacer si no hay ADR o hay varios, ni cuál es la «revisión de la arquitectura» a citar en ese caso.

### 5. [Major] §4: dónde vive una reconsideración «mientras tanto»
`design.md` (líneas 84-85). «Se prepara como propuesta y se escribe cuando el destino exista», pero «no se escribe en la raíz» porque es pública. No se dice dónde se guarda la propuesta hasta entonces. Además, «clon de autoría», «excepción de escritura registrada como VCX-D027», «el precursor» y «los proyectos del precursor» no se explican; no puedo saber cómo desbloquear el destino.

### 6. [Major] Todo el documento: componentes y estados centrales sin definir
`design.md` (líneas 9, 15, 19, 72, 79), términos: VCX, Blends, Brix, Cellar, graduar, tramo de idea, portfolio. Sostienen el alcance y el reparto de roles. Hay enlaces a matriz, modelo de iniciativa y arquitectura y FinOps, pero ninguna frase dice qué es cada componente o qué hace que un proyecto esté graduado.

### 7. [Major] §3.3 y §3.4: niveles N1-N3 sin definición
`design.md` (líneas 14, 33, 62, 75, 93). N3 activa un disparador y obliga a un ADR nuevo, pero nunca se define. La línea 14 solo dice qué documentación pide cada nivel, con la ruta `vc/docs/standards/work-proportionality.md` sin enlace y declarada no vigente en VCX. No se puede saber con qué criterio vigente se clasifica algo como N3.

### 8. [Nit] §3.2 y §3.4: instrumentos y «modelo de referencia»
`design.md` (líneas 52, 72, 79). La «Revisión evaluada» exige citar el «modelo de referencia», que no aparece antes ni se enlaza. Los «instrumentos de arquitectura de referencia» de Brix tampoco se describen.

### 9. [Nit] §3.4: roles
`design.md` (líneas 68-75). El responsable del portfolio es A en ciertos casos e I siempre; no se dice quién es. «Quien escribió la arquitectura evaluada» no se aclara cuando la escribió un equipo o un agente (si otro integrante u otra sesión del agente cuenta como distinto).

### 10. [Nit] §4: «registro raíz con clasificación Blends»
`design.md` (línea 83). No se entiende qué es la clasificación ni qué es «el registro raíz» (presumiblemente el registro de decisiones de la línea 3), sin seguir el enlace al mapa.

### 11. [Nit] §6 y cabecera: quién prueba y quién ratifica
`design.md` (líneas 3 y 102). No se dice quién ejecuta el caso sintético, dónde queda su registro ni quién puede ratificar.

### 12. [Nit] §3.1: comprobación de cobertura sin desenlace
`design.md` (línea 37). No se dice qué ocurre si el presupuesto deja de cubrir el escenario y la viabilidad aún no está en duda.

### 13. [Nit] Referencias sin enlace o sin uso
`design.md` (líneas 5, 32, 94-95, 98, 116). ADR 0008 de Brix, VCX-P2, `adr-skill`, `avant-garde`, ADR-0003 de `agent-plugins` y «MADR» no tienen enlace; la etiqueta [U] se define y no se usa; «productos del grupo A» (líneas 21 y 115) se entiende solo en parte, como Blends, Brix y Cellar, recién en §7.
