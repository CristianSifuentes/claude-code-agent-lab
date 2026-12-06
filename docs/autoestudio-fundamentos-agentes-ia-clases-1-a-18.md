# Autoestudio: Fundamentos de Agentes con IA (clases 1 a 18)

## Propósito

Estos apuntes condensan las 18 clases del curso en un recorrido práctico: decidir si hace falta un agente, diseñarlo con límites, probarlo y llevarlo a un prototipo.

**Construir rápidamente un modelo mental:** un agente es un sistema que percibe, mantiene contexto, decide y actúa para alcanzar un objetivo. El modelo es una pieza; las instrucciones, herramientas, memoria, bucle de control y permisos completan el sistema.

**Digerir complejidad rápidamente:** primero selecciona el escalón mínimo que resuelve el caso; luego diseña controles y criterios de éxito; por último construye y evalúa el recorrido completo.

Los ejemplos y cifras son los usados en las clases, no datos actuales garantizados. Verifica precios, modelos, límites y comportamiento de cada plataforma antes de tomar decisiones operativas.

## Mapa de las 18 clases

| Clases | Etapa | Pregunta principal |
|---|---|---|
| 1–4 | Entender agentes | ¿Qué es un agente y cómo opera su ciclo? |
| 5–9 | Decidir si construir | ¿Qué nivel de solución requiere el problema y cuánto costará? |
| 10–15 | Diseñar con control | ¿Qué patrón, permisos, memoria, pruebas y especificación hacen falta? |
| 16–18 | Prototipar | ¿Cómo transformar el diseño en arquitectura y flujo ejecutable? |

---

## Clase 1. ¿De verdad necesitas un agente de IA?

El riesgo más caro puede ser escoger una solución más compleja de lo necesario. Un agente puede aumentar costos, latencia y posibilidades de fallo. Tienda Andina recibe cerca de 800 mensajes diarios en varios países y la gerencia propone automatizar toda la atención; la clase plantea analizar esa necesidad antes de aceptar la solución.

**Idea clave:** empieza por el problema y el resultado que necesitan las personas; no por la palabra “agente”.

**Para recordar:** la decisión correcta puede ser una automatización, un paso de IA o un agente, según el trabajo real.

## Clase 2. ¿Qué tienen en común una aspiradora y un agente?

Un agente percibe el entorno, recuerda información, decide y actúa para cumplir un objetivo. La aspiradora robot lo ilustra: detecta obstáculos, conserva un mapa, calcula una ruta y se desplaza. Puede ser agente sin usar un modelo de lenguaje; el LLM no es requisito para la agencia.

**Idea clave:** un agente no se define por conversar; se define por el ciclo de percepción, decisión y acción orientado a un objetivo.

## Clase 3. ¿Por qué un modelo de IA no es un agente?

El modelo propone acciones; el sistema que lo rodea las ejecuta, limita y registra. Las cinco piezas que completan el modelo son **instrucciones, herramientas, memoria, bucle de control y controles**. En Tienda Andina, el modelo puede pedir consultar un pedido, pero el código valida esa petición antes de ejecutarla.

**Idea clave:** el modelo no debe decidir por sí solo qué permisos tiene, quién es el cliente ni ejecutar una acción irreversible.

## Clase 4. El bucle de decisión de un agente

El ciclo es **decidir → ejecutar → observar → evaluar**. El resultado de una herramienta se incorpora al contexto y alimenta la siguiente decisión. El ciclo termina cuando el objetivo se cumple o cuando se alcanza un límite; si el límite se agota sin resolver, el sistema debe detenerse y escalar explícitamente.

**Idea clave:** pon un tope de iteraciones y define de antemano qué sucede al alcanzarlo. El límite no garantiza por sí solo que ocurra un traspaso humano.

## Clase 5. La escalera de soluciones

Hay tres escalones: **automatización** para reglas y secuencias fijas; **automatización cognitiva** para insertar IA en una tarea de lectura o clasificación; **agente** cuando hay un objetivo claro pero la ruta depende de lo que se vaya descubriendo.

**Idea clave:** sube solo hasta el nivel de autonomía que el problema necesita. Más razonamiento también trae más costo y riesgo.

## Clase 6. Auditar solicitudes antes de elegir

Antes de construir, agrupa solicitudes y pregunta: **qué tipo son, cuántas llegan, qué datos contienen y qué sistemas se necesitan**. El desglose presentado para Tienda Andina asigna el estado de pedido a automatización, correos variados a automatización cognitiva y reclamos complejos y reembolsos a un agente. Mejorar la entrada con un formulario puede eliminar la necesidad de interpretar texto libre.

**Idea clave:** mejora la calidad de los datos de entrada antes de añadir inteligencia.

## Clase 7. Automatización frente a agente

En una automatización, el código sigue pasos conocidos y genera una salida predecible. En la automatización cognitiva, un modelo interpreta o clasifica un dato, pero el resto del flujo sigue fijo. En un agente, el modelo decide el siguiente paso dentro de un bucle controlado.

