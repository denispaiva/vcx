# Revisión de «Reconsideración arquitectónica por eventos en proyectos graduados»

Alcance: solo el texto del diseño. Los documentos enlazados no estaban disponibles; no se juzga si las citas son fieles. Orden: de mayor a menor gravedad.

## Gravedad alta

### 1. La definición de disparador contradice tres de las cinco clases (§3.1, §3.2)
El disparador exige «evidencia de que un supuesto declarado [...] dejó de cumplirse» o que «cambia una frontera». Las clases Riesgo (una decisión N3 que toca la arquitectura), Incidente y Pedido («el PO lo solicita con un motivo») no requieren ninguna de las dos cosas. Un pedido del PO motivado en la novedad de una herramienta es disparador según la tabla y no lo es según «No son disparadores una preferencia, la novedad...». Además, el elemento «Disparador» de §3.2 solo admite un supuesto o una frontera, así que no se puede completar para esas clases.
**Corrección:** definir disparador como la unión explícita de condiciones: supuesto refutado, cambio de frontera, decisión N3 sobre la arquitectura, incidente de causa arquitectónica o pedido motivado del PO. Decir que el pedido del PO obliga a evaluar aunque su motivo sea una preferencia (o lo contrario) y ampliar el campo de §3.2 a «condición que disparó».

### 2. Sin supuestos declarados, el disparador principal no puede cumplirse (§3.1)
La regla exige un supuesto «declarado», pero admite arquitecturas que no los declaran y dice que «la primera reconsideración los documenta a partir del disparador». Sin declaración previa no hay disparador, y sin disparador no hay reconsideración que los documente. Si el supuesto se reconstruye a partir del evento, puede redactarse para que dé cumplido o incumplido. La propia nota de §5 dice que los supuestos están ausentes en los proyectos existentes, o sea, es el caso normal.
**Corrección:** aceptar también un supuesto implícito respaldado por una fuente anterior al evento (diseño, FinOps, configuración), identificada en el registro y distinguida de lo inferido después.

### 3. No hay destino si no existe un ADR de arquitectura vigente, o si hay varios (§3.3)
La entrada va «al final del ADR de arquitectura vigente». §1 indica que en N1 no hay ADR y en N2 solo si la decisión ata trabajo futuro, así que un proyecto graduado puede no tener ninguno. También puede tener varios ADR que juntos forman la arquitectura. §3.1 no resuelve dónde escribir en ninguno de los dos casos, y un reemplazo tampoco tendría un «anterior» que marcar (§6.4).
**Corrección:** fijar un registro por proyecto (por ejemplo `docs/decisions/reconsiderations.md`) que enlace los ADR afectados. Alternativa: exigir que la primera reconsideración cree un ADR base y decir cómo elegir cuando hay varios.

### 4. Las dos ramas de §3.3 se solapan en N3
Primera rama: «se ajusta sin atar trabajo futuro». Segunda: «se ajusta de un modo que ata trabajo futuro **o es N3**». Un ajuste N3 que no ata trabajo futuro (rotar un permiso, corregir un secreto expuesto) cumple las dos. Tampoco se dice qué pasa con un «sigue adecuada» originado en una decisión N3.
**Corrección:** escribir la regla con precedencia: (a) reemplazo, ajuste N3 o ajuste que ata trabajo futuro: ADR nuevo; (b) todo lo demás, incluido «sigue adecuada» aunque el disparador sea N3: entrada.

### 5. No se distingue entre resultado propuesto y resultado autorizado (§3.3, §3.4)
En un reemplazo se crea un ADR nuevo y «el anterior cambia su estado a sustituido», sin condicionarlo a la aprobación de A. Si el evaluador es un agente, al escribir el registro puede dejar sustituida una arquitectura que nadie autorizó cambiar, contra «Evaluar no autoriza ejecutar». No hay camino para cuando A rechaza el resultado. Con «se ajusta» como entrada ocurre lo mismo: no se sabe si el ajuste ya rige.
**Corrección:** el ADR nuevo nace como «propuesto»; el anterior pasa a «sustituido» solo cuando A aprueba, con fecha y revisión aprobada. Un rechazo queda registrado y el anterior sigue vigente.

### 6. «Sigue adecuada» puede cerrarse sin ningún humano (§3.2, §3.4)
A «autoriza las consecuencias» y el campo Autoridad pregunta quién autoriza ejecutarlas. «Sigue adecuada» no tiene consecuencias, así que un agente puede evaluar y descartar un disparador de seguridad sin que nadie lo acepte. «I · informado» no obliga a revisar.
**Corrección:** A acepta todo resultado, incluido «sigue adecuada», al menos para Riesgo, Incidente, seguridad y datos.

### 7. La regla de independencia depende del resultado y de términos sin definir (§3.4)
- La condición «el resultado es sigue adecuada ante un disparador de seguridad o datos» se conoce después de evaluar: el autor puede evaluar y recién entonces resultar inhabilitado.
- «Seguridad o datos» no es una clase de §3.1; no se dice cómo se etiqueta un incidente o un supuesto refutado.
- El autor puede evaluar un disparador de seguridad si concluye «se ajusta», incluso con un ajuste mínimo, lo que permite eludir la regla.
- «Quien escribió» no está definido: varios autores, un autor humano asistido por un agente, u otra sesión del mismo modelo.
- No hay salida si solo hay una persona (PO, autor y equipo a la vez).

