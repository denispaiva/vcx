# Revisión de «Reconsideración arquitectónica por eventos en proyectos graduados»

Base: solo el documento. Los enlaces no se abrieron, así que no se verificó lo que atribuye a sus fuentes. Orden: de mayor a menor gravedad.

## Gravedad alta

### 1. No está definido qué es un disparador: la frase general y la tabla se contradicen (§3.1)
La regla exige «evidencia de que un supuesto declarado [...] dejó de cumplirse» o que «cambia una frontera». La tabla incluye además Riesgo (una decisión N3 «toca la arquitectura») y Pedido (el PO lo solicita «con un motivo»), y ninguna de las dos exige lo anterior. Un PO que pide revisar porque prefiere otra herramienta cumple «Pedido», pero «No son disparadores una preferencia, la novedad de una herramienta». No se sabe si la tabla ejemplifica la frase general o la amplía.

**Corrección:** declarar la lista de condiciones suficientes. Por ejemplo: (a) supuesto refutado, (b) cambio de frontera, (c) decisión N3 que modifica la arquitectura, (d) incidente con causa arquitectónica, (e) pedido del PO con evidencia o hipótesis comprobable. Indicar si el motivo de preferencia o novedad invalida el pedido.

### 2. El destino del registro supone que existe exactamente un ADR de arquitectura vigente (§3.1, §3.3)
§3.1 admite que la arquitectura puede no declarar sus supuestos y que los proyectos existentes no los reconstruyen. §3.3 manda anotar «al final del ADR de arquitectura vigente». No cubre el proyecto sin ADR, ni el que tiene varios (datos, despliegue, permisos), ni una reconsideración que atraviesa dos o más. Los criterios 3 y 4 de §6 no se pueden cumplir sin ADR.

**Corrección:** sin ADR, crear uno de línea base que describa solo lo pertinente al disparador y anotar allí. Con varios, anotar en el que contiene el supuesto o la frontera afectada y enlazarlo desde los demás.

### 3. No hay responsable de detectar el disparador, ni plazo, ni estado pendiente (§1, §3)
El problema declarado es que nada conecta un cambio de supuestos con una evaluación. La regla dice cuándo «se reconsidera», pero no quién debe advertirlo, dónde lo anota, quién encarga la evaluación ni para cuándo. Un disparador puede ignorarse indefinidamente sin que nadie incumpla. Tampoco se dice qué pasa mientras la evaluación está abierta, algo relevante en incidentes y seguridad.

**Corrección:** asignar al equipo el aviso y al PO la apertura. Registrar el disparador al detectarlo, con estado «pendiente», responsable y fecha límite según la clase. Indicar si Riesgo o Incidente bloquean acciones hasta que haya resultado.

### 4. La independencia del evaluador depende del resultado que él mismo decide (§3.4)
La prohibición de que evalúe el autor rige si el resultado es «sigue adecuada» ante seguridad o datos. Eso se sabe al terminar. El autor puede empezar, concluir «se ajusta» (incluso un ajuste mínimo) y quedar habilitado, o concluir «sigue adecuada» e invalidar su propio trabajo. Además, un incidente de seguridad que termina en ajuste no exige independencia. Tampoco se define «quien escribió» cuando hay coautores, agentes (¿la misma sesión, el mismo modelo?) o un equipo de una persona.

**Corrección:** decidir por el disparador, antes de evaluar: en Riesgo, seguridad, privacidad, datos o incidente, el evaluador no puede ser autor, sea cual sea el resultado. Definir autoría para personas y agentes, y la salida cuando no hay otro evaluador (excepción registrada y autorizada por el responsable del portfolio).

### 5. No existe resultado para «no se puede concluir» (§3.2)
Solo hay «sigue adecuada», «se ajusta» o «se reemplaza», aunque el mismo campo pide anotar «lo que no pudo verificarse». Con evidencia insuficiente, el evaluador debe elegir uno, y lo probable es que escriba «sigue adecuada», que luego se lee como validación.

**Corrección:** agregar «no concluyente», con la evidencia que falta, el responsable de obtenerla, la fecha y las restricciones provisionales. Prohibir «sigue adecuada» si no se verificó el supuesto del disparador.

### 6. Las reglas se apoyan en niveles N1–N3 que el documento declara no vigentes (§1 frente a §3.1, §3.3, §3.4)
§1 dice que la norma de proporcionalidad «no [es] regla vigente en VCX hasta conciliar». Sin embargo, N3 define un disparador, decide si se crea un ADR nuevo y, a través de la clase Riesgo, activa la independencia. Además, «ata trabajo futuro» no tiene criterio.

