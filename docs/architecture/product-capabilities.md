# Capacidades de VCF

Corte documental del 22 de diciembre de 2026. Se compararon las copias activas de Blends, Brix y Cellar con las referencias locales de `origin/main`. Las revisiones de referencia coinciden con las ramas principales públicas verificadas en GitHub al cerrar la matriz. Las capacidades no se ejecutaron. Cada fila representa una función o familia de operaciones. La fecha del sitio puede ser posterior al corte.

## Cómo se relacionan los productos

Blends define el método y coordina las ideas. Brix aporta instrumentos que pueden usarse de forma independiente. Cellar custodia decisiones y conduce los proyectos graduados junto con sus responsables. Las líneas del mapa indican colaboraciones previstas, sin implicar conexiones automáticas ni una dependencia obligatoria entre los tres productos.

| Recorrido | Relación | Intercambio | Aplicación y límite | Fichas |
|---|---|---|---|---|
| Ingreso de una idea | Blends ↔ Brix | Revisión | Blends plantea la pregunta de revisión. Brix puede aplicar preguntas críticas y preparar el informe de Council con autorización explícita. El informe asesora al responsable del portfolio. | BL01 BR10 BR11 |
| Ingreso de una idea | Blends ↔ Cellar | Admisión | Blends exige confirmar el ingreso después de revisar el informe. Cellar distingue el borrador de la iniciativa aceptada y conserva la decisión del responsable del portfolio. | BL01 CE02 CE04 |
| Ingreso de una idea | Brix ↔ Cellar | Evidencia | El informe de Brix se vincula al documento y la revisión que custodia el cliente en Cellar. La transferencia es una propuesta documental. El informe no concede la admisión. | BR11 CE02 CE04 |
| Presupuesto | Blends ↔ Brix | Supuestos | Blends define cuándo estimar la exploración. El modelo de arquitectura de Brix sigue en diseño. Su validador de registros económicos ya existe, pero no genera estimaciones. | BL04 BR13 BR05 |
| Presupuesto | Blends ↔ Cellar | Decisión | Blends pide comparar escenarios antes de comprometer gasto. Cellar aporta la plantilla para conservar las alternativas y la decisión de la persona autorizada. | BL04 CE03 |
| Presupuesto | Brix ↔ Cellar | Validación | Brix puede verificar un registro económico del cliente. En Cellar se puede referenciar el resultado desde la plantilla FinOps. El documento y el registro tienen funciones distintas. | BR05 CE03 |
| Migración | Blends ↔ Brix | Coordinación | Blends define roles y criterios de revisión. El planificador de Brix puede sugerir el próximo paso. Conductor coordina el lote y debe validar los permisos antes de actuar. Falta demostrar la integración. | BL05 BL08 BR08 |
| Migración | Blends ↔ Cellar | Aceptación | Blends separa un reporte de sesión de la aceptación humana. Cellar conserva el historial del proyecto. Durante el corte se debe poder identificar quién autorizó el cambio y qué revisión se verificó. | BL08 CE06 CE01 |
| Migración | Brix ↔ Cellar | Restauración | Los escenarios de prueba de Brix pueden ejercitar un producto restaurado. Cellar define qué evidencia exigir para la recuperación. Probar un escenario por sí solo no demuestra portabilidad. | BR06 CE07 CE08 |

## Lectura del catálogo

**Estado indica únicamente la madurez.** El tipo describe qué es la pieza o qué se prevé construir si está en diseño. La procedencia explica su origen. La decisión de migración dice qué hacer con ella en este traslado. Una capacidad puede tener varios tipos y conserva un solo ID.

La clasificación inicial es una lectura documental de la revisión de referencia. «Experimental» se usa de forma provisional cuando existe una pieza utilizable, incluso manual, y la evidencia revisada no acredita uso habitual ni un piloto específico. No cambia autorizaciones ni decisiones de adopción. «Diseño» se refiere al resultado pendiente, aunque alguna regla ya esté acordada. Pasar a estable exige evidencia de validación y una decisión para el alcance indicado. No hay ascensos automáticos por antigüedad o presencia de archivos.

**En ambas** indica que la fuente existe en los dos cortes, aunque su contenido puede haber cambiado. **Solo referencia** identifica material ausente en la revisión activa. **Marco** señala decisiones compartidas de VCF. La presencia de un archivo no acredita instalación, permisos, ejecución ni aceptación.