**Corrección:** decidir por el disparador, antes de evaluar: Riesgo, seguridad o datos exigen un evaluador que no haya redactado ni aprobado la arquitectura, sea cual sea el resultado. Definir si un agente en una sesión nueva cuenta como independiente y registrar la excepción cuando no haya quién.

### 8. Falta quién admite un disparador, en qué plazo y qué pasa si se descarta (§3.1, §3.2)
No se dice quién detecta ni decide que algo es disparador, ni en qué plazo se evalúa. Lo que alguien juzgue «preferencia», «desviación aislada» o causa no arquitectónica desaparece sin registro, y una reconsideración omitida no se distingue de una que no correspondía. Es el mismo argumento que §3.2 usa para registrar «sigue adecuada».
**Corrección:** cualquiera señala; el PO (u otro rol nombrado) admite o descarta con una línea de motivo y fecha; el admitido tiene responsable y plazo según el riesgo.

## Gravedad media

### 9. No existe un resultado para evidencia insuficiente o evaluación abierta (§3.2)
Los resultados son solo «sigue adecuada», «se ajusta» o «se reemplaza». «Lo que no pudo verificarse» es un anexo al fundamento, de modo que una evaluación que no pudo concluir tiende a registrarse como «sigue adecuada». Tampoco se contemplan la mitigación urgente tras un incidente ni varios disparadores simultáneos.
**Corrección:** agregar «no concluyente», con qué falta, responsable y fecha de reintento; permitir una entrada para varios disparadores; aclarar que contener un incidente no espera a la reconsideración.

### 10. El mecanismo transitorio no tiene dónde guardar la propuesta (§4)
Antes del clon, la reconsideración «se prepara como propuesta y se escribe cuando el destino exista», no se puede escribir en la raíz y el destino está bloqueado. No se dice dónde vive mientras tanto, quién la retoma ni si se pueden ejecutar consecuencias urgentes. La alternativa, una «excepción de escritura registrada», no dice quién la concede.
**Corrección:** nombrar un destino privado transitorio, un responsable y el evento que dispara el traslado; permitir que A autorice sobre la propuesta.

### 11. «Dejó de cumplirse» excluye los cambios anunciados (§3.1)
Un fin de soporte, un retiro de servicio, un cambio de licencia o una regulación suelen anunciarse meses antes. Con la redacción actual el disparador ocurre cuando el supuesto ya falló, tarde para migrar; y las revisiones periódicas están fuera de alcance (§2).
**Corrección:** incluir «hay evidencia fechada de que dejará de cumplirse», con la fecha efectiva.

### 12. La verificación no cubre las partes frágiles ni puede fallar en su contraejemplo (§6)
Los criterios no prueban independencia del evaluador, clases Riesgo, Incidente o Pedido, ajuste N3, proyecto sin ADR ni rechazo de A. El contraejemplo pide que «la clase genérica de §3.1» cubra lo que no encaje, pero la tabla no tiene ninguna clase genérica. Si se refiere a la frase inicial, su amplitud permite argumentar casi siempre que sí.
**Corrección:** agregar un caso sintético por cada situación anterior, nombrar la regla genérica y definir qué resultado cuenta como fallo (por ejemplo, dos evaluadores que clasifican distinto el mismo caso).

## Gravedad baja

### 13. La excepción de tarifas y el criterio 2 no coinciden, y la prueba es circular (§3.1, §6.2)
§3.1 exige actualizar FinOps **y comprobar la cobertura del presupuesto**; §6.2 dice que produce «solo la actualización de FinOps». Además, saber si la tarifa afecta la elección entre alternativas requiere comparar alternativas, que es la reconsideración misma, y no se dice qué ocurre si el presupuesto deja de cubrir.
**Corrección:** en §6.2 incluir la comprobación de cobertura; definir un indicio observable (presupuesto sin cobertura o cambio en el orden de costos de las alternativas ya registradas) como disparador.

### 14. «Revisión evaluada» supone artefactos identificables que pueden no existir (§3.2)
Exige revisión de la arquitectura, del modelo de referencia y de FinOps. Un proyecto puede carecer de alguno, y agregar la entrada al propio ADR cambia su revisión.
**Corrección:** identificar cada una con commit o fecha anterior a la entrada y admitir «no existe», con el motivo.

### 15. Transición ambigua para supuestos ya incumplidos (§4)
La regla se aplica «desde el primer disparador posterior a su ratificación» y los proyectos «no deben evaluarse ahora». No se sabe si un supuesto que ya falló antes y sigue fallando cuenta, ni si «no deben» significa que no es obligatorio o que está prohibido.
**Corrección:** «No es obligatorio evaluar al ratificar. Una condición previa que persista cuenta como disparador desde que alguien la señale después de la ratificación».
