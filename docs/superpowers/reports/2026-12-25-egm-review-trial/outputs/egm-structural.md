# Revisión estructural (egm-structural, modo REVIEW)

Alcance activo: `design.md` (completo). Estándar: `feature-spec-standard.md`. Los archivos enlazados no están disponibles; no se verificaron destinos ni anclas de enlaces.

La jerarquía de encabezados es correcta (un H1, H2 numerados 1-7, H3 3.1-3.5, sin saltos). Las tablas están bien formadas y no hay bloques de código sin cerrar. Las equivalencias en español §1 = Problem Statement, §3 = Proposed Architecture y §5 = Alternatives Considered se aceptan.

## Hallazgos

### 1. Falta la sección de riesgos y mitigaciones
- **Severidad:** Blocker
- **Alcance:** `design.md` (líneas 1-117, documento completo; sin sección propia)
- **Discrepancia:** El estándar exige "Risks & Mitigations" y que se expliciten limitaciones, modos de fallo, implicaciones de seguridad, límites de escala y su mitigación. No hay encabezado equivalente. Los riesgos están dispersos y sin mitigación asociada: §3.1 (línea 41, supuestos no declarados), §5 (línea 98, descuentos de la nota) y §6 (línea 110, contraejemplo).

### 2. Falta la sección de objetivos; los no objetivos están incompletos como estructura
- **Severidad:** Major
- **Alcance:** `design.md` (líneas 17-21, §2 Alcance)
- **Discrepancia:** El estándar pide "Goals & Non-Goals". §2 define el ámbito de aplicación y lo que queda fuera, pero en ninguna parte enuncia qué debe lograr la regla. Corresponde un bloque explícito de objetivos y no objetivos.

### 3. Referencia interna a una "clase genérica" que §3.1 no define
- **Severidad:** Major
- **Alcance:** `design.md` (línea 110, §6; líneas 27-35, §3.1)
- **Discrepancia:** §6 remite a "la clase genérica de §3.1", pero la tabla de §3.1 solo tiene las clases Supuesto refutado, Cambio de frontera, Riesgo, Incidente y Pedido. Presumiblemente se alude al criterio general de la línea 27, que no está rotulado como clase. El criterio de aceptación queda sin referente inequívoco.

### 4. La opción recomendada figura dentro de la tabla de descartes
- **Severidad:** Nit
- **Alcance:** `design.md` (líneas 90-96, §5)
- **Discrepancia:** La columna "Por qué no se elige" contiene en la última fila el valor "Recomendada", incompatible con su encabezado. Conviene una columna "Resultado y fundamento" o sacar la opción elegida de la tabla.

### 5. La nota global de la propuesta está ubicada en Alternativas
- **Severidad:** Nit
- **Alcance:** `design.md` (línea 98, §5)
- **Discrepancia:** La "Nota orientativa" y sus descuentos evalúan la propuesta entera, no las alternativas, y contienen limitaciones que pertenecen a la sección de riesgos ausente (hallazgo 1).

### 6. Leyenda de etiquetas inconsistente con su uso
- **Severidad:** Nit
- **Alcance:** `design.md` (línea 5, preámbulo; §2 línea 21; §3.2; §6; §7)
- **Discrepancia:** La etiqueta [U] se define y no se usa (la respuesta del usuario en la línea 3 queda sin etiquetar). Además, el etiquetado es irregular: "Fuera de alcance" (línea 21), la tabla de §3.2 y las secciones §6 y §7 carecen de etiqueta, y el lector no puede saber si son propuesta, hecho o interpretación.

### 7. Referencias sin enlace o con formato dispar
- **Severidad:** Nit
- **Alcance:** `design.md` (línea 14, §1; línea 32, §3.1; líneas 94-95, §5; líneas 114 y 117, §7)
- **Discrepancia:** `vc/docs/standards/work-proportionality.md` va como código mientras otras fuentes del precursor van enlazadas; `conventions.md` no tiene ruta ni enlace; el ADR 0008 de Brix no tiene enlace; los tres repositorios externos de §5 no tienen URL. La spec de Teyst va como código, lo que es coherente con que está sin commitear.

### 8. Identificadores VCX-D citados sin enlace en el punto de uso
- **Severidad:** Nit
- **Alcance:** `design.md` (§1 línea 14; §4 líneas 84-85)
- **Discrepancia:** VCX-D011, D027, D030 y D032 se citan sin enlace; solo el preámbulo (línea 3) enlaza el registro de decisiones. El lector nuevo no sabe que allí se resuelven.
