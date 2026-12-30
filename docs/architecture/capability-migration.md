# Capacidades y backlog de migración de VCF

Propuesta de trabajo · 22 de diciembre de 2026 · Sin ejecución

Antes de cada lote, Conductor coordina la revisión de las fuentes, el propietario y los efectos. **Reutilizar** significa conservar una pieza existente sin cambiarla, incluso si su uso es opcional. **Adaptar** requiere ajustar el método, configuración o prueba al cliente. **Construir** señala una pieza faltante en las fuentes revisadas. Comprobar primero si el cliente ya la tiene.

Las decisiones corresponden al uso propuesto en la migración. No certifican disponibilidad. Las revisiones de [Blends](https://github.com/denispaiva/blends), [Brix](https://github.com/denispaiva/brix), [Cellar](https://github.com/denispaiva/cellar) y [VCF](https://github.com/denispaiva/vcx) coinciden con las referencias principales públicas comprobadas en el corte. Las copias de trabajo son anteriores. No activar capacidades de otra revisión sin verificar compatibilidad.

## Cómo avanzar

1. **P0.** Proteger el origen. Comenzar por G01 y T01. El inventario y el respaldo verificable preceden a cualquier traslado.
2. **P1.** Reconstruir el marco en aislamiento. G02 solo es necesario para automatizar la coordinación. La alternativa manual en Conductor debe conservar autorizaciones y evidencia.
3. **P2 y P3.** Probar PortfolioB antes de PortfolioA. Aplicar P4 al piloto y confirmar H41 antes de iniciar P3. El cliente controla las decisiones técnicas de CI/CD.
4. **P4 y P5.** Repetir G05 para cada lote. Observar el destino antes de G06. El informe de retiro no concede permiso de borrado.

**BR12 y BR13 quedan diferidas.** Las interfaces conversacionales y la generación automática de arquitectura no son requisitos de migración. Sus tareas vinculadas documentan la decisión de alcance. Los seis entregables G01 a G06 son propuestas de trabajo, no seis servicios nuevos. El método, las plantillas y los casos de prueba pueden ser suficientes.

## Roadmap de Pruina

**Pendiente de implementación.** Conductor coordinará la captura automática durante el ciclo de cada tarea. El medidor manual de macOS sirve de referencia inicial. Antes de construir un recolector, se revisarán los eventos y permisos disponibles.

| Prioridad | Trabajo previsto | Evidencia |
|---|---|---|
| P0 | R01 · Revisar señales, permisos y coste del muestreo. | Inventario de lo reutilizable y de lo que falta. |
| P1 | R02 y R03 · Capturar y conservar las series de disco, CPU, RAM y procesos. | H11 · Pruebas de cierre, cancelación y reinicio. |
| P2 | R04 y R05 · Ensayar en PortfolioB el desglose y la navegación por período. | Cliente → portfolio → producto → tarea, con trazabilidad por ejecución. |
| P3 | R06 · Probar concurrencia entre productos en PortfolioA. | H31 · Conciliación de totales y separación entre clientes. |

El histórico será local y privado. El piloto deberá determinar la frecuencia, la retención y el límite de espacio según el coste observado. Cada lectura distinguirá el consumo atribuido, compartido y sin atribuir. La cobertura indicará cuántas muestras previstas se obtuvieron. Una interrupción quedará visible como un intervalo sin datos.

## Clasificación adoptada

El catálogo de capacidades mantiene la definición de cada filtro y la justificación por ID. Producto, tipo, estado, procedencia, migración, presencia, categoría, calificación y ranking se interpretan por separado. Esta matriz mantiene la decisión de migración. No cambia el estado de madurez al cerrar una tarea ni al modificar el puntaje. Si una capacidad reúne varios tipos, se cuenta una sola vez por ID.

Ejemplos del corte actual. BL07 es una regla en piloto, con adaptación prevista. BR10 es una skill candidata de origen externo adaptada por Brix. BR11 es una skill experimental de adaptación interna, reutilizable con sus condiciones de autorización. La excepción de admisión se conserva por separado. BR07 reúne código y skill. Para comparar usos se distingue qué artefacto se aplicó y se evita una doble puntuación de la misma tarea.

## Correspondencia de capacidades

BL corresponde a Blends, la mezcla de métodos que guía las ideas. BR corresponde a Brix, la escala del mosto que inspira los instrumentos técnicos. CE corresponde a Cellar, la bodega que custodia proyectos y memoria. T indica tarea, H indica hito y G identifica un entregable propuesto. Cada capacidad tiene una decisión principal y puede participar en varias prioridades.

| ID | Capacidad | Decisión | Tareas e hitos | Aplicación y límite |
|---|---|---|---|---|
| BL01 | Admisión de ideas | Reutilizar | T02 H00 | Separar propuestas de iniciativas aceptadas antes del inventario. Conservar decisión y versión. |
| BL02 | Reanudación del ingreso | Adaptar | G01 G05 R03 | Aplicar el caso de interrupción a un lote. Reanudar dos veces sin duplicar registros. |
| BL03 | Graduación de ideas | Reutilizar | T09 H10 | Reconstruir el marco sin graduar proyectos. Conservar el punto de decisión para extracciones futuras. |
| BL04 | Arquitectura y FinOps | Reutilizar | T07 H00 | Presupuestar la coexistencia por volumen y duración. Adjuntar supuestos sin autorizar gasto. |
| BL05 | Roles y planes | Adaptar | T01 T02 G01 H00 H40 H41 H42 R01 R04 | Añadir al plan de cada lote el escritor autorizado, revisor y responsable del retorno. |
| BL06 | Rigor proporcional | Reutilizar | T01 T10 H20 T16 H50 | Dimensionar la revisión por impacto. Exigir prueba de retorno antes de cambiar la autoridad. |
| BL07 | Vendimia · planificación | Adaptar | T11 T12 T13 H30 | Limitar el piloto a PortfolioA. Separar las pruebas autónomas de las decisiones que esperan al responsable del producto. |
| BL08 | Progreso de sesiones | Adaptar | G02 T15 T16 H40 H41 H42 T19 H50 R02 H11 R05 | Distinguir reportes de sesión, evidencia y aceptación. Una sesión solo propone pasar a revisión. |
| BL09 | Integración y entrega | Adaptar | T03 T04 T05 T06 T10 G03 H20 | Confrontar las reglas con plataforma, runners, ambientes y excepciones del cliente. Separar compilación de despliegue. |
| BL10 | Secretos antes del commit | Reutilizar | T04 T09 H10 | Confirmar instalación del hook en cada clon autorizado y probarlo con datos ficticios. |
| BL11 | Secretos en integración | Adaptar | T03 T05 T10 H20 | Validar los disparadores en el proveedor elegido. Registrar el control equivalente si el cliente no usa GitHub Actions. |
| BL12 | Barenboim · resolución de modelos | Reutilizar | T01 T15 | Preservar la política de modelos de cada instancia. Verificar que la mudanza no cambia proveedor ni autorizaciones. |
| BL13 | Convenciones, seguridad y skills | Adaptar | T01 T04 T15 | Contrastar reglas heredadas con controles disponibles. Registrar las referencias al precursor que deben sustituirse. |
| BR01 | Evaluación de herramientas | Reutilizar | T01 T04 | Reutilizar evaluaciones vigentes de herramientas. Si hay una nueva, separar la puntuación de la decisión humana. |
| BR02 | De notas a especificación | Reutilizar | T09 H10 | Conservar el generador de especificaciones como capacidad opcional. Verificar su configuración sin enviar contenido a Gemini. |
| BR03 | Extracción de repositorios | Reutilizar | T02 T09 | Reservar la extracción para una futura división autorizada. En esta migración conservar los repositorios completos. |
| BR04 | Scaffolding de CI | Adaptar | T06 T10 G03 | Comparar el workflow generado con el personalizado en aislamiento. No escribir sobre el archivo del cliente. |
| BR05 | Validación FinOps | Reutilizar | T07 H30 T19 | Comparar registros y totales FinOps antes y después. Investigar cualquier diferencia antes de cerrar el lote. |
| BR06 | Escenarios de prueba | Adaptar | T11 T12 T13 G04 H30 H11 R06 H31 | Usar un driver aislado y escenarios autorizados. Comprobar puntuación, permisos y catálogo según los contratos vigentes. |
| BR07 | Imágenes de sesión | Adaptar | T15 T18 | Comprobar el driver de imágenes en el segundo equipo si el flujo lo requiere. Ofrecer una alternativa manual si falta. |
| BR08 | Coordinación de agentes | Construir | G02 T16 H40 | Falta vincular las intenciones del planificador con Conductor, las autorizaciones y los puntos de reanudación del lote. |
| BR09 | Cuvée · optimización de IA | Adaptar | T01 T15 | Resolver adaptadores y política local antes de recomendar modelos. Tratar señales ausentes como desconocidas. |
| BR10 | Preguntas críticas | Adaptar | T01 T10 | Evaluar la candidata con la hipótesis de independencia de PortfolioB. La decisión sigue en manos del cliente. |
| BR11 | Consejo de revisión | Reutilizar | T01 H00 | Reservar el consejo para revisiones solicitadas. Documentar alcance y autorización antes de compartir un archivo. |
| BR12 | Propuesta y consejo por comandos | Construir | T09 | Diseñar y probar /idea y /council solo si se pide la interfaz conversacional. Diferirla fuera del camino crítico. |
| BR13 | Arquitectura de referencia | Construir | T07 | Falta automatizar la generación del modelo de arquitectura. Usar escenarios manuales en P0 y diferir el generador. |
| CE01 | Identidad y custodia | Adaptar | T02 G01 T18 H50 R01 R03 R04 H31 | Asignar identidad, titular y fuente por cliente y portfolio. Resolver Solera sin duplicar estado compartido. |
| CE02 | Propuesta de idea | Reutilizar | T02 H00 | Preservar borradores íntegros y registrar la revisión de origen sin admitirlos como iniciativas nuevas. |
| CE03 | Escenarios FinOps | Reutilizar | T07 H00 | Documentar escenarios con el formato vigente e identificar la aprobación independiente del presupuesto. |
| CE04 | Contexto de iniciativa | Adaptar | T10 T11 T12 T13 G04 H20 H30 R04 R06 | Añadir versiones, contratos y referencias autorizadas por producto. Probar la recuperación parcial. |
| CE05 | Instrucciones locales | Adaptar | T09 T10 T15 H10 H41 | Resolver instrucciones desde cada producto y validar que no dependan de rutas heredadas del marco. |
| CE06 | Conducción y memoria | Adaptar | G02 T16 H40 H41 H42 T19 H50 R02 R03 H11 R05 H31 | Registrar quién recibe la escritura y qué evidencia permite revertirla. Conservar una única decisión por transición. |
| CE07 | Recorrido sintético | Reutilizar | G05 T18 R06 | Reutilizar los 28 campos del caso sintético como referencia documental. Verificar los valores restaurados. |
| CE08 | Portabilidad de la custodia | Construir | G01 G05 G06 T16 T18 H40 H41 H42 T19 H50 | Faltan pruebas reproducibles de recuperación, aislamiento y reversión por adaptador. No declarar portabilidad general por probar un único equipo. |
| CE09 | Estado del portfolio | Construir | S01 S02 H32 | Reutilizar el historial autorizado de Cellar y preparar una vista independiente por cliente con cambios e incidentes. |
| CE10 | Seguimiento de iniciativas agénticas | Construir | VCF-000 | Validar el piloto con BL08 y CE06. Conservar la distinción entre el avance estimado y la aceptación del trabajo. |

## Roadmap y backlog inicial

Las prioridades indican orden de revisión. Cada hito exige evidencia humana. Las referencias de trabajo se conservan al cambiar el título en el panel. Las modificaciones del navegador no alteran esta matriz de partida.

| ID | Prioridad | Trabajo | Capacidades |
|---|---|---|---|
| T01 | P0 | Revisar capacidades existentes en Conductor | BL05 BL06 BL12 BL13 BR01 BR09 BR10 BR11 |
| T02 | P0 | Inventariar repositorios, worktrees y escritores | BL01 BL05 BR03 CE01 CE02 |
| T03 | P0 | Identificar la plataforma de CI/CD y la decisión del cliente | BL09 BL11 |
| T04 | P0 | Verificar runners, etiquetas, permisos y rutas | BL09 BL10 BL13 BR01 |
| T05 | P0 | Mapear etapas, ambientes y promociones | BL09 BL11 |
| T06 | P0 | Contrastar scaffolding y personalizaciones | BL09 BR04 |
| T07 | P0 | Probar respaldo, retorno y espacio por volumen | BL04 BR05 BR13 CE03 |
| G01 | P0 | Completar el diagnóstico de rutas, escritores y espacio | BL02 BL05 CE01 CE08 |
| H00 | P0 | Diagnóstico aceptado y trabajo protegido | BL01 BL04 BL05 BR11 CE02 CE03 |
| T09 | P1 | Reconstruir los cuatro repositorios del marco en aislamiento | BL03 BL10 BR02 BR03 BR12 CE05 |
| G02 | P1 | Probar el enlace entre Conductor y el planificador de Brix | BL08 BR08 CE06 |
| H10 | P1 | Primera tarea sin datos del cliente | BL03 BL10 BR02 CE05 |
| T10 | P2 | Confirmar independencia de PortfolioB y ensayar la web sin despliegue | BL06 BL09 BL11 BR04 BR10 CE04 CE05 |
| G03 | P2 | Preparar una prueba aislada del pipeline de PortfolioB | BL09 BR04 |
| H20 | P2 | Piloto de PortfolioB validado en aislamiento | BL06 BL09 BL11 CE04 |
| T11 | P3 | Verificar ProductoD con datos sintéticos | BL07 BR06 CE04 |
| T12 | P3 | Validar identidad y etiquetas con ProductoB | BL07 BR06 CE04 |
| T13 | P3 | Confirmar el contrato con ProductoC | BL07 BR06 CE04 |
| G04 | P3 | Completar las pruebas de contratos de PortfolioA | BR06 CE04 |
| H30 | P3 | Recuperación parcial y conjunta de PortfolioA validada | BL07 BR05 BR06 CE04 |
| T15 | P4 | Revisar worktrees y probar herramientas por lote | BL08 BL12 BL13 BR07 BR09 CE05 |
| T16 | P4 | Ensayar CoLiving, corte y retorno con cambios posteriores | BL06 BL08 BR08 CE06 CE08 |
| T18 | P4 | Probar recuperación en otro equipo físico | BR07 CE01 CE07 CE08 |
| G05 | P4 | Preparar el ensayo de CoLiving y restauración por lote | BL02 CE07 CE08 |
| H40 | P4 | Corte del marco verificado | BL05 BL08 BR08 CE06 CE08 |
| H41 | P4 | Corte del piloto PortfolioB verificado | BL05 BL08 CE05 CE06 CE08 |
| H42 | P4 | Corte de PortfolioA verificado | BL05 BL08 CE06 CE08 |
| T19 | P5 | Revisar actividad y vínculos tras el período de observación | BL08 BR05 CE06 CE08 |
| G06 | P5 | Preparar el informe de retiro sin borrado | CE08 |
| H50 | P5 | Decisión de retiro documentada por separado | BL06 BL08 CE01 CE06 CE08 |
| R01 | P0 | Revisar eventos de Conductor y el medidor manual | BL05 CE01 |
| R02 | P1 | Capturar disco, CPU, RAM y procesos automáticamente | BL08 CE06 |
| R03 | P1 | Conservar el histórico local y controlar su tamaño | BL02 CE01 CE06 |
| H11 | P1 | Captura e histórico verificados en aislamiento | BL08 BR06 CE06 |
| R04 | P2 | Atribuir consumo por cliente, portfolio, producto y tarea | BL05 CE01 CE04 |
| R05 | P2 | Explorar el histórico desde el panel privado de Pruina | BL08 CE06 |
| R06 | P3 | Contrastar el desglose entre productos de PortfolioA | BR06 CE04 CE07 |
| H31 | P3 | Desglose y privacidad validados en el piloto | BR06 CE01 CE06 |
| S01 | P1 | Definir el registro de cambios e incidentes por portfolio | CE09 |
| S02 | P2 | Ensayar la página de estado de PortfolioB con comunicaciones autorizadas | CE09 |
| H32 | P3 | Página de estado validada en dos portfolios | CE09 |

## Entregables propuestos

Los responsables son roles sugeridos. Para cada entrega, contrastar lo ya construido, adjuntar evidencia del resultado y justificar si se resuelve reutilizando algo existente.

| ID | Responsable propuesto | Alcance | Criterio de aceptación |
|---|---|---|---|
| G01 | Responsable del entorno | Revisar primero scripts/health.py y el inventario actual. Añadir únicamente lo que falte para relacionar directorios Git comunes, trabajos externos y pico de almacenamiento por volumen. | Una copia sin dueño, un volumen ausente o espacio insuficiente bloquean el lote. La simulación no escribe en los entornos. |
| G02 | Integración de VCF | Después del diagnóstico, contrastar el adaptador existente con agent-coordination.v1. Si falta, preparar un adaptador mínimo con un escenario simulado. Mantener coordinación manual si no se automatiza. | Una autorización vencida detiene el paso. Una interrupción no duplica acciones y el resultado queda en revisión hasta la decisión humana. |
| G03 | Responsable de PortfolioB | Tras confirmar la independencia de PortfolioB y la política de CI/CD, completar solo la prueba que falte para comparar plantilla y configuración efectiva. | La compilación local conserva personalizaciones y no promueve artefactos, usa secretos reales ni escribe en PortfolioA. |
| G04 | Equipo del portfolio | Tras aceptar el corte de PortfolioB, completar los casos ausentes con drivers de prueba. Separar relaciones obligatorias, opcionales y previstas. | Una cata reproduce su puntuación, se rechaza un acceso indebido y el catálogo se verifica solo si existe el contrato. PortfolioB permanece intacto. |
| G05 | Custodia del cliente | Antes de cada corte, ensayar interrupción, diferencial y retorno con datos sintéticos. Registrar aparte la prueba en otro equipo físico. | Se conserva un cambio posterior al corte, nunca hay dos escritores y se restaura sin cruzar clientes. Un solo adaptador no acredita E2. |
| G06 | Responsable del lote | Tras observar el lote, consolidar accesos residuales, evidencia de restauración, vínculos Git y espacio recuperable en el registro existente. | Excluir copias únicas y vínculos activos. Presentar candidatos y bloqueos sin borrar nada. La decisión final se registra por separado. |
| R01 | Responsable de integración | Después de T01 y G01, identificar eventos de inicio, ejecución, cancelación y cierre, permisos, identificadores y límites de medir por directorio. | Una tarea de prueba documenta señales disponibles, huecos y coste de medición. Si falta una señal se registra el bloqueo. |
| R02 | Integración con Conductor | Tras R01, usar el ciclo de tarea para tomar muestras al inicio, a intervalos configurables y al terminar o cancelar. Medir disco con menor frecuencia y separar capacidad del equipo de uso atribuido. | Una ejecución y una cancelación generan series fechadas por instancia y ejecución sin intervención del PO. Las muestras fallidas figuran como ausentes. Al cerrar cesa el muestreo. |
| R03 | Custodia de datos | Tras R02, persistir identificadores, fecha UTC, unidades, intervalo, calidad y valores. Aislar por cliente, deduplicar reintentos y configurar retención, agregación y límite de espacio. | Un reinicio conserva las series sin duplicarlas. Una prueba sintética verifica expiración, límite y aislamiento. El historial excluye comandos, rutas privadas y secretos. |
| H11 | Responsable de la prueba | Validar R02 y R03 sin datos de clientes antes del piloto. | Adjuntar evidencia de ejecución, cancelación, reinicio y huecos detectados con el coste del muestreo. |
| R04 | Responsable del piloto | Tras H11, ensayar en PortfolioB la asociación de ejecuciones con procesos hijos y espacios de trabajo mediante identificadores estables. Separar recursos compartidos y sin atribución. | Dos tareas concurrentes y un proceso compartido se cuentan una sola vez por muestra. Los subtotales y el remanente concilian con la instancia. Una ruta ambigua queda sin atribuir. |
| R05 | Interfaz de Pruina | Tras R04, filtrar por período y navegar de cliente a portfolio, producto y tarea. Mostrar CPU media ponderada por tiempo, RAM y procesos máximos, ocupación final y variación de disco. | El detalle reproduce las muestras de PortfolioB con unidades y cobertura. Los huecos se distinguen del cero y el sitio público queda sin lecturas. |
| R06 | Responsable del portfolio | Tras R05 y H41, probar dos productos simultáneos, reintentos y un segundo cliente sintético sin mezclar sus datos. | Los totales por instante concilian sin sumar picos independientes ni acumular ocupaciones de disco. Se verifica aislamiento entre clientes y ausencia de doble conteo. |
| H31 | Responsable del piloto | Revisar R04 a R06 con resultados de PortfolioB y PortfolioA. | Vincular evidencia de navegación por los cuatro niveles, conciliación, cobertura y aislamiento. Documentar límites pendientes antes de extender el piloto. |
| S01 | Responsable del portfolio | Revisar con Conductor las fuentes existentes y definir identificador, hora, producto, impacto, estado, audiencia y próxima actualización. | Un cambio y un incidente conservan todas sus actualizaciones y rectificaciones sin publicar borradores. |
| S02 | Responsable de comunicación | Tras S01, alimentar la línea de tiempo con sucesos aprobados. Aislar los datos antes de entregarlos y marcar las lecturas vencidas. | Verificar orden, filtros, estado sin datos y cierre. Un usuario de otro cliente no puede recuperar los sucesos ni acceder con un enlace directo. |
| H32 | Responsable del cliente | Probar PortfolioB y PortfolioA después de S02 y documentar la aprobación de la audiencia. | Adjuntar evidencia de continuidad entre avisos, separación de portfolios y ausencia de información privada en los datos entregados. |

## Revisiones y procedencia

El ID conserva la identidad de la capacidad. La revisión corresponde al último cambio de la fuente indicada en Git, con fecha del commit. No equivale a la fecha de despliegue. Una versión de paquete, contrato o esquema no es una versión propia de la skill. Cuando no hay versión declarada, utilizar su ID y revisión. Si hay cambios locales posteriores sin commit, marcar el uso como local y excluirlo de las comparaciones entre revisiones publicadas.

| ID | Versión declarada o componente | Fecha de fuente | Revisión | Skill | Fecha de skill | Revisión de skill |
|---|---|---|---|---|---|---|
| BL01 | Ciclo de ideas 2.0.0 | 2026-12-12 | ba62e530b56811586e666570c2f7ef53c2167cd1 | — | — | — |
| BL02 | Sin versión declarada | 2026-12-13 | 34a2864c14675af0fc66dfee82d8567ce15fc159 | — | — | — |
| BL03 | Sin versión declarada | 2026-12-12 | ba62e530b56811586e666570c2f7ef53c2167cd1 | — | — | — |
| BL04 | Sin versión declarada | 2026-11-10 | 2c11a6f930a213714019b8325d8a31da59007e58 | — | — | — |
| BL05 | Esquema 1.8.0 | 2026-11-10 | 2c11a6f930a213714019b8325d8a31da59007e58 | — | — | — |
| BL06 | Estándar 1.1.0 | 2026-12-12 | ba62e530b56811586e666570c2f7ef53c2167cd1 | — | — | — |
| BL07 | Piloto 0.2.0 | 2026-11-23 | b8f768d3b50126d4a712092c582f7e189c4f5db6 | — | — | — |
| BL08 | Estándar 0.1.0 | 2026-12-13 | 59603c6803532df1ec7654414436bf1d229ed084 | — | — | — |
| BL09 | Sin versión declarada | 2026-12-12 | ba62e530b56811586e666570c2f7ef53c2167cd1 | — | — | — |
| BL10 | Sin versión declarada | 2026-11-16 | a32f1d7f210c2821df6d1ba4b22842326b298e72 | — | — | — |
| BL11 | Sin versión declarada | 2026-11-17 | 50f8722718b6556e7bb4cf202fbba137449651cc | — | — | — |
| BL12 | Sin versión declarada | 2026-12-12 | 25e3cb66edc119a8ad49450532571ff396274de8 | — | — | — |
| BL13 | Sin versión declarada | 2026-12-13 | bc9b9c7c847f685fb299e15090c65d32e3710947 | — | — | — |
| BR01 | CLI 0.1.0 · Fórmula 1.6.0 | 2026-11-16 | 9eafbf198203fa7c6ef3460de84f3973fa2ef162 | — | — | — |
| BR02 | CLI 0.1.0 | 2026-10-11 | 6223108c1d3bc2a53eedf786d4407458373cad4b | — | — | — |
| BR03 | CLI 0.1.0 | 2026-09-13 | 573733a748ffcfb417cbf4ee0d916ba87aaffb11 | — | — | — |
| BR04 | CLI 0.1.0 | 2026-11-09 | 1c42c2dc8008865edf3e265a38687ab4a4e2bee6 | — | — | — |
| BR05 | CLI 0.1.0 · Esquema contable 1.6.0 | 2026-11-11 | a648ff8161d969c4831c27b1e12f18107bb04c6d | — | — | — |
| BR06 | CLI 0.1.0 · Escenario v2 y manifiesto v1 | 2026-10-10 | f7b3745736c536ad40f0fd354db154a7189c7a1e | — | — | — |
| BR07 | CLI 0.1.0 · Esquema de imagen 1.0.0 | 2026-12-12 | 1eedd1c7a033accb462bd3341441ea99ac29e3f9 | brix-image-intake | 2026-12-12 | a914ea54419bb38d1098524016b0c003df4e5bec |
| BR08 | CLI 0.1.0 · agent-coordination.v1 | 2026-12-14 | 2ccf2820f26615a9eb0d3809403e77748b648370 | — | — | — |
| BR09 | CLI 0.1.0 · Contratos Cuvée v1 | 2026-12-15 | b516e1732000cc0e1f2bd1a2ff303808999d3a7f | — | — | — |
| BR10 | Sin versión declarada | 2026-11-09 | b39b80b900e60f2a96f5887edbd61da72d55f02b | brix-killer-questions | 2026-11-09 | b39b80b900e60f2a96f5887edbd61da72d55f02b |
| BR11 | Sin versión declarada | 2026-11-09 | b39b80b900e60f2a96f5887edbd61da72d55f02b | brix-llm-council | 2026-11-09 | b39b80b900e60f2a96f5887edbd61da72d55f02b |
| BR12 | Sin versión declarada | 2026-11-10 | ed5077a1890190da5a8f5e9ff2d6a262496272eb | — | — | — |
| BR13 | Sin versión declarada | 2026-11-10 | ed5077a1890190da5a8f5e9ff2d6a262496272eb | — | — | — |
| CE01 | Sin versión declarada | 2026-10-31 | 5b161f87284ae11af0252b79ce30395c9282b457 | — | — | — |
| CE02 | Sin versión declarada | 2026-11-08 | 0b0375eafeea6fb2d06c9f0c49f58f6912290308 | — | — | — |
| CE03 | Sin versión declarada | 2026-10-31 | 5b161f87284ae11af0252b79ce30395c9282b457 | — | — | — |
| CE04 | Sin versión declarada | 2026-12-12 | 6768c23dbd086f30f7b7dd3fc42ecf07e43390ff | — | — | — |
| CE05 | Sin versión declarada | 2026-10-31 | 5b161f87284ae11af0252b79ce30395c9282b457 | — | — | — |
| CE06 | Sin versión declarada | 2026-12-13 | 4d54538c99a9015a1de40c730add1fd110621ffa | — | — | — |
| CE07 | Sin versión declarada | 2026-12-13 | a5a209771be57c4689bf9979bf2c3c6b3713901b | — | — | — |
| CE08 | Sin versión declarada | 2026-12-13 | 4d54538c99a9015a1de40c730add1fd110621ffa | — | — | — |
| CE09 | Diseño local | 2026-12-22 | — | — | — | — |
| CE10 | Piloto local 0.1 | 2026-12-22 | — | — | — | — |

## Origen de las skills

| ID | Procedencia | Personalización | Fuente pública |
|---|---|---|---|
| BR07 | Creación de Brix | Procesa imágenes locales a través de un driver explícito. La skill se desarrolló para Brix y el driver de macOS es opcional. | https://github.com/denispaiva/brix/blob/43d74a319530f2060c019b648d70583fb22742bf/docs/superpowers/specs/2026-12-12-image-intake-design.md |
| BR10 | Adaptación de una skill pública | Basada en identify-assumptions-new de Pawel Huryn, bajo MIT, revisión 2a12295. Brix hizo opcionales las categorías y añadió una decisión afectada, evidencia y criterios observables. | https://github.com/phuryn/pm-skills/blob/2a12295a7717569baa7be181b4cfebe3ca38a6bb/pm-product-discovery/skills/identify-assumptions-new/SKILL.md |
| BR11 | Adaptación interna con referencia pública | Consejo basado en el comando /council del precursor, revisión de archivo f9237df del 11 de octubre de 2026. Se inspira en LLM Council de Andrej Karpathy sin copiar su código. Brix acota el documento y pregunta, las fuentes, el límite de invocaciones y la revisión cruzada. | https://github.com/karpathy/llm-council |

## Calificación interna propuesta

La puntuación de uso mide el resultado de una revisión concreta en tareas comparables. Es independiente de la evaluación técnica de herramientas de Brix. La versión inicial de la fórmula se propone para debate. El sitio todavía no recoge resultados reales.

### Simulador de 90 días

<div id="scoreLab"></div>

### Una tarea, un resultado

Contar una vez por cliente, proyecto, tarea, capacidad y revisión evaluada. Los reintentos y correcciones del mismo encargo forman parte del caso inicial. Un cambio de alcance acordado abre otra tarea. Si se cambia de versión para rescatar un fallo, registrar ese fallo en la versión original y separar el rescate del ranking para evitar doble conteo.

- **A · Aceptación directa.** El Product Owner humano acepta la primera entrega sin correcciones atribuibles a la capacidad. Vale 1.
- **C · Aceptación corregida.** El PO acepta tras una o más correcciones o reintentos atribuibles. Vale 0,5. Registrar también cuántas correcciones hubo.
- **F · Fallo o rechazo.** El PO rechaza el resultado o se confirma un fallo terminal atribuible a esa revisión. Vale 0.
- **Pendientes.** Sin decisión o con causa incierta, quedan visibles y fuera del cálculo. Un agente no puede autoaceptar su trabajo. Registrar por separado cancelaciones y fallos ajenos confirmados.

### Cálculo y comparabilidad

Con N = A + C + F, el resultado observado es 100 × (A + 0,5 × C) / N. Para ordenar, proponemos **100 × (A + 0,5 × C + 5) / (N + 10)**. Es un promedio ponderado del resultado observado y una referencia neutral de 50 puntos con peso de diez casos. Mostrar enteros y conservar el valor sin redondear para ordenar.

La evidencia pesa N / (N + 10). A igualdad de calidad por encima de 50, el uso repetido eleva la puntuación. Si la calidad está por debajo de 50, más usos confirman el mal resultado. Con pocos datos, el ajuste puede esconder malos resultados. Mostrar siempre los fallos y las tasas originales. Un incidente crítico abierto requiere revisión independiente.

### Cuándo cambia

Recalcular tras cada cierre o rectificación y a diario al vencer los casos de la ventana móvil de 90 días. Usar la fecha de cierre original, sin rejuvenecer un caso por editarlo. Al cambiar de revisión, conservar el histórico separado. Reiniciar la serie para la nueva versión. Si cambia la fórmula, recalcular los comparables bajo la misma regla y conservar la versión aplicada.

Con cero cierres, mostrar **Sin evaluar**. Con menos de diez cierres o menos del 80 % de casos resueltos, mostrar **Provisional** fuera del ranking. Para el ranking entre proyectos, exigir además dos proyectos con cierres y comparar tareas de tipo y dificultad semejantes. En empate, priorizar menor proporción de fallos y después mayor número de cierres. La cobertura usa los cierres de la ventana y los pendientes abiertos, incluidos los antiguos.

### Evidencia pendiente

Falta acordar cómo registrar cada uso con su identificador, revisión, proyecto, clase de tarea, fechas, decisión humana, correcciones, causa de fallo y referencia a evidencia. El registro debe quedar bajo control del cliente. Un enlace con el backlog indica pertinencia, no uso ni aprobación. El simulador no persiste datos ni altera la clasificación de migración.

### Puesto por categoría

La ficha muestra la puntuación y el puesto relativo como una pareja. Por ejemplo, **89/100 · #1 de 4 en Skills VCF**. Un resultado provisional, un grupo con menos de dos candidatos comparables o la ausencia de evidencia se muestra como **Sin puesto**.

La categoría depende del artefacto evaluado. Las skills propias y las adaptaciones mantenidas por el marco compiten en **Skills VCF**. Las distribuciones externas utilizadas sin cambios compiten en **Skills públicas**. Que un repositorio sea público no cambia la autoría de la adaptación. Para las demás capacidades se proponen grupos de herramientas, métodos, plantillas y ejemplos. Las capacidades en diseño no compiten hasta tener uso efectivo comparable.

En cada categoría se considera la revisión vigente de cada candidato para el mismo período y clase de tarea, bajo el mismo alcance autorizado del cliente. Una revisión anterior permanece en el histórico. El puesto es uno más el número de candidatos que la superan. Si persiste el empate tras comparar puntuación, fallos y volumen, comparten el puesto. El denominador incluye solo candidatos elegibles. Cambia si entran o salen candidatos, incluso con una puntuación individual estable.

En el simulador, los tres pares ficticios tienen 40 tareas cerradas cada uno. Se supone cobertura completa, varios proyectos y dificultad equivalente. El ejemplo solo permite explorar la fórmula. No representa observaciones de clientes.

Esta matriz es la fuente del backlog y los hitos iniciales. Las fichas y el roadmap son vistas derivadas. El [catálogo](product-capabilities.md) define IDs y clasificación.
