# Migración del entorno VCX a VCF

**Plan para revisión · 22 de diciembre de 2026 · Sin ejecutar.** Origen local `origen/`. Destino de referencia `~/VCF/`, configurable en cada equipo. VCX es la denominación anterior. Los identificadores históricos se conservan.

**Resultado buscado.** Reinstalar el marco, conectar un cliente autorizado y recuperar sus productos y relaciones sin depender del equipo de origen. El cambio de ruta en el mismo Mac y la prueba de portabilidad en otro equipo son verificaciones distintas.

Esta versión solo documenta la transición. No autoriza sincronizar Git, publicar ramas, crear destinos, mover copias de trabajo, instalar software, acceder a secretos, desplegar ni eliminar archivos. Las fases siguientes describen trabajo futuro.

## 1. Decisiones y límites

ClienteA, PortfolioA y PortfolioB son ejemplos ficticios. Las decisiones de cada instancia se conservan fuera de esta guía.

| Ya definido | Propuesta pendiente de aprobación |
|---|---|
| VCF organiza el entorno. Cada cliente controla sus datos y puede tener varios portfolios con productos independientes e interrelacionados. | Usar el árbol físico de referencia y empezar por la web institucional. |
| Separar la distribución reemplazable de los portfolios, la configuración y el trabajo en curso. | Conservar los nombres remotos durante el primer traslado. Solera será el registro privado de ClienteA. |
| El despliegue guiado debe admitir una instalación limpia y una recuperación completa o selectiva. | Elegir el respaldo independiente, el presupuesto de espacio, la ventana de cambio y los responsables. |
| Eliminar datos del cliente exige una decisión independiente. | Observar al menos 14 días de operación satisfactoria antes de evaluar el retiro del origen. El plazo no dispara borrados. |