La migración se consulta por ID en la matriz de capacidades y migración. Las fichas muestran primero hechos documentados. «Métricas pendientes» reúne las señales que faltan y explica qué permitiría observar cada capacidad. La ausencia de medición no significa que el uso sea cero. El ejemplo histórico de Council se limita al período observado.

En el sitio, los filtros se combinan. Por ejemplo, Brix + Skill + Candidata corresponde a BR10. BR07 aparece al buscar Código o Skill, y se cuenta una sola vez. Pasá el cursor sobre una etiqueta, enfocala con el teclado o tocala para consultar su significado. Escape cierra la ayuda.

## Diccionario de filtros

| Filtro | Valor | Qué significa |
|---|---|---|
| Producto | Blends | Mezcla de vinos. Define el método de trabajo y acompaña las ideas hasta su graduación. |
| Producto | Brix | Escala de sólidos solubles del mosto. Aporta instrumentos técnicos reutilizables. |
| Producto | Cellar | Bodega. Custodia la memoria de los proyectos y conduce los proyectos graduados. |
| Tipo | Código | Implementación ejecutable, como un comando o una integración. En diseño, identifica lo que se planea construir. |
| Tipo | Skill | Instrucciones especializadas que un agente aplica para realizar una tarea. |
| Tipo | Plantilla | Documento o estructura que se completa para un caso concreto. |
| Tipo | Esquema | Modelo o contrato que define la forma de los datos y sus relaciones. |
| Tipo | Regla | Criterio que guía una acción o decisión, incluso si se aplica manualmente. |
| Tipo | Ejemplo | Caso de referencia que ilustra cómo aplicar o comprobar una capacidad. |
| Estado | Candidata | Identificada y pendiente de evaluación o admisión. Puede tener una implementación. |
| Estado | Diseño | Se definió el alcance y falta completar la solución prevista. |
| Estado | Experimental | Existe una pieza utilizable con validación limitada. No hay evidencia suficiente para clasificarla como estable. |
| Estado | Piloto | Se utiliza de forma controlada en un ámbito específico. No implica adopción general. |
| Estado | Estable | Validada y aprobada para el uso habitual dentro del alcance declarado. |
| Estado | Deprecada | Sigue disponible mientras se prepara su reemplazo o retirada. |
| Estado | Retirada | Fuera de uso. La ficha conserva su historia y sus referencias. |
| Procedencia | Propia | Desarrollada para VCF o sus productos. La publicación del repositorio no altera su origen. |
| Procedencia | Heredada | Procede del sistema precursor. Puede haber evolucionado desde el traslado. |
| Procedencia | Adaptación interna | Se personalizó una pieza interna. Un método público puede haber servido de inspiración. |
| Procedencia | Adaptación externa | Se partió de material de terceros que el marco modificó y mantiene. |
| Procedencia | Externa | Se usa una distribución de terceros sin personalizaciones propias. |
| Migración | Reutilizar | Conservar la pieza tal como está. Verificar requisitos y permisos antes de usarla. |
| Migración | Adaptar | La base existe y requiere ajustes al entorno, la política o las pruebas del cliente. |
| Migración | Construir | Falta una pieza para el uso previsto. Confirmar la brecha antes de desarrollarla. No implica prioridad inmediata. |
| Presencia | En ambas | El archivo existe tanto en la copia activa como en la referencia revisada. Puede tener cambios. |
| Presencia | Solo referencia | El archivo está en la referencia revisada y falta en la copia activa del corte. |
| Presencia | Marco | La fuente es una decisión compartida de VCF, fuera del repositorio del producto. |
| Categoría | Skills VCF | Skills propias o adaptadas y mantenidas por VCF. Se evalúa la revisión utilizada. |
| Categoría | Skills públicas | Skills externas empleadas sin cambios. Se conserva la revisión original. |
| Categoría | Herramientas | Comandos, motores e integraciones que realizan operaciones comparables. |
| Categoría | Métodos | Reglas y procedimientos. Se comparan dentro de un mismo tipo de trabajo. |
| Categoría | Plantillas y ejemplos | Material documental o esquemas que sirven de base para resultados verificables. |

## Uso desde Conductor