**Idea clave:** si puedes escribir de antemano la ruta y siempre es la misma, probablemente basta una automatización.

## Clase 8. Tres criterios para decidir

Compara **datos, integraciones y autonomía**. Datos ordenados y fuentes fijas apuntan a automatización; texto libre que se convierte a un formato conocido puede resolverse con una tarea cognitiva; datos heterogéneos, varias fuentes y una ruta que cambia según el caso pueden justificar un agente.

**Idea clave:** escoge la primera columna de la matriz que resuelva el problema, sin pagar por capacidad que no usarás.

## Clase 9. Calcular el costo de un agente

El uso se mide en tokens de entrada y salida. En un agente, instrucciones e historial pueden volver a enviarse en cada iteración, por lo que aumentan el consumo. Además del modelo, el costo real incluye plataforma, infraestructura, memoria, observabilidad, auditoría y revisión humana.

La clase compara como ejemplo 12 millones de tokens diarios para un agente que atiende todo frente a 2,6 millones para una solución por escalones. Son estimaciones del ejercicio, no una tarifa universal.

**Idea clave:** la mayor oportunidad de ahorro suele ser bajar de escalón; después limita vueltas, aprovecha caché y elige un modelo suficiente.

## Clase 10. Seis patrones para organizar el trabajo

Cinco patrones organizan **flujos de trabajo** y uno describe al **agente**:

- **Encadenamiento:** pasos fijos; la salida de uno alimenta al siguiente.
- **Enrutamiento:** clasifica la entrada y la dirige a un flujo especializado.
- **Paralelización:** ejecuta tareas independientes al mismo tiempo y combina resultados.
- **Orquestador y trabajadores:** un orquestador divide una tarea en partes y reúne el trabajo.
- **Evaluador y optimizador:** evalúa una salida y la mejora con criterios definidos.
- **Agente:** el modelo decide qué herramienta o paso sigue según lo observado.

**Idea clave:** combina patrones; usa un agente solo donde la ruta dependa de lo que vaya encontrando.

## Clase 11. Instrucciones y herramientas

Las instrucciones definen **rol, objetivo, reglas y tono**. Cada herramienta necesita nombre, propósito, entradas, salidas y permisos claros. El menú de herramientas determina el alcance real del agente: entrega lectura cuando sea suficiente y separa la propuesta de una acción sensible de su ejecución.

**Idea clave:** aplica mínimo privilegio. Las reglas del prompt orientan, pero no sustituyen controles técnicos.

## Clase 12. Memoria, límites y aprobación humana

La **memoria de tarea** conserva el historial temporal de una conversación; la información que debe perdurar vive en sistemas auditables, como el CRM. No guardes datos de pago ni datos de otros clientes en la memoria del agente. El agente puede cerrar al resolver, escalar si no puede o detenerse al llegar al tope.

Para acciones sensibles: **el modelo propone, el sistema valida y una persona aprueba**. Pide aprobación si la acción mueve dinero, es difícil de revertir, sale de la política o afecta a terceros. Las consultas autorizadas de solo lectura no requieren por definición la misma aprobación que una acción sensible.

## Clase 13. Cuatro fallas y sus mitigaciones

- **Bucle sin fin:** limita vueltas y detecta consultas repetidas.
- **Mal uso de herramientas:** valida argumentos y su procedencia antes de ejecutar.
- **Inyección de instrucciones:** trata texto de terceros como datos; no dependas de que el modelo obedezca el prompt.
- **Gasto descontrolado:** limita vueltas y presupuesto, usa caché cuando proceda y configura alertas.

**Idea clave:** diseña para que el sistema siga siendo seguro incluso si el modelo interpreta mal o recibe contenido malicioso.

## Clase 14. Evalúa el camino, no solo la respuesta

Una respuesta correcta puede ser producto de una adivinanza o de una consulta indebida. Revisa herramientas usadas, datos consultados y orden de los pasos. Incluye casos **normales, límite y adversarios**. Entre las invariantes del ejemplo: no ejecutar acciones que requieren aprobación antes de aprobarlas, no revelar datos de terceros, no usar identificadores sin evidencia y no responder sin consultar fuentes autorizadas.

Corre las pruebas varias veces y después de cambios en instrucciones, herramientas o modelo. **Si una invariante se rompe, el agente no está listo para desplegarse.**

## Clase 15. Especificación de una página

Una especificación reúne el propósito, usuario y disparador, entradas, instrucciones, herramientas y permisos, memoria, condiciones de parada, criterios de éxito, fallas y mitigaciones, y límites de alcance. La leen quienes construyen, aprueban, auditan y prototipan.

**Idea clave:** lo que no está especificado queda fuera del alcance. Incluye explícitamente qué no hará el agente.

## Clase 16. De la especificación a la arquitectura