El [registro de decisiones](../decisions/README.md#jerarquía-de-clientes) establece la jerarquía. La [arquitectura de recursos](resource-stewardship.md#jerarquía-de-carpetas) mantiene el árbol objetivo y la [guía de interoperabilidad](interoperability.md#relaciones-entre-productos-del-cliente) define el reparto de contratos. Este plan describe cómo pasar de una estructura a otra.

### Nombres y responsabilidades

| Nombre | Significado conceptual | Misión en esta transición |
|---|---|---|
| VCF | Vibe Coding Framework, marco de desarrollo con agentes | Coordinar métodos, herramientas y proyectos portables. |
| Pruina | Película protectora de la uva | Gobernar los recursos no IA, las ubicaciones, la capacidad y el retiro autorizado. |
| Blends | Mezclas de vinos | Aportar el método de trabajo y la conducción de ideas. |
| Brix | Escala para medir sólidos solubles del mosto | Aportar capacidades e instrumentos reutilizables. |
| Cellar | Bodega | Permitir a cada cliente custodiar y conducir sus portfolios. |
| Solera | Crianza que integra partidas de distintas edades | Registro privado de ClienteA que custodia el historial común de sus portfolios. |

## Conductor y prioridades

**Decisión de coordinación.** Conductor, en el sentido de director que coordina esfuerzos, será el entorno de trabajo (*harness*) de esta transición. Antes de cada acto, incluido un ensayo, un cambio de configuración, un retorno o un retiro, el responsable del lote debe revisar en Conductor qué existe, qué puede reutilizar y qué falta. La persona responsable autoriza el alcance. La coordinación no concede permisos ni convierte a Conductor en requisito de ejecución de los productos.

### Capacidades existentes

La [matriz de capacidades y migración](capability-migration.md) conecta las decisiones de reutilización, adaptación y construcción con el roadmap y el backlog. Conductor debe revisar los entregables G01 a G06 antes de cada lote. La calificación interna sigue en estudio y no sustituye la aceptación humana.

| Fuente inspeccionada | Qué aprovechar | Qué queda por demostrar |
|---|---|---|
| Blends · mezclas de vinos | Plan de trabajo y reparto de roles en `standards/work-plan.schema.json` y `role-matrix.md`. | Asignar responsable, revisor, ventana y autoridad de retorno por lote. |
| Brix · escala del mosto | El CLI documenta auditoría de herramientas, especificaciones y generación de flujos de integración. | Contrastar entradas, permisos y efectos. No asumir que audita worktrees o migra entornos. |
| Cellar · bodega | Plantillas de iniciativas y cartera en `templates/` para conservar decisiones y evidencia. | Identificar el registro vigente del cliente y comprobar acceso y recuperación. |
| Pruina · película protectora de la uva | Criterios de capacidad, rutas, custodia y conservación de recursos no IA. | Medir el pico por volumen y probar el respaldo. Las políticas propuestas no garantizan cuotas activas. |
| Conductor y Git | Coordinar tareas y contrastar la identidad de cada copia con su repositorio común. | Verificar sesiones, escritores, compatibilidad de rutas y recuperación. No presuponer traslado automático ni bloqueo de escritura. |

**Registro previo por acción.** Anotar en el plan existente el objeto y su titular, revisiones y rutas, dependencias, capacidad examinada y fuente, decisión de reutilizar, adaptar o cubrir una carencia, riesgo, escritor autorizado, prueba de éxito y retorno. Adjuntar evidencia fechada. Si falta información crítica, marcar «bloqueado» y limitarse al diagnóstico. Reabrir el análisis si cambia una revisión, ruta, dependencia o sesión. Si Conductor no está disponible, pausar la transición. El trabajo ordinario conserva su ubicación vigente.

### Autoridad sobre CI/CD

El cliente elige si define su estrategia en el portfolio, en el producto o, con responsabilidades explícitas, en ambos. Antes de cada lote, Conductor debe localizar la [estrategia de CI/CD](resource-stewardship.md#estrategia-de-cicd) aplicable, sus responsables, excepciones, disparadores, entornos y autorizaciones. Si faltan definiciones o hay conflicto, bloquear el cambio afectado hasta que lo resuelva el cliente. Aislar ensayos y evitar activaciones duplicadas. No generar flujos, publicar ni desplegar por el solo hecho de migrar.

Por cada portfolio y producto, contrastar plataforma de CI/CD, runners, etapas y dependencias, ambientes y promociones, scaffolding y personalizaciones con la decisión técnica del cliente. Registrar qué se conserva, qué se adapta y cómo demostrar equivalencia. No sustituir plantillas locales sin revisar diferencias.

### Prioridades de migración

| Orden propuesto | Alcance | Condición para avanzar |
|---|---|---|
| P0 · Proteger | Analizar capacidades y dependencias, identificar copias, resolver titularidad, respaldar y probar retorno. Fases 0 a 3. | Ningún traslado con cambios únicos sin proteger, escritores desconocidos, espacio insuficiente o rutas ambiguas. |
| P1 · Marco | Reconstruir primero la distribución de VCF en aislamiento. Fase 4. | Los cuatro repositorios funcionan sin datos de cliente ni escrituras en origen. |
| P2 · Piloto | PortfolioB, web institucional de ClienteA, si la revisión confirma bajo acoplamiento. Fase 5. | Construcción local y retorno demostrados sin despliegue. Si comparte estado mutable con PortfolioA, reevaluar el piloto. |
| P3 · Ecosistema | PortfolioA y sus productos vinculados. Fase 6. | Probar el contrato entre ProductoA y ProductoB. Comprobar que el consumidor detecta versiones incompatibles antes de activar el flujo. |
| P4 · Corte por lote | Recuperar pendientes, validar herramientas, detener escritores y transferir autoridad. Fases 7 a 10 para cada lote. | Una única ubicación operativa y retorno ensayado con cambios posteriores. Observar el lote antes de ampliar el alcance. |
| P5 · Retiro | Evaluar originales y temporales. Fase 11. | Restauración probada, vínculos resueltos y autorización de retiro independiente. |

La prioridad indica qué desbloquear primero. Después de P1, aplicar P4 al marco cuando sea posible aislarlo. Completar P4 del piloto antes de abrir P3. Si dos productos comparten escrituras inseparables, tratarlos como un solo lote o aplazarlos. Entre candidatos listos, elegir el de menor alcance, menor acoplamiento y retorno más sencillo. El volumen recuperable solo desempata. Una dependencia obligatoria prevalece sobre el orden tentativo.

### CoLiving entre entornos

CoLiving significa coexistencia controlada de dos ubicaciones. Hay que distinguir la coexistencia actual de worktrees de la futura convivencia entre VCX y VCF. Esta última sigue pendiente de ensayo.

| Estado | Origen VCX | Destino VCF | Regla de salida |
|---|---|---|---|
| Preparación | Única fuente operativa. | Ensayos con copias y datos aislados, sin efectos externos. | Identificar procesos, tareas programadas, agentes, hooks y volúmenes compartidos. |
| Corte | Pausar escrituras y capturar diferencias. | Mantener cerrado a escritura operativa. | Comparar cambios, vínculos y permisos. Si falla, conservar la autoridad original. |
| Observación | Preservado sin escritores para el lote transferido. Otros lotes siguen activos. | Única fuente operativa del lote aceptado. | Comprobar uso real y ausencia de accesos residuales. Propuesta de 14 días, sin purga automática. |
| Retorno | Reabrir solo tras reconciliar y validar. | Pausar, resguardar cambios y aislar. | Resolver divergencias con el responsable antes de reanudar. |

**CoLiving prohibido** cuando las dos rutas disparan la misma publicación, comparten datos mutables sin aislamiento, duplican procesos o permiten escrituras simultáneas sobre el mismo estado. Verificar las rutas reales y el directorio Git común. Dos worktrees pueden compartir referencias aunque sus carpetas sean distintas. Si existe un vínculo activo con el origen, bloquear su retiro hasta demostrar que puede reconstruirse o desvincularse sin pérdida.

## 2. Mapa de traslado

| Objeto | Destino propuesto | Evidencia privada |
|---|---|---|
| Distribución | Framework/ | Revisión fijada |
| Datos | Customers/ | Inventario autorizado |

## 3. Solera

Solera, sistema de crianza por incorporación gradual, organiza el registro privado de iniciativas en Cellar. Cada cliente conserva su registro.

## 4. Condiciones para iniciar

Revalidar inventario, ramas, referencias y worktrees por cliente. NO-GO físico.

Antes de cambiar el origen, acordar quién autoriza la ventana, quién coordina cada repositorio y quién puede detener y revertir el cambio. Registrar en los mecanismos existentes una fila por repositorio y copia vinculada con revisión, rama, remoto, responsable, estado local, ubicación, fuente de respaldo, destino y prueba de retorno. No incluir secretos.

**Presupuesto de espacio.** Calcular por volumen el pico adicional de cada lote. Sumar el destino nuevo, la preparación temporal, los respaldos almacenados en ese volumen, las compilaciones necesarias para probar y el margen acordado. Comparar contra el espacio libre medido con el origen todavía presente. No anticipar ahorros por purga, compresión o bloques compartidos. Si no cabe el lote, reducirlo o usar un destino autorizado diferente.

**Respaldo.** Verificar ramas y revisiones recuperables, cambios preparados y sin preparar, archivos sin seguimiento o ignorados, referencias locales, material de copias vinculadas y registros exclusivos de proveedores. Conservar una copia independiente cifrada de lo único. Restaurar en aislamiento una muestra representativa por categoría y cotejar contenido y revisiones. Ante una restauración fallida, detener el lote.

## 5. Fases y criterios de avance

Las fases 4 a 6 identifican lotes. Repetir las fases 7 a 10 por lote según las prioridades de Conductor. La salida de cada fase debe quedar vinculada a evidencia fechada. Las pruebas de destino usan datos aislados y no habilitan escritura operativa antes del cambio de ubicación.

| Fase | Trabajo previsto | Evidencia necesaria para continuar |
|---|---|---|
| 0. Consolidar | Analizar capacidades en Conductor y preservar el estado local. Diferir la integración documental aislada hasta verificar el respaldo de la fase 2. Revisar conflictos sin sustituir la copia activa. | Diferencias y archivos locales recuperables. Revisión documental reconciliada y validada. |
| 1. Inventariar | Identificar repositorios, copias vinculadas internas y externas, agentes, dependencias y procesos con escritura. | Cada elemento tiene destino, titular y tratamiento conocidos, o una exclusión explícita. |
| 2. Respaldar | Proteger lo único y probar restauración y espacio por lote. | Recuperación demostrada y presupuesto suficiente. |
| 3. Preparar | Validar rutas reales, enlaces, permisos, volúmenes, colisiones y exclusiones de Git. | El destino está aislado y puede retirarse sin afectar al origen ni a otro cliente. |
| 4. Framework | Reconstruir los cuatro repositorios del marco en las revisiones seleccionadas. | Primera tarea sin datos privados, credenciales del autor ni dependencia de la ruta vieja. |
| 5. PortfolioB | Probar el portfolio institucional como lote acotado. | La web se construye y se valida localmente sin despliegue ni acceso al portfolio PortfolioA. |
| 6. PortfolioA | Reconstruir los productos según dependencias verificadas, resolver los contratos y probar recuperación parcial. | Flujo completo y pruebas por relación. Las funciones no disponibles quedan identificadas. |
| 7. Copias activas | Restaurar el trabajo pendiente y sus asociaciones. | Comparar revisión, estado local y archivos pendientes por cada copia. |
| 8. Herramientas | Reconfigurar las referencias necesarias y probar los agentes desde los proyectos. | El destino carga reglas, permisos y herramientas sin depender del árbol anterior. |
| 9. Transferir la escritura | Detener escritores autorizados, capturar el diferencial final y validar de nuevo. Habilitar el destino por lote. | Una ubicación de escritura por proyecto. Origen preservado y plan de retorno vigente. |
| 10. Observar | Propuesta de 14 días de actividad satisfactoria por lote. Revisar incidentes, ocupación y accesos al origen. | Sin pérdida de información, dependencias ocultas ni incidentes críticos abiertos. |
| 11. Evaluar el retiro | Presentar inventario de candidatos, exclusiones, restauración y espacio estimado. | Requiere aprobación separada antes de retirar cualquier original. Medir el espacio real después de una eventual purga. |

## 6. Worktrees y herramientas

| Caso | Tratamiento y prueba |
|---|---|
| Copia activa con cambios o commits locales | Reservar una ventana con su responsable. Proteger la rama, revisión, índice, archivos modificados y material único. Comparar el estado restaurado con el original. |
| Copia limpia, rama con PR o revisión sin rama | Verificar la revisión exacta, conservar la asociación de la rama o el identificador del commit y probar la recreación. |
| Copia administrada por otro agente o situada fuera del origen | Identificar repositorio común y sesión propietaria. Usar el mecanismo compatible del gestor y verificar ambos extremos. No intervenir mientras haya actividad incierta. |
| Integrada, terminada o aparentemente huérfana | Investigar antes de clasificar. Incluir en el informe de retiro solo cuando haya evidencia de cierre y recuperación. |

Para las copias propias, proponer `Customers/ClienteA/Work/<portfolio>/<product>/<task>/worktrees/`. No copiar a ciegas metadatos Git ni suponer que una copia del repositorio principal incluye el trabajo de todas las ramas. Confirmar que Git reconoce las copias, sus vínculos y el repositorio común. Mantener las rutas nativas de los proveedores cuando corresponda.

- **Git y CI.** Revisar remotos, hooks, filtros, exclusiones, rutas relativas, permisos y referencias de workflows. Evitar que una prueba active una publicación o despliegue.
- **Agentes.** Contrastar Claude, Codex, Conductor, Kiro, Copilot, Gemini y OpenCode según uso. Verificar permisos, historial recuperable, automatizaciones e instrucciones desde el directorio real del producto. No depender de instrucciones heredadas desde `Framework/`.
- **Equipo.** Revisar MCP, shell, tareas programadas, enlaces, puertos, rutas de SDK, Xcode, Android, Node, Docker y Colima. Distinguir volúmenes persistentes de entornos reconstruibles. Mantener desactivados los escritores duplicados.
- **Accesos.** Inventariar referencias sin leer valores. Reautenticar en destino cuando proceda y probar el rechazo de un acceso cruzado. No copiar perfiles autenticados ni bases privadas de sesiones en bruto.

## 7. Pruebas del portfolio

Validar en aislamiento los contratos entre productos ficticios y su recuperación conjunta.

## 8. Retorno y cierre

**Antes de transferir la escritura.** Ante un fallo de integridad, una copia perdida, falta de espacio, permisos incorrectos o una dependencia crítica rota, suspender el lote. El origen conserva la autoridad. Aislar el destino incompleto, registrar el fallo y verificar la continuidad desde el origen.

**Después de transferir la escritura.** Detener los escritores del lote en destino y proteger todos los cambios nuevos desde el corte, incluidos archivos sin commit y resultados únicos. Comparar con el último punto común. Reconciliar las diferencias en una copia de prueba y verificar la restauración antes de reabrir el origen. Si los datos divergen o una operación externa no es reversible, conservar ambos estados, bloquear escrituras conflictivas y elevar al responsable. Nunca reactivar automáticamente una copia antigua.

### Evidencia de aceptación

- [ ] Todas las revisiones, referencias y cambios locales tienen una correspondencia verificada. No hay originales únicos sin destino o respaldo.
- [ ] Los productos cargan las instrucciones y accesos correctos. No hay escrituras simultáneas ni referencias operativas involuntarias al origen.
- [ ] PortfolioB y PortfolioA funcionan de forma independiente y se validaron las relaciones obligatorias de PortfolioA.
- [ ] En un entorno de prueba, reinstalar solo `Framework/` conserva íntegro `Customers/`, incluido un borrador único. El segundo ensayo no duplica recursos.
- [ ] Con el equipo de origen apagado, otra máquina compatible, otra cuenta y una ruta con espacios permiten reconstruir un entorno limpio y recuperar un portfolio. Si solo se probó en un Mac, consignar «portabilidad física pendiente».
- [ ] El retorno se ensayó con una modificación posterior al cambio de ubicación. La autorización del retiro sigue separada.

### Aprendizaje para los asistentes de instalación

Registrar qué detectó el entorno, qué tuvo que decidir una persona, qué pudo repetirse sin cambios y qué falló. Usar la evidencia para diseñar recorridos de instalación, configuración, autenticación, incorporación de cliente, portfolios, migración, recuperación y mantenimiento. Medir tiempo hasta la primera tarea útil, intervenciones manuales, fallos recuperados y espacio máximo ocupado. La cantidad de asistentes sigue abierta.
