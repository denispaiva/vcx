# Pruina · Gobierno de recursos no IA en VCF

**Definición acordada · 22 de diciembre de 2026.** **VCF (Vibe Coding Framework)** es la raíz del entorno. ClienteA, PortfolioA y PortfolioB son ejemplos ficticios. Dentro de VCF, Pruina gobierna los recursos no IA, tanto locales como remotos. Su nombre evoca la [película protectora de la uva](https://www.consum.es/entrenosotros/pruina/). Los nueve dominios se identifican por su función, sin nombres propios adicionales.

**En revisión.** La formulación del principio y los mecanismos de aplicación siguen abiertos. Esta propuesta no activa automatizaciones ni amplía permisos.

## Consumo de la instancia

Pruina muestra qué parte del equipo usa la instancia local de VCF (hoy VCX). El panel indica la fecha de la medición y distingue el consumo observado de la capacidad del equipo.

- **Disco.** Bloques asignados bajo la raíz de la instancia, incluidos proyectos, dependencias y worktrees internos. El recorrido se limita al mismo sistema de archivos. Si cambia el árbol o faltan permisos, la lectura puede ser parcial. Los bloques compartidos de APFS impiden interpretar esa cifra como espacio recuperable.
- **CPU.** Suma del uso reciente que informa macOS para los procesos observados, dividida por la cantidad de procesadores lógicos. Es una estimación de la fracción de la capacidad total.
- **RAM.** Suma de memoria residente (RSS) de esos procesos frente a la memoria física instalada. Puede contar páginas compartidas varias veces.
- **Procesos.** Se incluyen procesos visibles del usuario cuyo directorio de trabajo está dentro de la raíz al medir. Esto puede incluir terminales inactivas y omitir agentes, contenedores o tareas externas. Sin procesos identificados se informa falta de muestra para CPU y RAM.

Medición privada opcional en macOS. Interfaz propuesta: python3 medir-pruina.py RAIZ HTML_VERIFICADO SHA256 SALIDA. La salida es un JSON nuevo fuera de Git en un directorio privado. No incorporar muestras al sitio público.

## Roadmap de Pruina

Consultar la [matriz de migración](capability-migration.md).

## Qué abarca Pruina

La responsabilidad depende del recurso y de la decisión que se toma, aunque una misma tarea use infraestructura e inteligencia artificial.

| Situación | Dentro de Pruina | Fuera de Pruina |
|---|---|---|
| Un agente ejecuta una tarea | Capacidad de disco, RAM, CPU, GPU, red y energía disponibles. | Selección de proveedor, agente, modelo y nivel de razonamiento. |
| Una sesión se archiva | Espacio ocupado, conservación de archivos y recuperación autorizada. | Selección de contexto, memoria semántica y aprendizaje del agente. |
| Una tarea consume servicios remotos | Costos de infraestructura, tráfico y tiempo de ejecución. | Tokens, cuotas, suscripciones y presupuesto de IA. |
| Una aplicación usa una credencial | Custodia en el gestor de secretos y vigencia de permisos de infraestructura. | Decidir qué servicio o modelo de IA está autorizado para la tarea. |

La capa se aplica a personas y agentes sin exigir un servicio central. Los límites de cada proyecto siguen vigentes cuando cambia el proveedor o termina la sesión.

## Nombres y responsabilidades

Resumen de la [convención](../naming.md).

| Nombre | Significado conceptual | Misión dentro de VCF |
|---|---|---|
| **VCF** | *Vibe Coding Framework*, marco de trabajo para desarrollar proyectos con agentes de IA. | Identifica la categoría y el marco que articula métodos, herramientas y responsabilidades para convertir ideas en resultados verificables. |
| **Pruina** | La película protectora que recubre la uva. | Gobierna el uso, la conservación y la liberación de recursos no IA dentro de VCF. |
| **Blends** | Mezclas de vinos que combinan aportes distintos. | Define el método y coordina la evolución de las ideas hasta su graduación. |
| **Brix** | Escala que permite medir los sólidos solubles del mosto. | Aporta instrumentos y capacidades reutilizables a los proyectos. |
| **Cellar** | Bodega donde se conservan los vinos. | Custodia la memoria de los proyectos y conduce los graduados con sus responsables. |
| **Barenboim** | Evoca al director de orquesta que coordina intérpretes. | Orquesta la elección de modelo y nivel de razonamiento para cada tarea. |
| **Cuvée** | Evoca un vino obtenido al combinar componentes seleccionados. | Evalúa recursos de IA autorizados y recomienda opciones a Barenboim considerando capacidad, costo y continuidad. |

Referencias conceptuales para [Brix](https://www.oiv.int/es/node/3037/download/pdf) y [Cuvée](https://www.fundeu.es/consulta/cuvee-640/). Las analogías permiten interpretar los nombres. Las responsabilidades proceden de los acuerdos de VCF.

## Principio propuesto · Custodia de recursos durante todo su ciclo de vida

Para los recursos no IA, cada tarea debe poder explicar qué recursos necesita, quién responde por ellos, con qué autoridad los usa y cuándo dejará de necesitarlos. Al cerrar, conserva lo necesario para continuar el trabajo, libera lo propio que ya no se usa y deja identificado lo que sigue activo, con responsable, motivo y condición de revisión.

La prueba de cierre es sencilla. Si mañana desaparece la sesión, otro agente autorizado debe poder retomar la tarea y saber qué sigue consumiendo recursos, dónde está el trabajo recuperable y qué queda por resolver.

## Dominios de responsabilidad de Pruina

Una misma tarea puede involucrar varios dominios. Cada fila describe una responsabilidad y una forma de comprobar su cumplimiento. Los equipos pueden cubrirlas con las políticas y herramientas existentes, sin crear un agente o servicio por dominio.

| Dominio | Responsabilidad | Evidencia al cerrar una tarea |
|---|---|---|
| Almacenamiento | Gobernar la [jerarquía de carpetas](#jerarquía-de-carpetas). Gestionar la ubicación, retención y retiro de sesiones, archivos, cachés, dependencias y copias de trabajo. | Qué se conservó, qué se retiró y cuánto espacio se recuperó realmente. |
| Cómputo | Elegir dónde ejecutar y limitar el uso de CPU, GPU, compilaciones, CI, contenedores, emuladores y máquinas virtuales locales o remotas. | Estado de los procesos e instancias propios, con responsable y plazo para los que sigan activos. Cerrar el cliente local puede dejar un trabajo remoto en ejecución. |
| Memoria | Gestionar la RAM y la memoria de intercambio. Ajustar el paralelismo cuando la demanda compromete otras tareas. | Presión de memoria observada y procesos que deben seguir activos. |
| Identidades y secretos | Delimitar identidades, permisos y vigencia de accesos. Referenciar el gestor de secretos sin copiar valores a conversaciones, repositorios o informes. | Estado de los accesos temporales propios y responsable de revisar cualquier permiso compartido pendiente. |
| Red y conectividad | Coordinar puertos, servicios, túneles, conexiones y transferencias de datos entre entornos autorizados. | Conexiones propias cerradas o justificadas y servicios compartidos preservados. |
| FinOps | Aplicar la política económica vigente a presupuestos de infraestructura, almacenamiento, red y servicios no IA. | Consumo y costo conocidos, estimaciones identificadas y compromisos recurrentes pendientes. |
| Energía | Ajustar duración y paralelismo a la batería, la alimentación disponible y las condiciones térmicas del equipo. | Cargas intensivas innecesarias detenidas y motivo para mantener las que continúan. |
| Respaldo y recuperación | Proteger el material único y comprobar que pueda restaurarse ante pérdida del equipo, de la cuenta o del proveedor. | Ubicación autorizada de la copia, revisión cubierta y resultado de la prueba de recuperación cuando corresponda. |
| Observabilidad | Dar visibilidad al inventario, consumo, tendencias, umbrales y recursos sin responsable conocido en los dominios de Pruina. | Mediciones relevantes antes y después, excepciones y responsable de revisarlas. |

Al cerrar una sesión, el equipo decide qué conocimiento conservar. **Almacenamiento** gestiona los archivos resultantes y **Respaldo y recuperación** comprueba que se puedan restaurar. **Memoria** revisa la RAM ocupada por los procesos restantes. **Observabilidad** permite comprobar el efecto de la intervención.

## Primera política de aplicación · Almacenamiento

El Owner aceptó tres destinos. Se eligen por el valor y la recuperabilidad del material, sin exigir que todo pase por los tres.

1. **Disco local.** Trabajo reciente de proyectos vivos, cambios pendientes y elementos necesarios para operar.
2. **Repositorio remoto autorizado.** Código, instrucciones, decisiones y definiciones reproducibles. Una copia local archivada es candidata a retiro cuando se verifica la revisión remota, su recuperación y la ausencia de material único pendiente. Revisar archivos ignorados, repositorios anidados, adjuntos y trabajo de otras sesiones.
3. **Almacenamiento externo.** Históricos y originales no versionables que se deban conservar. Verificar integridad y restauración. Si retirar el original dejaría una sola copia de material irremplazable, resolver primero su respaldo independiente.

La edad inicia una revisión. Por sí sola no demuestra que la tarea terminó. Los plazos, umbrales y mecanismos de limpieza se definen en políticas operativas revisables.

## Jerarquía de carpetas

**Diseño objetivo.** El proveedor distribuye VCF y el cliente controla sus datos. Instalar, actualizar, reparar o desinstalar el marco debe preservar los portfolios, la configuración y el trabajo en curso. La eliminación de datos es una operación independiente que requiere una decisión explícita del cliente.

La jerarquía es una propuesta. El origen real permanece en el inventario privado.

```text
~/VCF/                                  Raíz configurable del entorno
├── Framework/                          Distribución reemplazable
│   ├── docs/
│   ├── assets/
│   ├── scripts/
│   ├── blends/
│   ├── brix/
│   └── cellar/
└── Customers/                          Datos bajo control de cada cliente
    └── ClienteA/
        ├── Config/
        ├── Work/
        └── Portfolios/
            └── PortfolioA/
                └── products/
                    ├── ProductoA/
                    └── ProductoB/

```

**VCF → cliente → portfolio → producto.** La raíz organiza el entorno. Solo `Framework/` contiene el software reemplazable. Cada cliente controla su propio árbol en `Customers/<customer>/`. Una instalación limpia puede empezar sin clientes. El asistente solicita el cliente antes de enumerar sus portfolios y comprueba los permisos antes de mostrar sus datos. Nunca debe borrar la raíz completa al desinstalar.


| Ubicación | Quién la controla | Qué ocurre al reinstalar |
|---|---|---|
| `Framework/` | El instalador administra únicamente los componentes que reconoce. | Verifica versiones y cambios locales. Preserva cualquier modificación o archivo de origen incierto antes de sustituir componentes. |
| `Customers/<customer>/Portfolios/` | El cliente elige qué portfolio conectar y quién accede a cada producto. | Se vuelve a conectar o se restaura desde fuentes autorizadas. Nunca se incluye en la distribución del marco. |
| `Customers/<customer>/Config/` | El cliente mantiene perfiles, preferencias y la correspondencia local entre identificadores y rutas. | Se conservan preferencias compatibles y se vuelven a resolver rutas y accesos. Los secretos permanecen en el gestor autorizado. |
| `Customers/<customer>/Work/` | El cliente conserva los borradores y resultados de cada tarea. | Se preserva por defecto. Solo se regeneran los intermedios identificados como reproducibles. Un entregable sin otra copia requiere respaldo. |

Crear carpetas cuando hagan falta. Cada ubicación puede residir en un volumen autorizado distinto. La configuración debe comprobar la ruta efectiva, incluidos enlaces y volúmenes desmontados, antes de escribir o retirar archivos. Un destino ausente no debe sustituirse silenciosamente por una carpeta vacía. Los permisos de cada portfolio se verifican por separado. El cliente puede desconectar un portfolio sin borrarlo.

## Portfolios con productos interrelacionados

Un cliente puede tener varios portfolios. Cada portfolio es una instancia de Cellar con contexto propio y puede reunir múltiples productos del cliente. Cada producto conserva su identidad, repositorio, versiones, responsable y ciclo de publicación. Un portfolio agrupa sus decisiones y evidencia comunes y registra cómo se relacionan los productos. La ubicación física se resuelve en cada equipo.

En el diseño objetivo, el repositorio privado del portfolio registra las referencias a los repositorios de producto. Si se clonan bajo `products/`, excluir esas copias del seguimiento del repositorio padre y respaldar cada repositorio por separado. Una copia del repositorio padre no acredita que el código de sus productos sea recuperable. `integrations/` puede contener un índice de contratos y pruebas entre productos. `shared/` reúne recursos realmente comunes con responsable explícito. Reutilizar fuentes existentes en lugar de duplicar decisiones, contratos o código.

### Estrategia de CI/CD

**El cliente decide dónde se define la integración y entrega o despliegue continuos (CI/CD).** Puede hacerlo en el portfolio para coordinar varios productos o en cada producto para que evolucione de forma autónoma. Si el cliente combina ambos alcances, debe indicar qué regula cada uno y cómo se resuelven las excepciones. VCF puede aportar métodos, plantillas y herramientas reutilizables. La autoridad sobre la estrategia permanece en el cliente.

| Elección del cliente | Fuente de decisión | Ejemplo ilustrativo |
|---|---|---|
| Portfolio | Documentación o registro de decisiones del portfolio, con referencias desde los productos afectados. | PortfolioA podría exigir pruebas de integración antes de una entrega conjunta. |
| Producto | Registro y configuración del producto autorizado por el cliente. | La web de PortfolioB podría tener su propio ciclo de publicación. |
| Ambos, si se acuerda | Política común y decisiones locales vinculadas, con precedencia explícita del cliente. | Pruebas comunes y ventanas de publicación distintas por producto. |

La ubicación del archivo que ejecuta el flujo no determina quién define la estrategia. Antes de tocar un lote, Conductor debe identificar la fuente vigente, el responsable, los repositorios afectados, disparadores, entornos, permisos, aprobaciones, referencias a secretos y procedimiento de retorno. Si hay contradicciones o se desconoce la autoridad, detener el cambio afectado y consultar al cliente. No generar ni reemplazar flujos por defecto. Durante CoLiving, aislar las pruebas y evitar que dos copias activen el mismo proceso externo. Migrar una carpeta no autoriza publicar ni desplegar.

### Decisiones técnicas del cliente

| Dimensión | Qué relevar por portfolio o producto antes de migrar |
|---|---|
| Plataforma de CI y CD | Proveedor, organización, proyectos, repositorios conectados, eventos de inicio, políticas de ramas, aprobaciones y registro de artefactos. |
| Runners | Gestionados o propios, etiquetas, sistema operativo, arquitectura, capacidad, aislamiento, red, permisos, cachés y rutas montadas. |
| Etapas (*stages*) | Grafo y orden de compilación, pruebas, análisis, empaquetado, promoción, despliegue y retorno. Determinar cuáles aplican y cuáles son obligatorias. |
| Ambientes | Identidad y finalidad de cada entorno, destinos, datos, referencias a secretos, autorizaciones y regla para promover el mismo artefacto. Distinguir ambientes de etapas. |
| Scaffolding | Plantilla y versión de origen, generador, estructura de carpetas, archivos de pipeline, parámetros, personalizaciones y responsable de actualizarlas. Comparar lo generado con lo editado antes de regenerar. |

Para cada dimensión, registrar la decisión del cliente, alcance, fuente, implementación actual, brecha y prueba de equivalencia. Ejemplo de reparto posible para PortfolioA: plataforma y runners comunes, con etapas, ambientes y plantillas propios de cada producto. El cliente debe confirmar el reparto real. En un ensayo autorizado, comparar la configuración efectiva y el artefacto de prueba sin promoverlo a un ambiente real.

### Caso de referencia

Dos productos ficticios comparten un contrato versionado. Confirmar compatibilidad antes de actualizar cualquiera de ellos.

### Información necesaria para recuperar un portfolio

Recuperar desde los registros existentes la identidad y revisión de cada producto, su origen autorizado, los datos persistentes que deban restaurarse y las referencias a evidencia y copias verificadas. Para cada relación identificar consumidor, proveedor, contrato y versión compatible, responsable, carácter obligatorio u opcional, permisos requeridos, prueba y comportamiento ante indisponibilidad. Conservar las referencias a secretos, nunca sus valores. Las rutas absolutas pertenecen a la configuración local.

- **Portfolio completo.** Restaurar las revisiones compatibles, los resultados únicos y las decisiones. Resolver las dependencias y verificar cada relación obligatoria antes de declarar operativo el conjunto.
- **Un producto.** Mostrar qué necesita y qué productos se verían afectados. Resolver solo las dependencias autorizadas. Una biblioteca empaquetada puede bastar. Si falta un servicio obligatorio, indicar el bloqueo y conservar intactos los demás productos. Para una dependencia opcional, indicar qué función queda limitada.
- **Otro cliente o portfolio.** Empezar con contexto y permisos propios. No transferir credenciales, rutas privadas ni acceso implícito entre portfolios. Si hay identificadores de producto iguales, resolverlos dentro de su cliente y portfolio.

## Despliegue guiado en otro equipo físico

**Estado.** Objetivo de producto. El flujo de los asistentes está en diseño.

| Paso | Acción del asistente | Comprobación |
|---|---|---|
| 1. Preparar | Detectar plataforma, versiones, permisos, espacio, carpetas existentes y posibles conflictos. Presentar un plan antes de escribir. | La instalación se limita a Framework/ y preserva todos los árboles de `Customers/`. |
| 2. Instalar | Instalar los componentes seleccionados desde fuentes versionadas. Permitir empezar sin portfolio. | Una tarea mínima funciona sin acceso al equipo original, a Solera ni a cuentas privadas del proveedor. |
| 3. Conectar | Verificar el cliente y crear, vincular o restaurar un portfolio autorizado. Mostrar productos, dependencias y alcance antes de seleccionar todo o una parte. | Verificar identidad y permisos. Mostrar datos sin respaldo, versiones incompatibles y servicios no disponibles. |
| 4. Recuperar | Restaurar repositorios y datos desde sus fuentes, resolver accesos en destino y reconstruir dependencias. Recuperar borradores respaldados por separado. | Validar revisiones, integridad y contexto de los agentes desde la carpeta de cada producto, sin depender de instrucciones heredadas de VCF. |
| 5. Probar y reanudar | Ejecutar pruebas de producto y de integración con datos de prueba. Reanudar una operación interrumpida sin duplicar recursos. | Registrar por producto y relación qué funciona, qué falta y qué requiere intervención. Mantener la versión anterior recuperable hasta verificar el resultado. |

**Prueba de aceptación.** En otro equipo físico compatible, con el original apagado, usar otra cuenta y una ruta con espacios. Probar una instalación limpia, restaurar un portfolio de prueba, recuperar por separado un producto con dependencias y comprobar una operación entre productos. Repetir con una versión incompatible, un permiso ausente y un disco desconectado. Restaurar PortfolioA sin modificar PortfolioB y repetir la prueba con un segundo cliente de prueba que tenga los mismos nombres. Verificar que no se cruzan datos, permisos, configuraciones ni temporales.

En un entorno de prueba, desinstalar y reinstalar únicamente VCF. Comparar antes y después la integridad de los archivos del cliente, incluidos un borrador sin publicar y las decisiones del portfolio. Volver a conectar y repetir la prueba de integración. La portabilidad exige recuperar el comportamiento y los datos, además de los archivos. Estas pruebas aún no se ejecutaron.

### Antes de cambiar la raíz

El [plan de migración a VCF](migration-plan.md) reúne las fases, la protección de cambios pendientes y las condiciones de retorno. Su revisión es exclusivamente documental.


### Cómo decidir el destino

| Material | Ubicación y criterio de retiro |
|---|---|
| Código, decisiones, instrucciones y pruebas durables | Repositorio del proyecto. Verificar la revisión remota y la recuperación de los archivos necesarios antes de retirar una copia local cerrada. |
| Borradores y resultados | En la tarea mientras esperan aceptación. Al aceptar, pasar al repositorio o al archivo externo según el tipo de contenido. Conservar la referencia de destino. |
| Históricos y originales no versionables | Propuesta de ruta en un medio cifrado autorizado, `<volume>/Customers/<customer>/Portfolios/<portfolio>/<producto>/<año>/<tarea>/`. Registrar origen, versión y comprobación de integridad. Si falta el medio, dejar la transferencia pendiente. |
| Archivos propios de aplicaciones | Mantener las rutas administradas por Claude, Codex, Conductor, Xcode y otros proveedores. Referenciarlas desde la tarea cuando haga falta. No duplicar ni trasladar perfiles o bases de sesiones. |
| Secretos | Usar el gestor autorizado. En el árbol solo caben referencias sin valores de credenciales. |

### Revisión y purga

1. Identificar responsable, tarea y actividad de cada carpeta. En un traspaso, usar el registro de continuidad existente para indicar pendientes, revisión, recursos abiertos y destino de los resultados.
2. Revisar primero `work/`, `output/`, `generated_images/` y `assets_sin_curar/` heredadas en la raíz. Clasificar cada resultado antes de decidir su ubicación. Estar fuera de Git o figurar como temporal no demuestra que sea descartable.
3. Para un duplicado, identificar la copia canónica y comprobar contenido, referencias y uso por otras sesiones. Si dos versiones difieren, conciliarlas antes de retirar una. Para una copia Git, comprobar también cambios, archivos ignorados, referencias remotas y repositorios internos. Utilizar el gestor que la creó.
4. Presentar una simulación con rutas, motivo, exclusiones y espacio estimado. Ejecutar solo lo autorizado y verificar espacio libre y recuperación después de cada lote. Ante titularidad incierta, una copia única o una restauración pendiente, conservar el material.

**Ejemplo de ruta propuesta.** Una tarea de PortfolioA podría preparar un informe en `~/VCF/Customers/ClienteA/Work/PortfolioA/ProductoA/issue-123/deliverables/`. Su código vive en el repositorio del proyecto. El informe aceptado se conserva en el destino autorizado y el cierre enlaza esa versión.

## Ejemplo de cierre

Una tarea de PortfolioA terminó su PR. El agente confirma la revisión remota y descubre una evidencia de prueba ignorada por Git. Conserva la evidencia en el destino autorizado, comprueba que se puede recuperar y libera su compilación temporal. El simulador sigue en uso por otra sesión y queda a cargo de ella. El cierre indica la revisión, la ubicación de la evidencia y el recurso que permanece activo.

Si la tarea se interrumpe, la siguiente revisión busca recursos huérfanos. Cuando la titularidad es incierta, informa el hallazgo y preserva el recurso hasta aclararlo.

## Encaje con las reglas existentes

Complementa VCX-P6 a VCX-P9 y la regla de apagar lo propio. La política FinOps sigue definiendo las condiciones económicas. Barenboim y Cuvée mantienen sus responsabilidades sobre selección de modelos y optimización de recursos de IA. La propuesta añade una pregunta común a todos los recursos al terminar cada tarea. ¿Qué sigue activo y quién responde por ello?

Antes de formalizar un nuevo ID transversal, contrastar la redacción con Claude y evaluar si conviene integrarla en los principios vigentes. No se presupone un inventario central ni una plataforma nueva. Para tareas breves sin recursos persistentes basta la verificación de cierre.