1. Para planificar, contrastar los roles de Blends con el planificador de Brix. Confirmar participantes, permisos y evidencia de cada paso. La integración con Conductor está pendiente de validación.
2. Para preservar contexto, partir de las plantillas de Cellar y probar que los agentes recuperan sus instrucciones en destino. No usar las sesiones como única fuente de decisiones.
3. Para CI/CD, consultar primero la decisión del cliente por portfolio o producto. Comparar la plantilla de Brix y las reglas de Blends sin modificar pipelines.
4. Para evaluar el avance, separar reportes de sesión, evidencias y aceptación humana. Este catálogo no cambia el backlog ni acredita la finalización de P0.

## Límites de la revisión

La matriz histórica de VCF (`docs/architecture/tooling-matrix.md`, referencia `487d0e6`) conserva antecedentes sobre contexto por rama, consistencia de especificaciones, gestión de escasez y ciclos de integración y entrega. Su ubicación o implementación requiere conciliación. Pruina gobierna recursos no IA y Conductor coordina la transición. Los productos del cliente se documentan en sus portfolios.

## Blends

Mezclas de vinos. Define el método que guía las ideas hasta su graduación. Copia activa `9539219` y referencia `bc9b9c7`.

### Clasificación

| ID | Capacidad | Tipo | Estado | Procedencia | Fundamento |
|---|---|---|---|---|---|
| BL01 | Admisión de ideas | Regla | Diseño | Propia | La admisión exige consejo y confirmación humana. El flujo integral sigue en diseño. |
| BL02 | Reanudación del ingreso | Regla | Diseño | Propia | Hay un caso sintético de reanudación y un contrato documental. Falta la operación ejecutable. |
| BL03 | Graduación de ideas | Regla | Diseño | Propia | El recorrido de exploración a graduación está propuesto. No habilita graduar un proyecto. |
| BL04 | Arquitectura y FinOps | Regla | Diseño | Propia | El criterio presupuestario está acordado. Sigue abierto cómo producir y verificar los escenarios. |
| BL05 | Roles y planes | Esquema | Experimental | Heredada | Existen esquemas y ejemplos del precursor. Falta verificar su aplicación en cada consumidor. |
| BL06 | Rigor proporcional | Regla | Experimental | Heredada | La regla se aplica mediante instrucciones. No se acreditó validación suficiente para declararla estable. |
| BL07 | Vendimia · planificación | Regla | Piloto | Propia | Vendimia se adoptó como piloto en PortfolioA. Su alcance no se extiende a otros portfolios. |
| BL08 | Progreso de sesiones | Regla | Diseño | Propia | La regla está acordada. La conciliación automática del progreso aún requiere implementación y autorización. |
| BL09 | Integración y entrega | Regla | Experimental | Heredada | El estándar del precursor se revisó para Blends. Hay controles parciales y la estrategia sigue a cargo del cliente. |
| BL10 | Secretos antes del commit | Código | Experimental | Propia | El hook existe. Su instalación y eficacia dependen de la configuración de cada clon. |
| BL11 | Secretos en integración | Código | Experimental | Propia | Hay un flujo versionado. La evidencia de cada corrida depende de la plataforma elegida. |
| BL12 | Barenboim · resolución de modelos | Regla | Experimental | Propia | Existe una política de sesión. Falta acreditar aplicación consistente en los entornos del cliente. |
| BL13 | Convenciones, seguridad y skills | Regla | Experimental | Heredada | Los documentos del precursor están disponibles. Se deben conciliar supuestos y reglas con el entorno actual. |

### Aplicación y fuentes

