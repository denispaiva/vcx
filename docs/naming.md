# Nombres y vocabulario de VCF

Fecha: 2026-10-30. Estado: criterio de trabajo propuesto, basado en la convención de idioma acordada y en el glosario aportado por el usuario. No asigna nombres nuevos.

## Propósito

Usar el universo del vino como fuente de nombres coherentes para productos, iniciativas y, cuando aporte claridad, actividades de VCF. El nombre acompaña la misión o función; su metáfora se explica en lenguaje directo.

## Banco de candidatos

El [glosario de origen](references/enology-glossary-source.md) contiene 100 entradas aportadas por el usuario como material **sin curar**. Su inclusión no certifica la precisión de las definiciones, la ortografía o la disponibilidad de los nombres. Es material de referencia, no instrucciones operativas ni un registro de nombres aprobados.

Se conservó una copia sin cambios del archivo `/Users/denispaiva/Downloads/glosario_enologia_monopalabra.md`, recibido el 2026-10-30.

SHA-256 de la copia y del original al incorporarlo: `6bc0973f5116026450f151f0a1ba5dcd7c0392864941370711776d1e452b52bd`.

La copia se conserva como antecedente histórico; cualquier curación posterior se documentará por separado, con fuente y fundamento, sin alterar el original ni crear otra lista editable que se confunda con este antecedente.

### Ampliación del 2026-11-01

Al elegir la etiqueta de una actividad de la [matriz de tooling](architecture/tooling-matrix.md), el usuario indicó sobre estos candidatos: «Agrega las opciones presentadas al glosario de nombres si no estuvieran, todas están bien». El glosario de origen no se modifica, para conservar su huella; esta tabla es la fuente editable de la ampliación. «Todas están bien» las acepta como candidatos, no como nombres asignados.

| Término | En el glosario de origen | Significado de trabajo | Función que sugiere | Coincidencias conocidas |
|---|---|---|---|---|
| Despalillado | Sí | Separar las bayas del raspón antes de procesarlas | Quitar lo accesorio antes de trabajar una idea | Ninguna |
| Prensado | No; se agrega | Extraer por presión el mosto o el vino de la uva o del orujo | Extraer lo esencial de una idea; etiqueta de la necesidad de encuadre de Blends en la matriz | `mosto` figura libre en los nombres en clave del precursor, para datos crudos e ingesta |
| Decantación | Sí | Traspasar el vino para separar sedimentos o airearlo | Separar lo esencial de lo residual | `decantar` identifica una idea del portfolio precursor |
| Clarificación | No; se agrega | Eliminar partículas en suspensión con agentes clarificantes | Volver legible una propuesta | `clarificacion` identifica una idea del portfolio precursor |
| Fermentación | No; se agrega | Transformación de los azúcares del mosto en alcohol y CO2 por levaduras | Maduración de una idea con evidencia a lo largo del tiempo | `fermento` figura libre en los nombres en clave del precursor, para procesos batch largos |

Los significados agregados se redactaron en esta sesión; su verificación en fuentes enológicas sigue pendiente, conforme al paso 3 de la selección. Las coincidencias no autorizan reutilizar, renombrar ni fusionar identidades existentes.

### Ampliación del 2026-12-25: formatos de botella

