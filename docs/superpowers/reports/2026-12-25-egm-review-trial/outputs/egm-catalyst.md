# Inventive Catalyst Goldfish. Mode: REVIEW

Alcance activo: `design.md` completo. Sin archivos de contexto de solo lectura; los enlaces del documento no estaban disponibles y no se evalúan. Hay contradicciones reales, así que se informan. La separación entre evaluar y autorizar (agente nunca A) se trata como invariante y no se cuestiona. Todos los hallazgos son consultivos.

## 1. §3.1 Disparadores (con §2 y §5): sin supuestos declarados, el disparador principal no puede activarse

1. **Severidad:** Major.
2. **Alcance afectado:** `design.md` (líneas 27-41 y 98, §3.1 y §5). Detección de disparadores.
3. **Falso compromiso:** el texto plantea dos opciones: reconstruir los supuestos de todos los proyectos (migración) o no declarar nada hasta que ocurra un disparador. Pero «Supuesto refutado» exige evidencia contra un supuesto *declarado*. La línea 41 dice que la primera reconsideración los documenta «a partir del disparador», y sin declaración previa ese disparador no está definido. La nota de la línea 98 descuenta puntos por esta dependencia y la da por aceptada. Las otras clases (frontera, riesgo, incidente, pedido) sí pueden activarse.
4. **Resolución propuesta:** *Preliminary Action* en versión mínima y perezosa. Declarar de tres a cinco supuestos con umbral observable al graduar (proyectos nuevos) y al tocar por cualquier motivo el ADR de arquitectura (existentes). Mientras no haya declaración, admitir como disparador el supuesto *implícito* refutado, nombrado y fechado en el registro. No exige migración.
5. **Cargas secundarias:** un paso más en la graduación; los supuestos pueden quedar obsoletos o redactarse tan genéricos que nunca se refuten; la admisión de supuestos implícitos deja margen de interpretación.

## 2. §3.1 Disparadores (con §2 y §5): revisión por calendario contra eventos que nadie observa

1. **Severidad:** Major.
2. **Alcance afectado:** `design.md` (líneas 21, 25-39 y 88-98, §2, §3.1 y §5). Activación de la regla.
3. **Falso compromiso:** se descarta la revisión periódica por su costo fijo y se eligen eventos, pero no se dice quién observa cada evento, en qué momento ni en qué plazo se evalúa. «Sin control ejecutable» (línea 98) se acepta como límite. Entre calendario y vigilancia implícita hay una tercera opción sin costo fijo.
4. **Resolución propuesta:** *Inversion* sobre eventos que ya existen: que el propio flujo empuje la pregunta «¿cambia un supuesto o una frontera?» en la actualización de FinOps, en la decisión N3, en el cierre de un incidente, en la aparición de un segundo consumidor y en la extracción de un repositorio. Fijar un plazo máximo entre la detección y la entrada según la clase. Los cambios externos (fin de soporte, licencia, regulación) no pasan por ningún flujo propio; hay que asignarles un responsable o declarar que no se detectan.
5. **Cargas secundarias:** la pregunta puede degradarse a una casilla marcada sin pensar; hay que mantener el enganche en varios flujos; indirección al rastrear por qué se activó o no.

## 3. §3.4 Evaluación y autoridad: la independencia del evaluador depende del resultado que él mismo produce

1. **Severidad:** Major.
2. **Alcance afectado:** `design.md` (línea 75, §3.4). Asignación de evaluador.
3. **Falso compromiso:** para no exigir siempre un evaluador independiente, se exige en la clase Riesgo o cuando el resultado es «sigue adecuada» ante un disparador de seguridad o datos. La segunda condición solo se conoce después de evaluar: un autor que concluye «sigue adecuada» obliga a repetir el trabajo, y queda un incentivo a concluir «se ajusta». Además, un incidente o un requisito de seguridad puede clasificarse fuera de Riesgo.
4. **Resolución propuesta:** *Extraction*: decidir la independencia al abrir la reconsideración, solo por el disparador (cualquiera que toque seguridad, datos, permisos o N3, sea cual sea su clase). Si el autor evalúa el resto, no hace falta nada más.
5. **Cargas secundarias:** algunas evaluaciones que terminarían en «se ajusta» pagarán un evaluador independiente sin necesidad; hay que definir qué cuenta como «tocar seguridad o datos» y qué cuenta como persona o agente distinto del autor.

## 4. §4 Transición: privacidad contra registro, resuelta dejando la reconsideración sin lugar

1. **Severidad:** Major.
2. **Alcance afectado:** `design.md` (líneas 84-85, §4). Persistencia para los proyectos del precursor.
3. **Falso compromiso:** con el destino bloqueado, la reconsideración «se prepara como propuesta y se escribe cuando el destino exista». La raíz queda excluida por ser pública, pero no se dice dónde vive la propuesta mientras tanto, quién la retoma ni cuánto puede esperar. Puede perderse justo en un caso de seguridad o datos. La excepción de escritura es la otra salida, sin criterio para elegirla.
4. **Resolución propuesta:** *Beforehand Cushioning*: una cola de espera acotada en un lugar privado ya disponible, con dueño y disparador de vaciado (existencia del clon). Para disparadores de la clase Riesgo o Incidente, usar directamente la excepción de escritura en lugar de la cola.
5. **Cargas secundarias:** una ubicación temporal más que mantener y vaciar; riesgo de dos copias divergentes o de que lo provisional se vuelva permanente.

## 5. §3.3 Dónde se registra: evitar archivos por evaluación contra un historial localizable

1. **Severidad:** Nit.
2. **Alcance afectado:** `design.md` (líneas 57-62, §3.3; línea 106, §6.3). Registro de reconsideraciones.
3. **Falso compromiso:** se supone que la única alternativa a un archivo por evaluación es añadir entradas «al final del ADR de arquitectura vigente». Eso presume que hay un único ADR vigente. Con varios, o ninguno, no hay lugar definido; y al sustituir el ADR, el historial queda repartido en documentos sustituidos.
4. **Resolución propuesta:** *Extraction*: un único registro por proyecto, de solo agregado, en `docs/decisions`, donde cada entrada enlaza el ADR y la revisión evaluada. El ADR conserva un enlace. Sigue siendo un solo archivo, no uno por evaluación.
5. **Cargas secundarias:** el lector del ADR tiene que seguir un enlace; hay que mantener los enlaces; el registro crece y puede necesitar un índice.

## 6. §6 Verificación (con §7): caso sintético contra esperar un caso real

1. **Severidad:** Nit.
2. **Alcance afectado:** `design.md` (líneas 98-110, §6; línea 117, §7). Criterios de aceptación previos a la ratificación.
3. **Falso compromiso:** se prueba con un caso sintético y se reconoce que la regla no se probó sobre un caso. Los cinco criterios comprueban la forma del registro, no que un cambio real se detecte. Un sintético escrito por quien redactó la regla difícilmente produzca el contraejemplo de la línea 110.
4. **Resolución propuesta:** *Preliminary Action*: reproducir en retrospectiva uno o dos cambios ya ocurridos (por ejemplo, el segundo consumidor que el documento cita en la línea 32) y preguntar si la regla los habría activado, cuándo y quién. Es una prueba sin registrar nada, compatible con «sin retroactividad».
5. **Cargas secundarias:** esfuerzo de reconstruir evidencia; sesgo retrospectivo al conocer el desenlace; puede requerir fuentes privadas.