**Corrección:** definir en esta propuesta qué es N3 y qué significa «atar trabajo futuro» (por ejemplo, cambia un contrato, exige una migración o es costoso de revertir), o condicionar la ratificación a la conciliación previa.

### 7. El periodo anterior al clon deja la propuesta sin lugar (§4)
El destino está bloqueado y no se puede escribir en la raíz porque es pública. La reconsideración «se prepara como propuesta», pero no se dice dónde. La única vía escrita es una excepción. Puede perderse, o terminar en el repositorio público por falta de alternativa. Un incidente urgente queda esperando un destino sin fecha.

**Corrección:** nombrar un lugar privado y provisional, con responsable del traslado y disparador (la existencia del clon). Para Riesgo e Incidente, exigir la excepción de inmediato.

## Gravedad media

### 8. El registro con ADR nuevo está incompleto y la sustitución no cubre ajustes parciales (§3.3, §6)
La segunda viñeta pide un ADR nuevo y enlaces, pero no dice que contenga los cinco elementos, y el criterio 4 tampoco lo comprueba. Si un ajuste parcial N3 «sustituye al anterior», las decisiones no afectadas quedan en un ADR marcado como sustituido. Además, en «o se ajusta [...] y ata trabajo futuro o es N3» puede leerse que un disparador N3 con resultado «sigue adecuada» también lo exige, porque no se aclara qué es lo que «es N3».

**Corrección:** exigir los cinco elementos también en el ADR nuevo. Exigir que repita las decisiones que siguen vigentes, o admitir un estado «modificado en parte por». Precisar que «N3» califica al ajuste y que «sigue adecuada» siempre va a la sección.

### 9. La autoridad es ambigua (§3.2, §3.4)
«PO del proyecto; el responsable del portfolio cuando...» no dice si el segundo reemplaza al PO o se suma. El mismo responsable figura además como I. Para «sigue adecuada» no hay consecuencias que autorizar, así que el campo Autoridad queda sin contenido definido. Tampoco se dice si la consulta a Brix (C) es obligatoria o bloqueante, ni si el PO puede ser a la vez autor, evaluador y A.

**Corrección:** fijar un único A por caso y señalar cuándo se requieren dos firmas. En «sigue adecuada», escribir «sin consecuencias por autorizar». Indicar si la falta de respuesta de C impide cerrar y si R y A pueden coincidir.

### 10. La excepción de tarifas exige evaluar para saber si hay que evaluar, y choca con «supuesto refutado» (§3.1)
Saber si una tarifa «afecta la viabilidad [...] o la elección entre alternativas» ya es una evaluación, y no queda registrada ni tiene responsable. Si la arquitectura declaró la tarifa o un tope de costo como supuesto, la frase general dispara y la excepción no. El título menciona «costos», pero el texto solo trata tarifas, no el costo que sube por uso.

**Corrección:** dar precedencia explícita: un tope o supuesto de costo declarado que se incumple es disparador. Para lo demás, anotar en FinOps quién hizo el cribado, el resultado y la razón, y aplicar lo mismo al costo por consumo.

### 11. El criterio 2 omite una obligación de la regla (§3.1, §6)
§3.1 pide actualizar FinOps «y comprobar la cobertura del presupuesto». El criterio 2 dice que se produce «solo la actualización de FinOps». Una prueba puede aprobar sin la comprobación de cobertura.

**Corrección:** «produce la actualización de FinOps y la comprobación de cobertura, sin registro de reconsideración».

### 12. La verificación no puede refutar las partes más frágiles (§6)
Se pide «un caso sintético», pero los criterios requieren al menos un «sigue adecuada», un reemplazo y un cambio de tarifa. El contraejemplo apela a una «clase genérica de §3.1» que la tabla no tiene. No se prueban la independencia del evaluador, los no disparadores (preferencia, pedido sin fundamento), la falta de ADR, el ajuste anotado en la sección ni el periodo sin destino.

**Corrección:** definir un conjunto de casos, positivos y negativos, con el resultado esperado de cada uno. Nombrar la frase general como criterio residual o crear una fila «Otro», y decir qué observación haría fallar la regla.

## Gravedad baja

### 13. «Sin retroactividad» no fija qué fecha cuenta (§4)
No queda claro si un supuesto que se incumplió antes de la ratificación, y sigue incumplido o se descubre después, está dentro. «Desde el primer disparador posterior» admite ambas lecturas.

**Corrección:** elegir una fecha, por ejemplo la de detección: toda evidencia conocida o que siga vigente después de ratificar cuenta, sin obligar a buscar activamente en los proyectos existentes.
