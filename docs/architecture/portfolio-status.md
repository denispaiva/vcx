# CE09 · Estado del portfolio

Cellar, la bodega que custodia la historia del portfolio, ofrece una vista de cambios e incidentes para su cliente. La demostración usa sucesos ficticios y datos de ejemplo. La capacidad está en diseño.

## Criterios de comunicación

Cada portfolio tiene su propia página. El cliente ve el estado general, la hora de la última comunicación con zona horaria y los sucesos más recientes primero. Los filtros cambian la cronología y conservan la situación general. Sin información vigente, mostrar «Sin información actualizada».

- **Cambios.** Explicar qué se programó, cuándo se aplicó o revirtió, qué productos afecta y si el cliente debe hacer algo.
- **Incidentes.** Vincular cada actualización al mismo incidente. Informar impacto, alternativa disponible y próxima comunicación hasta confirmar la recuperación. Mantener visible la secuencia completa.
- **Responsabilidad.** Conductor puede preparar borradores con evidencia de cambios e incidentes. El responsable autorizado por el cliente aprueba el texto y la audiencia. Conservar el historial de rectificaciones.
- **Acceso.** Aislar por cliente y portfolio antes de entregar los datos. Excluir secretos, tickets internos, trazas y métricas privadas. La publicación externa requiere una decisión del cliente.

## Sucesos simulados

| Portfolio | Fecha local | Tipo | Referencia | Producto | Estado | Suceso | Comunicación |
|---|---|---|---|---|---|---|---|
| PortfolioA | 2026-12-22T11:20:00-03:00 | Incidente | INC-12 | ProductoD | En observación | Se recuperó la búsqueda de documentos | Las búsquedas vuelven a responder. Seguimos verificando los tiempos de respuesta. Próximo informe a las 12:00. |
| PortfolioA | 2026-12-22T10:40:00-03:00 | Incidente | INC-12 | ProductoD | En investigación | Demoras en las búsquedas | Algunas consultas tardan más de lo habitual. Las fichas guardadas siguen disponibles. Volveremos a informar a las 11:30. |
| PortfolioA | 2026-12-21T16:15:00-03:00 | Cambio | CAM-08 | ProductoA | Aplicado | Nuevos filtros por región | Ya podés filtrar el catálogo por región. Tus selecciones guardadas se mantienen. |
| PortfolioA | 2026-12-20T09:00:00-03:00 | Cambio | CAM-08 | ProductoA | Programado | Actualización del catálogo | El 21 de diciembre incorporaremos filtros por región sin interrumpir las consultas. |
| PortfolioB | 2026-12-22T09:30:00-03:00 | Cambio | CAM-05 | Web institucional | Aplicado | Actualizamos la página de contacto | El formulario confirma el envío en pantalla. No hace falta volver a enviar consultas anteriores. |
| PortfolioB | 2026-12-21T14:50:00-03:00 | Incidente | INC-04 | Web institucional | Resuelto | El sitio volvió a estar disponible | Verificamos el acceso desde dispositivos móviles. El servicio funciona con normalidad. |
| PortfolioB | 2026-12-21T14:20:00-03:00 | Incidente | INC-04 | Web institucional | En investigación | Acceso móvil intermitente | Algunas páginas no cargan desde el celular. Podés acceder desde una computadora. Próxima comunicación a las 15:00. |