| ID | Función | Qué comprobar en Conductor | Fuente | Presencia | Evidencia de uso propuesta |
|---|---|---|---|---|---|
| BL01 | La propuesta pasa por revisión, consejo y reporte. Solo la confirmación humana posterior permite registrarla. | Exigir la versión revisada y la decisión. No registrar borradores como iniciativas. | `docs/idea-intake.md` | En ambas | Una propuesta vinculada al reporte del consejo y a la decisión de ingreso del responsable autorizado. |
| BL02 | Un caso sintético documenta cómo retomar una operación sin duplicar registros. | Usar como caso de prueba para interrupciones. Falta una API operativa. | `docs/idea-intake-operation.md` | Solo referencia | Un ingreso interrumpido y reanudado sin crear un registro duplicado. |
| BL03 | Ordena exploración, definición, decisión y preparación del proyecto. | Confirmar responsable y decisión de graduación antes de extraer código. | `docs/idea-to-project.md` | En ambas | Una idea que llega a la decisión de graduación con sus criterios y revisión identificados. |
| BL04 | Tras la admisión, comparar supuestos, escenarios y presupuesto de exploración. | Solicitar aprobación de gasto por separado. Una estimación no autoriza construcción. | `docs/architecture-and-finops.md` | En ambas | Un escenario de arquitectura y costos revisado. La estimación y la autorización de gasto son hechos distintos. |
| BL05 | El plan de trabajo estructura tareas, responsables y evidencia. Se complementa con role-matrix.schema.json. | Reutilizar el esquema para cada lote. Verificar qué validador existe en el consumidor. | `standards/work-plan.schema.json` | En ambas | Un plan de trabajo que declara la versión del esquema y tiene una comprobación de sus campos. |
| BL06 | Ajusta la revisión al alcance y riesgo de un cambio. | Graduar el esfuerzo de verificación según impacto y reversibilidad. | `standards/work-proportionality.md` | En ambas | Una tarea cuyo nivel de revisión y justificación de riesgo constan en el plan. |
| BL07 | La vendimia es la cosecha de la uva. Ordena el sprint según la disponibilidad del responsable de producto en PortfolioA. | Evaluar si sirve para priorizar lotes. Su adopción está acotada a PortfolioA. | `standards/backlog-and-sprint-planning.md` | Solo referencia | Un sprint de PortfolioA planificado con disponibilidad del PO y decisiones vinculadas a la revisión del plan. |
| BL08 | Distingue reporte, evidencia, transición y aceptación. El progreso automático llega como máximo a revisión. | Conservar la aceptación humana. Falta demostrar el adaptador entre sesiones y tablero. | `standards/session-progress-reconciliation.md` | Solo referencia | Una transición respaldada por evidencia de sesión. Llegar a revisión no implica aceptación. |
| BL09 | Distingue controles versionados y mecanismos heredados de CI/CD. | Relevar plataforma, runners, etapas, ambientes y scaffolding según el cliente. | `standards/ci-cd.md` | En ambas | Una ejecución del flujo del cliente vinculada a una revisión concreta de su política de CI/CD. |
| BL10 | Un hook comprueba el contenido preparado con Betterleaks. | Verificar configuración y versión en cada clon. Tener el archivo no garantiza su activación. | `.githooks/pre-commit` | En ambas | Una comprobación previa al commit con resultado verificable, sin registrar el contenido examinado. |
| BL11 | El workflow comprueba el historial al ejecutarse en push o pull request. | Solicitar evidencia de la corrida. No asumir la presencia de un hook de pre-push. | `.github/workflows/secrets.yml` | En ambas | Una ejecución del control de secretos identificada por revisión y resultado, sin guardar valores sensibles. |
| BL12 | Evoca al director de orquesta. Coordina la elección de modelo y esfuerzo bajo la política de la instancia. | Distinguir la política de sesión del motor de recomendación de Brix. El resolver anterior pertenece al precursor. | `VCF/finops-policy.md` | Marco | Una decisión de modelo vinculada al modelo efectivamente usado, distinguiendo recomendaciones y desvíos. |
| BL13 | Los estándares reúnen criterios de nombres, protección y admisión de habilidades de agentes. | Contrastar las reglas con los controles activos antes de adoptarlas. No presuponer el inventario del precursor. | `docs/method-status.md` | Solo referencia | Un cambio que cita la convención aplicada y permite comprobar su cumplimiento. |

## Brix

Escala de sólidos solubles del mosto. Aporta instrumentos técnicos reutilizables. Copia activa `591c25f` y referencia `43d74a3`.

### Clasificación

