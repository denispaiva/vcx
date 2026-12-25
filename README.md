# VCF · Vibe Coding Framework

**VCF (Vibe Coding Framework)** es la raíz del entorno. **Tintum App** es un cliente de VCF, identificado como `Tintum` en los ejemplos. Su marca es **tintum.app**. VCF reúne métodos, herramientas y reglas de trabajo para que personas y agentes de IA conviertan ideas en proyectos verificables y conserven lo aprendido. La raíz actual es `~/VibeCoding/vcx/`. La [estructura objetivo](docs/architecture/resource-stewardship.md#jerarquía-de-carpetas) propone `~/VCF/` como raíz, con el software en `Framework/` y los datos en `Customers/<customer>/`. Tintum organiza sus portfolios Teyst (vino) y Hero (web institucional) bajo `Customers/Tintum/Portfolios/`.

**Estado al 22 de diciembre de 2026.** La raíz documental y los repositorios de los productos se administran de forma independiente. La separación física aún no se ha ejecutado.

## Identidad y alcance

Como categoría, *Vibe Coding Framework* describe un marco para coordinar personas y agentes durante el desarrollo de proyectos. **VCF** es también el nombre comercial del marco. Cada cliente mantiene su propia marca. Los códigos `VCX-D…` y `VCX-P…` conservan su forma original para mantener las referencias existentes. [Decisión de identidad](docs/decisions/README.md#identidad-vigente-de-vcf).

## Cómo se organiza

[Pruina](docs/architecture/resource-stewardship.md) toma su nombre de la película protectora de la uva. Dentro de VCF, gobierna los recursos no IA locales y remotos. Los [nombres y sus misiones](docs/naming.md#referencias-de-este-documento) explican el vocabulario del marco.

| Grupo | Propósito | Entradas |
|---|---|---|
| A · Base reutilizable | Ayudar a nuevos equipos a comenzar y evolucionar proyectos | [Blends](https://github.com/denispaiva/blends/blob/main/README.md), [Brix](https://github.com/denispaiva/brix/blob/main/README.md) y [Cellar](https://github.com/denispaiva/cellar/blob/main/README.md) |
| B · Ideas y proyectos | Evolucionar con misión, visión, decisiones y contexto propios | [Portfolios de cada cliente](docs/architecture/resource-stewardship.md#jerarquía-de-carpetas) |

Blends evoca la mezcla de vinos y define el método y coordina cada idea hasta graduarla; Brix, cuyo nombre evoca la escala de sólidos solubles del mosto, aporta capacidades e instrumentos; Cellar, que significa bodega, custodia los desarrollos y su memoria y conduce los proyectos graduados con sus Product Owners, según el reparto de VCX-D029 fijado en la [matriz](docs/architecture/responsibility-matrix.md#1-método-y-conducción). VCF es la raíz organizativa: no es una aplicación, un servicio central ni una dependencia de ejecución de esos productos. Cada producto debe poder distribuirse y evolucionar con independencia de esta carpeta.

## Producto y datos del cliente

Una instalación limpia puede funcionar sin ningún portfolio privado. Cada cliente puede conectar varios portfolios, y cada uno reunir productos autónomos que interactúan. [Recuperar el portfolio](docs/architecture/resource-stewardship.md#portfolios-con-productos-interrelacionados) exige restablecer las relaciones necesarias y comprobarlas con una tarea real. Desinstalar el marco preserva por diseño los datos del cliente. Este comportamiento está pendiente de implementación y prueba.

## Repositorios y carpetas

En la disposición actual, la raíz documental `vcx/` excluye los repositorios independientes `blends/`, `brix/`, `cellar/` y `solera/`. Solera evoca el método de crianza que incorpora partidas jóvenes a otras anteriores y reúne los proyectos de un portfolio privado. La [jerarquía propuesta por Pruina](docs/architecture/resource-stewardship.md#jerarquía-de-carpetas) separa repositorios, temporales y resultados sin mover las carpetas existentes.

El [mapa de repositorios](docs/architecture/repository-map.md) conserva el diseño de transición y las referencias al [respaldo documental inicial](docs/superpowers/reports/2026-11-01-root-baseline-verification.md). El [registro de decisiones](docs/decisions/README.md) documenta la historia de la separación en VCX-D025, VCX-D026, VCX-D056, VCX-D059 y VCX-D063.

## Por dónde empezar

[Plan de migración a VCF](docs/architecture/migration-plan.md) · Propuesta para revisión. Incluye repositorios, copias de trabajo, dependencias, pruebas y retorno al origen. La ejecución requiere autorización aparte.

- Para entender el propósito: [misión y visión](docs/vision.md) y [speech ejecutivo](docs/executive-pitch.md).
- Para diseñar conexiones: [arquitectura](docs/architecture/overview.md), [responsabilidades](docs/architecture/responsibility-matrix.md) e [interoperabilidad](docs/architecture/interoperability.md).
- Para saber qué controles de seguridad y privacidad existen, cuáles están inactivos y cuáles solo propuestos: [inventario de controles](docs/architecture/security-controls-inventory.md), propuesta del 2026-11-01 con mediciones fechadas; no activa controles ni asigna responsables.
- Para entender cómo se optimizan de forma consultiva los recursos de IA sin activar asignación automática ni gasto adicional: [Cuvée](docs/architecture/cuvee.md), capacidad técnica de Brix aprobada en VCX-D091.
- Para entender el reparto entre método, conducción y capacidades: [modelo de productos](docs/superpowers/specs/2026-10-31-product-model-design.md), acordado en VCX-D029, con su [plan de aplicación](docs/superpowers/plans/2026-11-01-product-model-application.md) y el [reporte de ejecución](docs/superpowers/reports/2026-11-01-product-model-application.md).
- El [catálogo de capacidades](docs/architecture/product-capabilities.md) compara las revisiones de Blends, Brix y Cellar. Actualizar las fuentes y los estados al revisar cada versión. El generador del sitio lee esta instantánea sin sincronizar repositorios.
- Para consultar la estructura, Pruina y la [migración](docs/architecture/migration-plan.md#conductor-y-prioridades), el [generador](docs/exports/build_docs_site.py) requiere Python 3.11 o superior y Markdown 3.11.2. Desde un directorio de trabajo dedicado, de tu propiedad, fuera de Git y del árbol fuente, sin subcarpeta public, usar `python3 -I /ruta/absoluta/docs/exports/build_docs_site.py public`. Crea únicamente la vista de demostración `public/index.html` con la [plantilla](docs/exports/docs-site.template.html) y un plan neutro integrado. Guardar solo datos ficticios en el navegador. La actividad privada se gestiona por separado. La generación no publica el sitio.
- Para saber qué skills y MCP usa o propone cada fase: [matriz de tooling](docs/architecture/tooling-matrix.md), fuente transitoria según VCX-D028 que referencia el inventario del precursor sin copiarlo. Su [vista HTML por ubicación](docs/exports/tooling-matrix.html), con los consumidores de cada elemento en un popup, es una instantánea derivada con la revisión fuente indicada; no se edita a mano. Tras commitear la matriz, se regenera con `python3 -I docs/exports/build_tooling_matrix_view.py`, herramienta documental opcional sin dependencias externas. Las interacciones críticas se comprueban con `node --test docs/exports/tests/tooling_matrix_browser_test.mjs`: usa Brave, Chrome o Chromium ya instalado mediante CDP, no descarga software ni consulta la red. Si el ejecutable no está en una de las rutas declaradas por el test, se indica explícitamente con `TOOLING_MATRIX_BROWSER=/ruta/al/navegador`.
- Para continuar la curación gradual: [primer recorrido Cellar–Blends](docs/superpowers/specs/2026-10-30-cellar-blends-first-journey-design.md), diseño propuesto con ejemplo ficticio y correspondencia con el sistema actual.
- Para preparar el ingreso de una idea: [flujo de documento, consejo y confirmación humana](https://github.com/denispaiva/blends/blob/main/docs/idea-intake.md), con capacidad de Brix y plantilla de ideas; todavía sin comandos nuevos implementados.
- Para consultar las interfaces objetivo: [comandos de Brix y ayuda de parámetros](https://github.com/denispaiva/brix/blob/main/docs/commands.md), con equivalencias `brix idea` ↔ `/idea` y `brix council` ↔ `/council`.
- Después del ingreso: [arquitectura de referencia y FinOps](https://github.com/denispaiva/blends/blob/main/docs/architecture-and-finops.md), para estimar escenarios y decidir presupuesto con trazabilidad al modelo propuesto por Brix.
- Para explorar la jerarquía en un mapa mental: [mapa de VCF en OPML al 2026-11-01](docs/exports/vcx-ecosystem-2026-11-01.opml), vista derivada con VCX-D029 aplicado y las iniciativas del portfolio precursor; la [instantánea de la fundación](docs/exports/vcx-ecosystem.opml) del 2026-10-30 se conserva como histórica. Ninguna se actualiza automáticamente.
- Para llevar VCF a un proyecto nuevo: [checklist de adopción](docs/architecture/project-adoption.md), propuesta del 2026-11-16 que reúne lo que ya funciona en los proyectos de Solera.
- Para iniciar un contexto: [plantillas de Cellar e iniciativas](https://github.com/denispaiva/cellar/blob/main/README.md#plantillas-documentales).
- Para firmar un proyecto con la marca comercial: [recursos de Tintum](assets/tintum/README.md), VCX-D061; cada proyecto incorpora su propia copia.
- Para presentar la familia VCF o sus productos: [isotipos, redacción pública y justificaciones](assets/vcx/README.md), VCX-D067; cada proyecto incorpora su propia copia con origen y hash.
- Para reutilizar el movimiento de tres círculos en transiciones o animaciones: [asset y vista previa](assets/animations/three-circles/README.md), VCX-D070; cada proyecto incorpora su propia copia.
- Para elegir nombres: [criterio de nombres](docs/naming.md) y [banco de candidatos sin curar](docs/references/enology-glossary-source.md).
- Para retomar decisiones: [registro de decisiones](docs/decisions/README.md), [fuentes](docs/sources.md) y [registro de ejecución](docs/superpowers/reports/2026-10-30-vcx-foundation.md).
- Para retomar en Claude o Codex el trabajo sobre Vendimia, Barenboim y Poda, ver el [traspaso del 2026-11-23](docs/superpowers/reports/2026-11-23-capability-names-handoff.md).

Las instrucciones de trabajo están en [AGENTS.md](AGENTS.md). La [propuesta de fundación](docs/superpowers/plans/2026-10-30-vcx-foundation.md) delimita esta etapa.