El usuario propuso como fuente el artículo [«Botellas de vino, ¿el tamaño importa?»](https://lamanchawines.com/botellas-de-vino-el-tamano-importa/) de la D.O. La Mancha (2021) y, tras revisar la selección, respondió «Sí, agrégalos». Los acepta como candidatos, no como nombres asignados. Esta familia sirve sobre todo para expresar escala o capacidad.

El artículo es el origen de la idea, no la referencia de los datos: atribuye 40 L a Melquisedec y 4,5 L a Jeroboam en espumosos. Las capacidades se contrastaron el 2026-12-29 con la [ficha de formatos del Comité Champagne](https://www.champagne.fr/system/files/2025-09/FICHE%20FLACONNAGE%20FR%202025.pdf), de Magnum en adelante, y con [Decanter](https://www.decanter.com/learn/wine-bottle-sizes-methuselah-vs-balthazar-440193/), que documenta además Piccolo, Jennie y los usos de Burdeos.

| Término | En el glosario de origen | Capacidad | Función que sugiere | Reservas y coincidencias conocidas |
|---|---|---|---|---|
| Piccolo (o Split) | No; se agrega | 0,1875 L o 0,2 L | Versión mínima o prueba rápida | Capacidad distinta según el mercado |
| Jennie | No; se agrega | 0,5 L; se usa sobre todo para vinos dulces | Versión compacta y completa | Origen del nombre sin confirmar; existe la marca So Jennie, de espumosos sin alcohol |
| Magnum | No; se agrega | 1,5 L | Versión ampliada | Nombre muy usado por otras marcas |
| Jeroboam | No; se agrega | 3 L en Champagne y Borgoña; 5 L en Burdeos, antes 4,5 L | Escala intermedia | Capacidad ambigua según la región |
| Matusalén | No; se agrega | 6 L | Archivo o conservación a largo plazo | En Burdeos el formato de 6 L se llama Imperial |
| Baltasar | Sí, como `Balthazar` | 12 L | Gran escala | Variante ortográfica, no una entrada distinta |
| Nabucodonosor | No; se agrega | 15 L | Escala muy grande | Largo para un identificador técnico |

Salmanazar y Melquisedec pertenecen a la misma familia y ya identifican proyectos; su significado está en las [referencias de este documento](#referencias-de-este-documento).

## Convención

**Clientes de VCF.** Usar `Customer` para la entidad que representa a una persona u organización que utiliza el marco y controla sus datos. Usar `Customers/` para la carpeta que agrupa los entornos de clientes. La ruta de referencia es `~/VCF/Customers/<customer>/`. En textos para personas, escribir «cliente» o «clientes» y conservar la grafía técnica cuando se cite una ruta.

- Los nombres técnicos, identificadores, archivos, carpetas, comandos, claves y estados internos se escriben en inglés.
- La documentación, interfaz y comunicación se escriben en español.
- Los nombres propios aprobados conservan su forma oficial. Un término del glosario no se convierte automáticamente en nombre propio por aparecer en él.
- Los términos enológicos pueden inspirar nombres de productos o iniciativas. Para actividades genéricas, se conserva una denominación técnica clara y puede añadirse una etiqueta visible en español.
- La forma visible de un nombre y su identificador técnico se definen explícitamente al aprobarlo. No se generan identificadores nuevos traduciendo o eliminando tildes de manera automática.
- Una skill o herramienta propia de un producto lleva como prefijo el nombre de ese producto, en minúsculas y sin el tipo como sufijo: `brix-llm-council`, no `brix-llm-council-skill`. El prefijo indica el origen y la distingue de candidatas externas. Si el producto se distribuye como plugin con espacio de nombres propio, revisar esta regla para no repetir el prefijo.
- Una capacidad se presenta con un nombre sencillo que dice qué logra, no cómo se implementa: Council, no `brix-llm-council`. Comandos, skills, motores y claves del registro quedan como instrumentación de ese nombre y conservan sus identificadores (VCX-D051). La regla aplica a vistas y comunicación; no autoriza renombrar identidades técnicas.
- El glosario puede ampliarse: su selección de palabras no obliga a renombrar Blends, Brix, Cellar u otras identidades establecidas.

## Nombres en documentos para personas

Esta sección y las fuentes de misión enlazadas son la única referencia normativa. Para cumplir la decisión del Owner del 22 de diciembre de 2026, cada nombre en documentos humanos debe permitir consultar su significado conceptual y su misión en VCF. En documentos conectados, enlazar la entrada canónica en la primera mención con una etiqueta que indique “significado y misión”. La vista de lectura puede mostrar esos dos campos en contexto desde la fuente. Las piezas autónomas incluyen una leyenda derivada de la misma referencia con su revisión. No mantener definiciones locales independientes. Conservar identificadores, distinguir analogía y etimología y corregir las discrepancias en la fuente antes de regenerar.

**Ejemplo.** La [pruina](https://www.consum.es/entrenosotros/pruina/) es la película protectora que recubre la uva. En VCF, [Pruina](architecture/resource-stewardship.md) gobierna los recursos no IA y orienta su uso, conservación y liberación.

### Referencias de este documento

Las asociaciones conceptuales explican los nombres y no atribuyen una intención histórica a sus autores.

| Nombre | Significado conceptual | Misión dentro de VCF |
|---|---|---|
| **tintum.app** | El nombre evoca el color del vino tinto. | Identifica al cliente Tintum App y su oferta de productos. |
| **VCF** | *Vibe Coding Framework*, marco de trabajo para desarrollar proyectos con agentes de IA. | Identifica la categoría y el marco que articula métodos, herramientas y responsabilidades para convertir ideas en resultados verificables. |
| **Pruina** | La película protectora que recubre la uva. | Gobierna el uso, la conservación y la liberación de recursos no IA dentro de VCF. |
| **Blends** | Mezclas de vinos que combinan aportes distintos. | Define el método y coordina la evolución de las ideas hasta su graduación. |
| **Brix** | Escala que permite medir los sólidos solubles del mosto. | Aporta instrumentos y capacidades reutilizables a los proyectos. |
| **Cellar** | Bodega donde se conservan los vinos. | Custodia la memoria de los proyectos y conduce los graduados con sus responsables. |
| **Teyst** | Evoca la degustación, en inglés *taste*. | Permite organizar degustaciones de vino a ciegas en grupo. |
| **Solera** | Sistema de crianza que incorpora vino joven a partidas anteriores. | Reúne las iniciativas y proyectos del portfolio en una instancia de Cellar. |
| **Assemblage** | Ensamblaje de vinos. | Agrupa los proyectos relacionados con el vino dentro de Solera. |
| **Salmanazar** | Botella de 9 L, equivalente a 12 estándar, que lleva el nombre de un rey asirio. | Permite gestionar la cava personal: existencias, datos de los vinos y notas propias ([fuente de la misión](https://github.com/denispaiva/solera-salmanazar/blob/main/README.md), repositorio privado). |
| **Melquisedec** | Botella de 30 L, equivalente a 40 estándar, que lleva el nombre de un sacerdote y rey bíblico. | Mantiene el catálogo maestro de vinos y permite explorar sus semejanzas ([fuente de la misión](https://github.com/denispaiva/solera-melquisedec/blob/main/README.md), repositorio privado). |
| **Council** | Consejo que reúne varias perspectivas. | Contrasta evaluaciones de distintos modelos para orientar una decisión. |

## Selección propuesta

1. Describir primero la misión de la iniciativa o la función de la actividad.
2. Elegir candidatos cuya metáfora ayude a entender esa función.
3. Verificar el significado y la escritura de los candidatos seleccionados en fuentes pertinentes; la curación se realiza sobre la selección, no se presupone sobre las 100 entradas.
4. Consultar las identidades y registros de nombres vigentes, también los de blends durante esta etapa de referencia. Revisar coincidencias, variantes ortográficas y confusiones entre términos próximos.
5. Definir alcance, explicación de la metáfora, nombre visible, identificador técnico y autoridad que lo aprueba.
6. Registrar cualquier aprobación futura de nombres en el [registro de decisiones de VCF](decisions/README.md), indicando alcance, autoridad y posible relación con identidades existentes. Esta página no reemplaza los registros del sistema existente ni reserva candidatos por su cuenta; la ubicación de un catálogo operativo de nombres sigue pendiente.

## Coincidencia ya conocida

**Trasiego** fue propuesto por el usuario para la interoperabilidad y ya identifica una idea del portfolio existente. Continúa siendo un candidato para el nuevo uso, pendiente de resolver la coincidencia. El glosario no autoriza renombrar, fusionar o reutilizar esa identidad.

<a id="nombres-de-marca-registrados"></a>

## Identidad comercial

**VCF (Vibe Coding Framework)** es la raíz del entorno. **Tintum App** es un cliente de VCF, identificado como `Tintum` en los ejemplos. Su marca es **tintum.app**. En la primera mención, escribir **VCF (Vibe Coding Framework)**. En las siguientes, usar **VCF**. Mantener las rutas, los códigos de decisión y las referencias históricas originales. Véase la [decisión de identidad de VCX-D029](decisions/README.md#identidad-vigente-de-vcf).

La decisión VCX-D061 registra la marca **tintum.app**. Nombre visible `tintum`, en minúsculas; firma `powered by tintum`. Sus recursos visuales y su guía de uso están en [assets/tintum](../assets/tintum/README.md). Cada producto comercial de Tintum muestra la firma; la [lista de productos](../assets/tintum/README.md#productos-comerciales) empieza por Teyst. Su alcance corresponde a los productos del cliente Tintum. La instalación de VCF y los demás clientes conservan su propia identidad. No es un nombre del banco de candidatos ni de un producto, y no renombra VCF, sus productos, Solera ni Assemblage.

## Relación con la fundación documental

El [plan de fundación](superpowers/plans/2026-10-30-vcx-foundation.md) incorpora esta fuente y este criterio. Su ejecución documental se registra en el [reporte](superpowers/reports/2026-10-30-vcx-foundation.md). El banco no constituye un catálogo operativo, una instancia de Cellar ni un conjunto de actividades con nombres asignados.