| ID | Capacidad | Tipo | Estado | Procedencia | Fundamento |
|---|---|---|---|---|---|
| BR01 | Evaluación de herramientas | Código | Experimental | Heredada | El motor de evaluación existe. Su uso y validación dependen de la política y evidencia de cada consumidor. |
| BR02 | De notas a especificación | Código | Experimental | Heredada | El generador de especificaciones está implementado. No acredita la interfaz de admisión prevista. |
| BR03 | Extracción de repositorios | Código | Experimental | Heredada | El comando de extracción está implementado. Se debe verificar su aplicación en cada repositorio. |
| BR04 | Scaffolding de CI | Código | Experimental | Heredada | El generador produce un workflow. No se ha validado su compatibilidad con cada estrategia de CI/CD. |
| BR05 | Validación FinOps | Código | Experimental | Heredada | El validador dispone de pruebas. La adopción operativa y la recuperación se verifican por portfolio. |
| BR06 | Escenarios de prueba | Código | Experimental | Heredada | El motor existe. Cada consumidor necesita validar sus drivers y el aislamiento del destino. |
| BR07 | Imágenes de sesión | Código + Skill | Experimental | Propia | La skill y el motor de imágenes son piezas de la misma capacidad. La compatibilidad del driver requiere prueba en destino. |
| BR08 | Coordinación de agentes | Código | Experimental | Propia | Hay un planificador con pruebas sintéticas. Falta demostrar la integración efectiva con Conductor. |
| BR09 | Cuvée · optimización de IA | Código | Experimental | Propia | Se aprobó implementar el núcleo de Cuvée y hay simulaciones. La activación automática no está autorizada. |
| BR10 | Preguntas críticas | Skill | Candidata | Adaptación externa | La adaptación de Pawel Huryn está escrita y sigue pendiente de admisión. No hay uso medido. |
| BR11 | Consejo de revisión | Skill | Experimental | Adaptación interna | Council fue aprobada con excepción. Se adaptó el comando interno con inspiración pública. No se acreditó uso sostenido. |
| BR12 | Propuesta y consejo por comandos | Código | Diseño | Propia | La interfaz unificada de comandos está especificada. Código indica el tipo previsto. |
| BR13 | Arquitectura de referencia | Esquema | Diseño | Propia | El modelo de arquitectura y costos está propuesto. No se demostró una interfaz ejecutable. |

### Aplicación y fuentes

