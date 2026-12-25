# Captura de uso y acierto en VCF

Propuesta para revisión · 22 de diciembre de 2026 · Sin captura activa

## Una tarea, varias señales

**Crianza** evoca la maduración del vino. Su misión en VCF es convertir experiencia operativa en mejoras verificables. Propongo ampliar sus registros privados para medir el uso efectivo de cada capacidad y reconocer decisiones que el Product Owner (PO) ya toma. El PO conserva su flujo normal, sin formulario, etiqueta, puntuación ni mensaje adicional.

Separar tres medidas. **Uso** indica que se aplicó una capacidad concreta. **Resultado técnico** indica si produjo lo esperado según una comprobación aplicable. **Aceptación humana** indica si el PO aceptó ese resultado. Que algo compile, se fusione o pase un plazo sin objeciones no demuestra las tres cosas.

## Recorrido de una entrega

| Momento | Captura automática propuesta | Si falta evidencia |
|---|---|---|
| Inicio | Conductor, el coordinador, propaga la tarea y revisión existentes desde su contexto de trabajo. Fuera de Conductor, el adaptador del proyecto resuelve la misma identidad desde el flujo local o de CI. | Si varias tareas comparten rama, no adivinar por proximidad. Dejar la observación sin asignar. |
| Uso | La herramienta o el adaptador de ejecución registra ID, versión efectiva, intento y referencia al resultado. Distinguir arranque, finalización y fallo. | Una búsqueda, lectura de instrucciones o declaración de un agente es un indicio. No acredita aplicación. |
| Validación | Vincular una prueba independiente o el artefacto verificable al criterio de la tarea y a la revisión exacta. | Una prueba global fallida no identifica al causante. Separar fallos de entorno, permisos o infraestructura. |
| Decisión | Leer una aprobación, solicitud de cambios, rechazo o reapertura ya emitidos por una identidad humana autorizada sobre el resultado. Usar el registro de decisiones si el trabajo no tiene PR. | Una aprobación de un bot, una revisión técnica sin autoridad de PO o una decisión sobre otra revisión dejan la aceptación pendiente. |
| Reconciliación | Consolidar al cerrar el trabajo, al llegar nueva evidencia y durante el siguiente ciclo habitual de Crianza. Corregir el caso existente si cambia la decisión. | Si el adaptador no está disponible, indicar falta de cobertura y reintentar en el próximo ciclo. No frenar la entrega ni solicitar otra decisión al PO. |

## Independencia del agente

El punto común es el resultado del trabajo. Instrumentar primero el comando, la función o el flujo que lo produce. Usar los eventos específicos de los agentes como complemento. Una tarea puede comenzar en Claude Code, continuar en Codex y terminar en CI sin convertirse en tres casos distintos.

| Tipo de capacidad | Evidencia mínima de uso | Qué se puede evaluar |
|---|---|---|
| Comando, API o herramienta | Ejecución identificada por su invocador, revisión y salida o fallo verificado. | Resultado técnico por operación. Aceptación humana si el entregable tiene decisión atribuible. |
| Skill de instrucciones | Invocación registrada y evidencia de aplicación ligada al entregable. Una carga por sí sola solo indica disponibilidad. | Calidad de la salida de la skill cuando el criterio se evalúa por separado. |
| Plantilla o método | Documento instanciado con procedencia o transición comprobable bajo la versión adoptada. | Cumplimiento del criterio del documento o del paso, sin contar cada apertura. |
| Agente sin integración | Artefacto con procedencia comprobada o evento del ejecutor compartido. | Si no deja señal verificable, mostrar «sin cobertura». Nunca inferir cero usos. |

En Claude Code hay que diferenciar llamadas a la herramienta Skill y comandos directos del usuario. En Codex se pueden evaluar los eventos de herramientas compatibles con la versión instalada. Verificar ambos caminos con ejemplos controlados antes de contar usos. Los eventos de revisión de GitHub son una posible fuente de decisiones si el cliente ya usa ese flujo. La plataforma de CI/CD sigue siendo elección del cliente.