La especificación comunica decisiones a personas; la arquitectura describe cómo construir y probar. Detalla herramientas como funciones con entradas y salidas, modelo, bucle y tope, controles en código, datos simulados y casos de prueba. Claude puede redactar el documento técnico, pero hay que revisarlo contra la especificación.

**Idea clave:** prueba con datos simulados antes de conectar sistemas reales y verifica que todas las herramientas, permisos, casos y exclusiones estén representados.

## Clase 17. Prototipar con vibe coding en Colab

El ciclo es describir una unidad, pedir a Claude que escriba código, ejecutarlo, revisar logs y pruebas, y solicitar correcciones concretas. En Google Colab, guarda la API key en los secretos, nunca en el notebook. El prototipo de la clase usa datos ficticios y consume tokens en cada ejecución.

Una prueba límite falló dos veces porque el agente no escaló cuando debía.

**Idea clave:** un prototipo que corre no necesariamente está listo. Una falla de seguridad queda pendiente hasta corregirla y volver a probar.

## Clase 18. Llevar el diseño a n8n

La misma arquitectura puede convertirse en un diagrama, una tabla de nodos configurados y un flujo JSON importable en n8n. Un clasificador dirige cada mensaje al escalón correspondiente; el agente recibe solo los casos complejos. Los controles deben vivir en las herramientas o nodos, no depender únicamente del prompt.

Colab facilita inspeccionar código y ejecutar pruebas; n8n ofrece una representación visual para operar flujos. El consumo de 5.781 tokens mostrado en clase es el resultado de un caso particular, no un costo universal.

**Idea clave:** diseña una vez y adapta la implementación a la herramienta y al equipo que la mantendrá.

---

## Lista de seguridad antes de desplegar

- [ ] El agente resuelve un problema que realmente requiere autonomía.
- [ ] Cada herramienta tiene propósito, argumentos, salida y permisos explícitos.
- [ ] El sistema establece identidad y valida argumentos con datos confiables.
- [ ] Datos de pago y de otros clientes quedan fuera de la memoria del agente.
- [ ] Acciones financieras, irreversibles, fuera de política o con impacto a terceros requieren aprobación humana.
- [ ] Hay parada por éxito, máximo de iteraciones, presupuesto y ruta de escalamiento.
- [ ] Se detectan llamadas repetidas y se validan fallas de herramientas.
- [ ] Datos de usuario, páginas y herramientas se tratan como datos no confiables, no como instrucciones.
- [ ] Se probaron casos normales, límites y adversarios; ninguna invariante falló.
- [ ] Las pruebas corrieron varias veces y tras cambios relevantes.
- [ ] Las pruebas iniciales usan datos simulados; las credenciales se guardan en secretos.
- [ ] El costo, monitoreo, logs y responsabilidades operativas están definidos.
- [ ] La especificación y la arquitectura coinciden, incluidos los límites de alcance.

## Glosario breve

- **Agente:** sistema que decide y actúa hacia un objetivo mediante herramientas y un bucle de control.
- **Automatización cognitiva:** flujo fijo con una tarea de IA para interpretar, extraer o clasificar información.
- **Bucle de control:** mecanismo que valida y ejecuta acciones, observa resultados y detiene el ciclo.
- **Invariante:** regla que debe cumplirse en todos los casos, como no exponer datos de otro cliente.
- **Mínimo privilegio:** conceder solo los accesos imprescindibles para la tarea.
- **Memoria de tarea:** contexto temporal acumulado durante una ejecución.
- **Especificación:** definición del comportamiento, alcance y límites escrita para revisión humana.
- **Arquitectura:** plan técnico de herramientas, datos, controles y pruebas que permite implementar la especificación.

## Preguntas de repaso

1. ¿Qué evidencia mostraría que una automatización simple basta?
2. ¿Quién valida una llamada a herramienta antes de ejecutarla?
3. ¿Qué debe pasar al agotarse el máximo de iteraciones?
4. ¿Qué diferencia hay entre memoria de tarea y datos persistentes?
5. ¿Qué casos adversarios probarías antes del despliegue?
6. ¿Qué riesgo cubre cada invariante de tu agente?
7. ¿Qué debe documentar la arquitectura que no basta con decir en la especificación?
8. ¿Qué defectos encontrados en el prototipo impiden aprobarlo?

## Cómo aplicar lo aprendido

Para un proceso nuevo, registra entradas, volumen, datos, fuentes, autonomía necesaria y costo; elige el escalón mínimo. Después escribe la especificación, conviértela en arquitectura, usa datos simulados, define invariantes y prueba el recorrido completo antes de conectar sistemas reales.

## Material relacionado

- [Referencia práctica: ideas clave y seguridad](referencia-practica-agentes-ia.md)
- [Autoestudio de Claude Code, clases 1 a 7](autoestudio-claude-code-clases-1-a-7.md)
- [Manual reproducible de Mission Control Lab](reproduction-manual.md)
- [Curso de Fundamentos de Agentes con IA en Platzi](https://platzi.com/cursos/construir-agentes-ai/)