| ID | Función | Qué comprobar en Conductor | Fuente | Presencia | Evidencia de uso propuesta |
|---|---|---|---|---|---|
| BR01 | brix tool score evaluate transforma evidencia en una evaluación pendiente. decide registra la decisión humana. | Revisar política, evidencia y autoridad antes de incorporar tooling. La puntuación sola no aprueba. | `packages/cli/scoring/engine.mjs` | En ambas | Una evaluación de herramienta terminada con evidencia y versión de la fórmula. La decisión humana se registra aparte. |
| BR02 | brix idea convierte un Markdown en SPEC.md mediante Gemini. | Confirmar autorización para enviar contenido y escribir la salida. Es distinto del futuro ingreso de ideas. | `packages/cli/src/commands/idea.js` | En ambas | Una especificación generada y vinculada a su entrada y revisión, sin conservar el texto enviado. |
| BR03 | brix graduate prepara una rama a partir del historial de una subcarpeta con git subtree split. | Reservar para extracciones aprobadas. No usar para reubicar worktrees o clonar repositorios independientes. | `packages/cli/src/commands/graduate.js` | En ambas | Una extracción autorizada cuyo historial y rama de destino puedan verificarse. |
| BR04 | brix ci escribe .github/workflows/ci.yml en el directorio de trabajo con un runner ubuntu-latest. | Comparar la plantilla en aislamiento. Puede reemplazar el archivo existente y no define la estrategia del cliente. | `packages/cli/src/commands/ci.js` | En ambas | Un workflow generado y comprobado frente a la configuración del cliente. Generarlo no implica desplegarlo. |
| BR05 | brix finops validate verifica un registro económico o agrega registros de portfolio. | Comprobar totales y fuentes antes y después del traslado. No genera una arquitectura ni aprueba gasto. | `packages/cli/finops/engine.mjs` | En ambas | Una validación de registro económico con versión del esquema, alcance y resultado comprobables. |
| BR06 | brix seed validate y run validan y preparan datos mediante un driver. list consulta corridas y clean elimina las raíces registradas en su manifiesto. | Aislar el destino y verificar el contrato del driver. Separar la autorización de limpieza. | `packages/cli/seeding/engine.mjs` | En ambas | Un escenario con manifiesto de ejecución, destino y resultado por paso. Los reintentos se agrupan por caso. |
| BR07 | brix image intake y la skill brix-image-intake convierten una imagen local en datos estructurados y una cápsula Markdown mediante un driver explícito. | Verificar compatibilidad del equipo y permisos del archivo. El driver macOS Vision es específico de plataforma. | `packages/cli/image-intake/engine.mjs` | Solo referencia | Una operación de imagen con salida verificable. Correlacionar la skill y el comando para evitar duplicar el uso. |
| BR08 | agent-coordination.v1 expone start y step. Revisor y corrector usan sesiones distintas. Cada paso devuelve como máximo una intención. | Evaluar como planificador para Conductor. El consumidor controla permisos y ejecución. No se comprobó una integración activa. | `packages/cli/agent-coordination/index.mjs` | Solo referencia | Un ciclo de revisión con acción autorizada, evidencia de ejecución y resultado. Una intención aislada no acredita uso efectivo. |
| BR09 | Una cuvée combina componentes de vino. Aquí combina señales para recomendar proveedor, agente, modelo y esfuerzo a Barenboim. | Revisar recommend, snapshot, simulate y export. La telemetría parcial de Claude Code no equivale a facturación. El modo automático está desactivado. | `packages/cli/cuvee/cli.mjs` | Solo referencia | Una recomendación vinculada a la selección real. Separar la calidad de la recomendación del acierto de la tarea. |
| BR10 | brix-killer-questions convierte supuestos decisivos en preguntas refutables. | Probar con una hipótesis de migración. Requiere evaluación antes de su adopción. | `.agents/skills/brix-killer-questions/SKILL.md` | En ambas | Una pregunta vinculada a un supuesto concreto y a la decisión que podría cambiar. |
| BR11 | brix-llm-council produce un informe consultivo mediante revisiones independientes y síntesis. Su aprobación en la matriz incluye una excepción. | Requiere petición explícita, documento, pregunta y configuración. No equivale a una decisión ni al comando futuro. | `.agents/skills/brix-llm-council/SKILL.md` | En ambas | Un informe vinculado a la revisión del documento y la pregunta. La aceptación del código resultante no acredita la del informe. |
| BR12 | Las interfaces /idea y /council describen preparación de propuestas y revisión por archivo. | Evitar confundir los contratos previstos con comandos operativos o con el generador de SPEC.md. | `docs/commands.md` | En ambas | Una propuesta o un consejo producido por la interfaz prevista. Excluir el comando histórico que solo genera especificaciones. |
| BR13 | El modelo técnico previsto alimentará los escenarios económicos tras admitir una idea. | Definir supuestos y datos faltantes antes de convertir el diseño en una herramienta. | `docs/reference-architecture.md` | En ambas | Un modelo de arquitectura con supuestos explícitos y un escenario económico que lo consume. |

## Cellar

Bodega. Custodia el contexto del cliente y conduce sus proyectos graduados. Copia activa `adc53f0` y referencia `525e421`.

### Clasificación

| ID | Capacidad | Tipo | Estado | Procedencia | Fundamento |
|---|---|---|---|---|---|
| CE01 | Identidad y custodia | Plantilla | Experimental | Propia | Hay una plantilla manual de custodia. La portabilidad de la instancia sigue sin demostrar. |
| CE02 | Propuesta de idea | Plantilla | Experimental | Propia | Existe un documento reutilizable para propuestas. Falta evidencia de su uso habitual por el cliente. |
| CE03 | Escenarios FinOps | Plantilla | Experimental | Propia | Se dispone de una plantilla de escenarios. Su uso no acredita validación económica ni autorización. |
| CE04 | Contexto de iniciativa | Plantilla | Experimental | Propia | La plantilla se contrastó con un recorrido sintético. Falta validar su adopción operativa. |
| CE05 | Instrucciones locales | Plantilla | Experimental | Propia | Las instrucciones se pueden completar manualmente. Hay que verificar sus referencias desde cada producto. |
| CE06 | Conducción y memoria | Esquema | Diseño | Propia | El modelo define los estados y responsabilidades de la iniciativa. Su interfaz sigue en diseño. |
| CE07 | Recorrido sintético | Ejemplo | Experimental | Propia | El recorrido sintético cubre 28 campos. La verificación es documental y no demuestra una recuperación real. |
| CE08 | Portabilidad de la custodia | Regla | Diseño | Propia | Los criterios de conformidad están especificados. Faltan pruebas y adaptadores que los acrediten. |
| CE09 | Estado del portfolio | Código + Esquema | Diseño | Propia | Existe una demostración con sucesos simulados. Faltan fuentes autorizadas, aislamiento y publicación controlada por el cliente. |
| CE10 | Seguimiento de iniciativas agénticas | Código | Candidata | Propia | El piloto local de VCF-000 combina los reportes de Blends con el modelo de custodia de Cellar. Falta validar la asignación a Cellar y la identidad de las sesiones. |