## Atribución de resultados

La unidad de evaluación es una tarea con criterio identificable, capacidad y revisión efectiva, dentro del cliente y proyecto. Un intento puede tener varias señales, sesiones y proveedores. Deduplicar primero la entrega de eventos por fuente e ID y después las observaciones del mismo intento por identidad de ejecución. No usar el agente como parte de la clave de puntuación. Resolver reintentos, reemplazos y cambios materiales de alcance antes de calcular.

| Evidencia | Indicador aplicable |
|---|---|
| El PO acepta el entregable a la primera con historial completo. | Aceptación directa. |
| El PO acepta el entregable tras corregir un defecto atribuible. | Aceptación con correcciones. Los reintentos pertenecen al mismo caso. |
| El PO rechaza expresamente la entrega. | Rechazo humano. |
| Una prueba aplicable acredita un fallo terminal atribuible. | Fallo técnico. Contabilizarlo aparte de las decisiones humanas. |
| Falta evidencia, se reabre el trabajo o cambia la revisión. | Mantener pendiente el caso afectado y conservar la historia. Excluir causas externas confirmadas. |

**Ejemplo de Council.** El consejo de revisión de Brix produce un informe y otra capacidad modifica la aplicación. Si el PO aprueba únicamente la aplicación, registrar el uso del consejo y la validación del informe, si existe. La aprobación de la aplicación no implica que el PO haya aceptado el informe. Una recomendación aceptada de manera trazable puede medir utilidad de esa recomendación. No equivale por sí sola a aceptar todo el informe.

**Ejemplo de corrección.** Si un agente genera un resultado y otro lo corrige, dos intentos sobre la misma tarea y revisión de capacidad producen un solo caso de aceptación con correcciones cuando el PO acepta y el defecto es atribuible. Si la segunda intervención responde a un requisito nuevo, no penalizar a la primera. Sin evidencia de la causa, dejar el caso pendiente.

## Métricas pendientes

Separar casos observados, resultado técnico, aceptación humana y eficiencia. Mostrar el período, tamaño de muestra y cobertura cuando exista una fuente. Una sesión detectada no demuestra cuántas tareas se completaron ni cómo se evaluaron.

- **Uso.** Casos únicos por capacidad y revisión, proyectos distintos y último uso respaldado por evidencia. Distinguir los intentos de los casos.
- **Resultado técnico.** Éxitos y fallos entre casos con comprobaciones concluyentes. Informar reintentos y duración cuando corresponda.
- **Aceptación.** Mostrar aceptación directa, aceptación con correcciones y rechazo sobre decisiones humanas atribuibles. Un resultado técnico favorable no sustituye una decisión del PO.
- **Consumo.** Media por ejecución y mediana por tarea solo con mediciones completas y comparables. Con aceptación comprobada, dividir los tokens de la cohorte cerrada medida, incluidos fallos y reintentos, por las aceptaciones de esa misma cohorte. No repartir sesiones compartidas sin atribución ni suponer que una actividad manual consume tokens.
- **Cobertura.** Distinguir tareas observables, casos con resultados verificables y casos con consumo atribuible. Si se desconoce el universo, publicar el recuento disponible sin inventar un porcentaje.

## Qué reutilizar y qué construir

| Responsable | Base y trabajo pendiente |
|---|---|
| Blends · mezcla de métodos | Usar la separación de declaración, reporte, evidencia, transición y aceptación del estándar de progreso de sesiones. Precisar qué señal ya existente satisface cada criterio. |
| Solera · crianza que conserva continuidad entre partidas | Primera instancia privada candidata. Adaptar el registro de resultados y correcciones de Crianza. Mantener su clave de tarea y ejecución. Asociar las participaciones por capacidad mediante referencias versionadas sin sobrescribir el resultado de la tarea. |
| Cellar · bodega que custodia la memoria | Conservar las decisiones y referencias del cliente bajo su autoridad. La interfaz de custodia sigue en diseño. No depender de una API futura para ensayar el piloto. |
| Brix · escala del mosto que inspira los instrumentos técnicos | Contrastar la deduplicación y el tratamiento de conflictos de Cuvée, la capacidad que combina señales para recomendar recursos de IA. Su resultado de selección de modelo no acredita el acierto de una skill. Extraer un instrumento común a Brix al demostrar un segundo consumidor. |
| Pruina · película protectora de la uva | Limitar espacio, acceso y conservación. Dejar evidencia individual en la instancia autorizada. Publicar únicamente agregados permitidos y nunca resultados privados en el HTML público. |

**Datos mínimos del adaptador.** Una observación enlaza referencias opacas de cliente, proyecto, tarea, revisión de trabajo, criterio, capacidad, revisión aplicada, ejecución, intento y evidencia, junto con fuente, ID del evento, tipo y fecha. Cuando corresponda, enlazar la decisión y su autoridad comprobada. Usar la versión ejecutada, no la última disponible en el catálogo. Si la revisión no se puede resolver, mantener el caso fuera de los agregados por versión.

No guardar conversaciones, contenido de documentos, argumentos de comandos, credenciales ni cargas completas de eventos. Verificar origen, identidad y permisos antes de admitir una decisión. No habilitar un servicio permanente ni una llamada adicional a modelos para clasificar conversaciones. Reutilizar los ciclos ya autorizados del proyecto.

## Piloto en paralelo

1. **P0 · T01 y T02.** En un proyecto autorizado, identificar qué flujo ya registra una decisión humana y qué evidencia existe para una herramienta ejecutable y una skill documental. Si el PO no interviene en ese flujo, medir solo el resultado técnico.
2. **P1 · G02.** Probar en aislamiento dos agentes y un cambio de agente. Reproducir duplicados, eventos fuera de orden, reintentos, una aprobación vieja, una corrección ajena y una reapertura. Exigir la misma clasificación al repetir el ensayo.
3. **P2 · G03.** Si se aprueba PortfolioB como piloto, observar dos semanas en paralelo, sin modificar estados, permisos ni recomendaciones. Usar únicamente datos autorizados. Si hay pocas observaciones, prolongar la medición.
4. **Revisión.** Contrastar con decisiones ya registradas. Exigir cero solicitudes nuevas al PO, cero aprobaciones falsas y cero dobles conteos en la muestra de control. Informar por separado qué proporción de tareas elegibles se pudo observar y qué proporción de usos observados se pudo calificar. No inventar un denominador cuando no se conoce el universo de usos.

## Propuesta pendiente de aprobación del cliente

Piloto desactivado. Esquema v1 con ID aleatorio, capacidad, versión, día UTC, resultado (aceptada, corregida, fallida o desconocida) y tokens atribuibles enteros no negativos o nulos. Sin prompts. Acceso restringido al responsable del cliente. Retención propuesta de 30 días. Rectificar por ID y recalcular agregados. Sin puntuación ni ranking.

## Fuentes de diseño

- [Crianza y unidad de trabajo](https://github.com/denispaiva/vcx/blob/487d0e6123ba4f52424ac75c42d031b1606a5b26/docs/architecture/crianza.md)
- [Estándar de progreso de Blends](https://github.com/denispaiva/blends/blob/bc9b9c7c847f685fb299e15090c65d32e3710947/standards/session-progress-reconciliation.md)
- [Revisión de uso y falsos positivos](https://github.com/denispaiva/vcx/blob/487d0e6123ba4f52424ac75c42d031b1606a5b26/docs/superpowers/reports/2026-12-01-tooling-30-day-review/README.md)
- [Eventos de revisión de GitHub](https://docs.github.com/en/webhooks/webhook-events-and-payloads#pull_request_review)
- [Eventos de Claude Code](https://code.claude.com/docs/en/hooks)
- [Eventos de Codex](https://developers.openai.com/codex/hooks/)