### Aplicación y fuentes

| ID | Función | Qué comprobar en Conductor | Fuente | Presencia | Evidencia de uso propuesta |
|---|---|---|---|---|---|
| CE01 | Define una instancia, sus preferencias, responsables, referencias y recuperación. | Acordar las fuentes de cada cliente. No duplicar código, credenciales ni bases operativas. | `templates/cellar/README.md` | En ambas | Una instancia configurada a partir de la plantilla con referencias verificadas y titular identificado. |
| CE02 | Organiza el documento que precede a la revisión y al consejo. | Distinguir el borrador custodiado de la iniciativa admitida. | `templates/idea/README.md` | En ambas | Una propuesta que use la plantilla y tenga revisión identificada, aunque aún no esté admitida. |
| CE03 | Documenta supuestos, escenarios y decisión presupuestaria a partir de la arquitectura. | Preservar la decisión y sus referencias sin duplicar el registro económico. | `templates/finops/README.md` | En ambas | Un escenario económico documentado con la plantilla y enlazado a sus supuestos. |
| CE04 | Reúne la identidad, contexto, decisiones y evidencia de una idea o proyecto. | Comparar la revisión del formulario antes de usarlo. El ejemplo posterior cubre 28 campos conceptuales. | `templates/initiative/README.md` | En ambas | Una iniciativa con versión de plantilla y campos contrastados con el modelo adoptado. |
| CE05 | Prepara la entrada de contexto de los agentes desde la carpeta del proyecto. | Resolver marcadores y comprobar las referencias desde el destino, sin depender del directorio superior. | `templates/initiative/AGENTS.md` | En ambas | Una tarea que aplica las instrucciones locales verificables desde la carpeta del producto. Abrir el archivo no basta. |
| CE06 | El modelo distingue propuesta, idea y proyecto. Cellar conduce los proyectos graduados junto con el responsable de producto. | Mantener la continuidad de decisiones y relaciones entre productos. No presupone un servicio ejecutable. | `docs/initiative-model.md` | En ambas | Una transición de iniciativa respaldada por una decisión y por la revisión del trabajo afectado. |
| CE07 | La instancia de ejemplo representa documentalmente los 28 campos de la iniciativa. | Contrastar la cobertura y los campos faltantes. No acredita recuperación operativa. | `docs/examples/synthetic-journey/README.md` | Solo referencia | Una comprobación que reproduce el recorrido sintético. Separar la cobertura del ejemplo de los usos en proyectos reales. |
| CE08 | La conformidad E1 exige evidencia de un adaptador autorizado. E2 requiere al menos dos adaptadores independientes. | Probar aislamiento, recuperación e interrupciones antes de declarar portabilidad. No hay wizard ni exportador demostrados. | `docs/storage-independent-conformance.md` | Solo referencia | Un ensayo autorizado con adaptador, versión, restauración y comprobaciones de aislamiento identificados. |
| CE09 | Presentar al cliente los cambios e incidentes de su portfolio en una línea de tiempo vertical. | Verificar alcance, autorización, actualización y aislamiento antes de compartir cada comunicación. | VCF/docs/architecture/portfolio-status.md | Marco | Una comunicación aprobada y visible en el portfolio correcto, identificada por suceso y revisión. |
| CE10 | Mostrar el avance ponderado de iniciativas, tareas y subtareas durante su ejecución. | Verificar la revisión, el alcance autorizado y la evidencia antes de validar. La aceptación requiere una decisión humana. | VCF/docs/architecture/vcf-000.md | Marco | Una transición de tarea vinculada a una sesión y a una revisión del trabajo. |

Fuente canónica de identificadores y clasificación. La [matriz](capability-migration.md) define la migración.
