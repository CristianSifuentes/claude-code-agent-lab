# Autoestudio: Claude Code para Programadores (clases 1 a 7)

## Para qué sirven estos apuntes

Este material reorganiza las siete clases para que puedas volver a ellas sin depender de la grabación. El propósito es **Construir rápidamente un modelo mental** de Claude Code y **Digerir complejidad rápidamente** al convertir ideas grandes en tareas que puedas observar, verificar y explicar.

Las cifras de precios, uso, benchmarks, límites y versiones que aparecen en la clase 7 y en ejemplos de modelos corresponden a la fecha y las fuentes mencionadas por el curso. Úsalas para entender cómo razonar sobre costo y rendimiento; consulta las fuentes actuales antes de contratar, presupuestar o elegir un modelo. Lo mismo aplica a nombres de comandos, modos y opciones de la interfaz: pueden variar entre versiones y planes.

## Mapa mental del curso

El curso sigue tres movimientos:

1. **Crear:** dar forma a una intención, preparar el contexto y construir algo verificable.
2. **Entender:** explorar código desconocido con tareas de análisis separadas y evidencia.
3. **Conectar:** acercar datos o herramientas externas al agente o a la aplicación con límites claros.

La idea que une los tres movimientos es:

> **Modelo + harness + instrucciones + herramientas + ciclo de verificación = agente útil bajo dirección humana.**

El modelo genera razonamiento y respuestas. El harness, como Claude Code, lo conecta con archivos, terminal y otras herramientas. Las instrucciones acotan el trabajo. La verificación contrasta el resultado con el código, las pruebas, el navegador o la fuente real. La persona desarrolladora conserva la responsabilidad de definir el objetivo, revisar los cambios y decidir qué aceptar.

## Cómo estudiar con este documento

Para cada clase:

1. Lee la pregunta central y el modelo mental.
2. Cubre la sección de ideas clave e intenta explicarla de memoria.
3. Ejecuta el ejercicio en un repositorio de práctica. Antes de editar, define qué resultado observable esperas.
4. Responde las preguntas de recuperación activa sin mirar las respuestas.
5. Anota qué evidencia confirma tu respuesta: archivo, comando, prueba, captura o fuente.

Evita memorizar nombres y cifras aislados. Lo importante es entender qué problema resuelve cada herramienta, qué límite tiene y cómo verificar que cumplió.

---

## Clase 1. Crear, entender y conectar

### Pregunta central

¿Cómo organizar el trabajo con agentes para explorar un proyecto grande y conectar información externa sin perder el control del contexto?

### Modelo mental

La clase usa la exploración espacial como analogía. Perseverance e Ingenuity representan agentes que recorren territorio desconocido y devuelven observaciones. En un repositorio, ese territorio es el código; el contexto es la selección de información y archivos que el agente necesita para una pregunta concreta.

El flujo se divide en tres actos:

- **Crear:** preparar proyecto y forma de trabajar, incluidos modos de esfuerzo y terminal.
- **Entender:** explorar repositorios grandes con subagentes y pedir mapas o explicaciones acotadas.
- **Conectar:** incorporar información externa mediante APIs y MCP, considerando límites y workflows.

### Ideas clave

- Un repositorio grande no se entiende leyendo cada archivo en orden; primero hay que ubicar estructura, entradas y recorridos importantes.
- Un subagente puede investigar una parte o dimensión del proyecto y devolver un informe para la sesión principal.
- El contexto debe ser relevante para la pregunta. Enviar más archivos no garantiza una respuesta mejor.
- Una API conecta una aplicación con datos o funciones de otro sistema.
- MCP conecta un agente con herramientas o fuentes que amplían lo que puede consultar o hacer.
- La aplicación y el agente de desarrollo pueden usar integraciones externas distintas y con propósitos diferentes.

### Vocabulario de la clase

- **Shell:** interfaz para ejecutar programas y comandos del sistema.
- **Esfuerzo:** nivel de razonamiento o cómputo asignado a una tarea; la disponibilidad y los nombres dependen del producto.
- **Contexto:** información disponible para el modelo en una interacción.
- **Subagente:** agente delegado con una tarea acotada que devuelve resultados a quien coordina.
- **API:** interfaz de software para solicitar datos o acciones a otro servicio.
- **MCP:** protocolo para ofrecer herramientas y contexto de otros sistemas a un modelo o agente.
- **Workflow:** secuencia repetible de pasos, condiciones y verificaciones.

> En la transcripción aparece “MSP” en una parte al hablar de conectar servicios. El término que se desarrolla en la clase y en el resto del curso es **MCP (Model Context Protocol)**.

### Ejercicio

Elige un repositorio que no conozcas. Sin editarlo, pide un mapa general, una explicación de la ruta de inicio y un informe separado del flujo de un dato. Compara si las respuestas señalan archivos y funciones concretas. Anota qué pregunta produjo la explicación más útil y qué contexto fue necesario.

### Recuperación activa

1. ¿Cuáles son los tres actos del curso y qué resultado busca cada uno?
2. ¿Por qué conviene limitar el contexto que recibe un agente?
3. Explica en tus palabras la diferencia entre una API de la aplicación y un MCP usado por Claude Code.

---

## Clase 2. LLM, harness y agente

### Pregunta central

¿Qué convierte un modelo de lenguaje en un sistema capaz de actuar sobre un proyecto?

### Modelo mental

Un LLM es el motor; el **harness** es el andamiaje que lo conecta con herramientas y lo hace operar en un ciclo. Una fórmula útil es:

```text
modelo de lenguaje + harness + herramientas + ciclo de acción/observación = agente
```

Claude Code es el harness de Anthropic para trabajar con modelos Claude. Codex, OpenCode, Pi, Hermes Agent y OpenClaude son ejemplos citados por la clase de otros harnesses o entornos. La compatibilidad concreta de cada uno cambia con el tiempo.

### Herramientas que aporta el harness

Según la clase, el harness permite que el agente:

- lea, cree, edite y elimine archivos;
- ejecute comandos de terminal;
- busque o consulte información externa cuando tiene esa herramienta habilitada;
- use MCP para conectar fuentes y herramientas;
- delegue algunas preguntas a subagentes que trabajan por separado.

El modelo puede proponer una acción; el harness la ejecuta según las herramientas, permisos y controles disponibles. Por eso conviene revisar permisos y cambios, especialmente antes de comandos destructivos o de publicar información.

### Permisos y límites

- Concede el nivel de acceso que la tarea requiere.
- Lee el diff antes de aceptar una edición importante.
- Si el agente empieza a actuar fuera del objetivo, deténlo y reorienta la tarea.
- Define guardrails en instrucciones del proyecto y en la configuración de permisos disponible.
- No asumas que un modo o nombre de permiso funciona igual en todas las versiones.

### Ejercicio

En una carpeta de práctica, pide al agente que cree un archivo pequeño. Observa qué herramienta usó, qué diff presenta y en qué momento pide autorización. Después pídele que explique qué archivos tocaría para una tarea mayor, pero que no los modifique. Compara el paso de lectura y planificación con el de escritura.

### Recuperación activa

1. ¿Qué aporta el harness que no tiene un LLM aislado?
2. Nombra cuatro tipos de herramientas que puede recibir un harness de programación.
3. ¿Por qué los permisos y la inspección del diff forman parte del trabajo técnico y no son un trámite?

---

## Clase 3. Preparar Claude Code, el proyecto y el contexto

### Pregunta central

¿Cómo iniciar una sesión útil, fijar el contexto del proyecto y administrar la interacción?

### Modelo mental

La demostración parte de una carpeta vacía llamada Perseverancia y usa la terminal integrada de un editor. La sesión se orienta con comandos, instrucciones del proyecto y tareas enfocadas. El archivo `CLAUDE.md` hace persistentes las decisiones que no quieres repetir en cada prompt.

### Comandos y conceptos mostrados

- Los **slash commands** se escriben con `/` y abren acciones o ajustes disponibles en Claude Code.
- `/model` permite elegir entre los modelos disponibles para la cuenta y la instalación.
- `/effort` ajusta el esfuerzo de razonamiento donde esa opción esté disponible.
- `/usage` muestra información de uso y presupuesto según el plan y el producto.
- `/clear` inicia una conversación con contexto nuevo.
- `/exit` termina la sesión de terminal.
- `Escape` detiene una acción. La clase también muestra usarlo dos veces para volver a un prompt previo; verifica el comportamiento de la versión instalada.
- La clase presenta entrada de voz y una status line personalizable. La disponibilidad depende de la versión y la interfaz.

Los nombres y valores de modelos, contexto y esfuerzo de la demostración son ejemplos fechados, no una recomendación permanente. Para una tarea simple, elige una opción eficiente; reserva más esfuerzo o un modelo más capaz para problemas con incertidumbre o varias partes.

### `CLAUDE.md` como contexto persistente

`CLAUDE.md` contiene instrucciones que ayudan a Claude Code a entender el objetivo y las convenciones del proyecto. Puede incluir:

- propósito y alcance;
- comandos de desarrollo y verificación;
- estructura y convenciones importantes;
- límites de edición;
- criterios de aceptación.

Debe ser conciso, preciso y mantenerse actualizado. No es un sustituto del README para personas ni una memoria ilimitada de cada conversación.

### Administrar la ventana de contexto

- Mantén una tarea principal por conversación siempre que sea práctico.
- Evita mezclar implementación, depuración no relacionada y preguntas laterales.
- Consulta el uso cuando el producto lo permita.
- Cierra o resume una etapa antes de iniciar otra que necesita contexto distinto.
- Recuerda que instrucciones, herramientas y conectores también ocupan contexto.

### Ejercicio

En un proyecto pequeño, crea o revisa `CLAUDE.md` con propósito, comandos y límites. Pide a Claude que resuma esas reglas y proponga un plan para una sola tarea. Revisa si su plan sigue las instrucciones antes de permitir cambios.

### Recuperación activa

1. ¿Qué tipo de información conviene guardar en `CLAUDE.md`?
2. ¿Por qué dividir tareas entre conversaciones puede mejorar el trabajo?
3. ¿Qué diferencia hay entre cambiar de modelo y cambiar el esfuerzo?

---

## Clase 4. Planear, construir y verificar un proyecto 3D

### Pregunta central

¿Cómo convertir una idea visual ambiciosa en una secuencia que el agente pueda construir y comprobar?

### Modelo mental

La clase solicita un paisaje marciano 3D y un modelo real del rover Perseverance. En vez de depender de una única instrucción vaga, define intención, plan, criterios observables y rondas limitadas de revisión.

### Las cuatro partes del pedido

1. **Intención:** qué experiencia se quiere crear y qué debe transmitir.
2. **Verificación:** comandos, pruebas, navegador, captura o revisión de consola que pueden comprobar el resultado.
3. **Límites:** alcance de cada mejora, herramientas permitidas y cantidad de rondas de corrección.
4. **Criterio de terminado:** condiciones visibles que permiten decidir si el resultado está listo.

### Plan Mode y ejecución

- Primero pide un plan sin editar.
- Comprueba que el plan corresponda a la intención y que incluya verificaciones.
- Guarda el plan si debe persistir; puede requerir salir del modo de solo lectura para crear el archivo.
- Aprueba hitos pequeños y revisa lo que cambia después de cada uno.
- Usa una rutina de verificación repetible para evitar ciclos de corrección sin fin.

La clase usa una escena de Marte como ejemplo: terreno ondulado, rocas, atmósfera polvorienta, luz cálida y lunas. Después agrega el rover, control con teclado, huellas y cámara de seguimiento. Son decisiones de diseño del ejemplo, no requisitos universales.

### Verificación iterativa

Para cada hito:

```text
construir una unidad -> ejecutar verificación -> observar salida -> corregir -> aceptar o ajustar alcance
```

Una captura ayuda a inspeccionar la composición visual; la consola y las pruebas ayudan a encontrar fallos técnicos. No prueban lo mismo, así que combínalas.

### Ejercicio

Describe una función visual en cuatro partes: intención, verificación, límites y criterio de terminado. Pide un plan, no código. Tras revisarlo, implementa solo la primera unidad; compara la página con el criterio y registra qué corregirías.

### Recuperación activa

1. ¿Qué cuatro partes hacen más verificable un prompt de construcción?
2. ¿Qué evidencia aporta una captura y qué evidencia aporta una prueba automatizada?
3. ¿Por qué limitar las rondas de corrección ayuda a dirigir el trabajo?

---

## Clase 5. Entender un repositorio desconocido con agentes paralelos

### Pregunta central

¿Cómo obtener un mapa útil de un código grande sin leerlo entero ni mezclarlo con el proyecto propio?

### Modelo mental

En la clase se estudia Open MCT de NASA, un sistema extensible de control de misión. El repositorio funciona como un núcleo donde se conectan fuentes de datos y componentes de visualización. La estrategia consiste en dividir la investigación por preguntas complementarias.

### Dos perspectivas de análisis

- **Mapa arquitectónico:** estructura, módulos importantes, puntos de entrada y extensiones.
- **Recorrido end-to-end:** cómo viaja un dato desde su fuente hasta que se presenta en una gráfica o tabla.

Cada agente debe tener una tarea, un alcance y una forma de reportar evidencia. Combinar informes distintos suele revelar conexiones que una sola pregunta amplia omite.

### Aislar el repositorio y validar el resultado

- Clona el repositorio desconocido fuera del proyecto en el que estás trabajando para evitar mezclar archivos.
- Declara si los agentes pueden leer solamente o también editar.
- Verifica que el agente está en el repositorio correcto.
- Pide rutas, nombres de funciones y evidencia en vez de una explicación sin referencias.
- No instales dependencias ni cambies el proyecto analizado si la tarea solo es entenderlo.

La clase también muestra un **artefacto**: una guía o interfaz renderizada para hacer la explicación más legible. Un artefacto es una forma de presentar el resultado; no sustituye la verificación de que sus afirmaciones corresponden al código.

### De la comprensión a la contribución

Una vez que entiendes una arquitectura y un flujo de datos, puedes identificar dónde conectar una función nueva. En la clase, el siguiente paso es aplicar lo aprendido a una simulación con datos de Perseverance. La secuencia importa: primero comprender la fuente y el flujo; luego integrar.

### Ejercicio

Elige un repositorio abierto. En una copia aislada, solicita dos análisis sin edición: un mapa arquitectónico y el viaje de una entidad de datos hasta una pantalla. Verifica al menos dos rutas y funciones de cada informe. Escribe una explicación de una página con referencias concretas.

### Recuperación activa

1. ¿Qué preguntas distintas responden el mapa de arquitectura y el recorrido del dato?
2. ¿Por qué se clona el repositorio fuera del proyecto propio?
3. ¿Cómo verificas que un informe generado representa el código real?

---

## Clase 6. Conectar APIs, MCP y datos reales

### Pregunta central

¿Cómo pasar de una simulación estática a una experiencia que usa información real de otro sistema?

### Modelo mental

Una **API** expone datos o acciones para que otro software los consuma. **MCP** define una forma de conectar modelos con herramientas o recursos externos. En el ejemplo, el rover se mantiene en la simulación y las imágenes o telemetría llegan desde los servicios NASA.

API y MCP pueden participar en una misma solución, pero no son sinónimos:

| Pieza | Quién la usa | Función típica |
|---|---|---|
| API de NASA | La aplicación o un servidor propio | Entregar datos que el producto presenta |
| MCP | Claude Code o el agente | Dar acceso a una herramienta o fuente durante el trabajo del agente |

Una herramienta MCP puede consultar una API, pero el producto también puede llamar una API directamente desde su servidor sin MCP. Decide por el caso de uso y la arquitectura.

### Flujo de integración

1. Define qué dato necesitas y qué pantalla o función lo usará.
2. Verifica la fuente oficial, endpoint, campos, atribución y límites.
3. Trae una muestra real y confirma su forma antes de implementar.
4. Valida y normaliza el contenido en un punto claro del sistema.
5. Maneja carga, respuesta vacía, datos inválidos y fallos de red.
6. Presenta crédito y enlace a la fuente cuando correspondan.
7. Usa MCP para investigar o consultar desde el agente si esa conexión aporta valor, con permisos y dominios acotados.

La clase muestra imágenes de las cámaras del rover y otros datos de telemetría. Las fechas, soles, distancias, campos y endpoints de la demostración son snapshots temporales: vuelve a consultar NASA antes de usar esos valores en un producto.

### Compartir el código

La demostración termina subiendo el trabajo a GitHub. Publicar es una decisión separada de construir: comprueba el repositorio, su visibilidad, los secretos y el contenido antes de hacer push. La instrucción del usuario y los permisos del equipo determinan cuándo hacerlo.

### Ejercicio

Elige una API pública. Escribe el flujo desde la solicitud hasta la interfaz, define los campos mínimos que consumirás y diseña un manejo de error. Si usas MCP, describe qué tarea del agente habilita y qué dominios puede consultar. Prueba por separado la llamada de la aplicación y la consulta del agente.

### Recuperación activa

1. ¿Qué diferencia práctica existe entre conectar una API a la aplicación y conectar un MCP al agente?
2. ¿Qué datos y límites debes investigar antes de implementar una API?
3. ¿Qué escenarios, además de respuesta exitosa, debe manejar la interfaz?

---

## Clase 7. Costo, contexto y rendimiento

### Pregunta central

¿Cómo pensar el costo de un agente de código sin reducir la decisión a un precio mensual o a una cifra aislada de tokens?

### Modelo mental

El costo del trabajo con IA depende de varias capas: plan o modalidad de facturación, modelo, longitud de entrada y salida, llamadas repetidas, contexto que se reenvía, caché, herramientas y número de iteraciones. La clase compara suscripciones con precios por token y muestra ejemplos de desarrolladores con patrones de uso muy distintos.

### Ideas clave de la explicación

- **Precio por token frente a suscripción:** una suscripción da un presupuesto de uso bajo reglas específicas; el pago por consumo puede variar con cada llamada. El punto de equilibrio depende del volumen y del plan.
- **No todos usan igual:** las facturas de varios perfiles pueden variar mucho. Un promedio no predice el costo de una persona concreta.
- **El contexto tiene costo:** instrucciones, herramientas y mensajes anteriores pueden formar parte de lo que el modelo procesa.
- **La caché importa:** cuando partes de un contexto se reutilizan, las lecturas de caché pueden tener tarifas distintas de una entrada nueva. El ahorro depende de la configuración y el patrón de repetición.
- **Más caro no garantiza mejor elección:** compara calidad en tu tarea, velocidad, límites, privacidad y costo total.
- **Más velocidad percibida no equivale a más productividad:** mide cuánto tarda en terminarse el trabajo y cuánto tiempo toma revisar y corregir.
- **La experiencia mejora la dirección:** tareas claras, prompts con aceptación y verificación consistente pueden reducir iteraciones fallidas.

La clase presenta cifras de precios, benchmarks, caché y casos individuales fechados. No las uses como tarifas actuales. La aplicación práctica de la lección es aprender a leer el modelo de costos y medir tu propio uso con fuentes vigentes.

### Marco sencillo para estimar un flujo

Antes de elegir plan, registra durante una tarea representativa:

| Variable | Pregunta |
|---|---|
| Frecuencia | ¿Cuántas sesiones y llamadas haces en un periodo? |
| Contexto | ¿Qué instrucciones, herramientas y archivos se vuelven a incluir? |
| Iteraciones | ¿Cuántas rondas de implementación y corrección requiere una tarea? |
| Modelo | ¿Qué calidad, velocidad y costo tiene para tu tarea concreta? |
| Revisión humana | ¿Cuánto tiempo toma revisar el diff, probar y corregir? |
| Límites | ¿Qué topes, renovaciones y reglas de uso establece el plan actual? |

Estima el costo total y el tiempo total, no solo el precio por millón de tokens. Compara al menos una tarea sencilla y otra compleja, y consulta la página oficial de precios antes de decidir.

### Ejercicio

Elige una tarea de programación repetible. Registra el objetivo, modelo usado, herramientas conectadas, contexto aproximado, número de iteraciones, tiempo de revisión y resultado. Repite con una instrucción más concreta y una selección de contexto más pequeña. Compara la calidad y el tiempo, sin asumir que una sola medición representa todas las tareas.

### Recuperación activa

1. ¿Qué factores además de los tokens nuevos pueden influir en el costo?
2. ¿Por qué un benchmark no basta para elegir un modelo para tu proyecto?
3. ¿Cómo distinguirías una mejora de productividad real de una sensación de rapidez?

---

## Integración: del primer prompt a un sistema de agentes

Este flujo resume lo aprendido y puede aplicarse al proyecto Mission Control Lab:

1. **Define el resultado:** qué necesita el usuario y cómo sabrás que funciona.
2. **Prepara el contexto:** revisa el repositorio y escribe en `CLAUDE.md` las reglas estables.
3. **Planifica:** divide el trabajo en hitos pequeños y con aceptación observable.
4. **Elige modelo y esfuerzo:** ajusta al tamaño e incertidumbre de la tarea; revisa consumo cuando aplique.
5. **Explora antes de editar:** usa lectura y subagentes con preguntas separadas.
6. **Conecta datos con intención:** verifica una API y distingue la integración del producto de las herramientas del agente.
7. **Implementa y revisa:** inspecciona diff, pruebas, navegador, consola y fuentes.
8. **Registra el aprendizaje:** documenta lo que otro desarrollador necesitará para repetirlo.
9. **Comparte con criterio:** verifica secretos, visibilidad y autorización antes de publicar.

## Plantilla reutilizable para pedir trabajo

```text
Resultado que necesito:
[Describe la capacidad desde el punto de vista de la persona usuaria.]

Contexto:
[Archivos, datos, restricciones y fuente de verdad que debe consultar.]

Plan:
Antes de editar, inspecciona el proyecto y presenta hitos, archivos afectados y riesgos.

Límites:
[Qué no debe cambiar, herramientas permitidas, permisos y alcance.]

Verificación:
[Comandos, pruebas, navegador, fuentes o evidencia esperada.]

Criterio de terminado:
[Condiciones concretas para aceptar el cambio.]

Al finalizar:
Resume el diff, las verificaciones ejecutadas, sus resultados y cualquier límite pendiente.
No publiques ni cambies visibilidad sin autorización explícita.
```

## Glosario breve

- **Agente:** modelo conectado a herramientas y a un ciclo que le permite actuar y observar resultados.
- **API:** interfaz de un sistema que permite a otro pedir datos o acciones.
- **Artefacto:** resultado presentado en una vista o sandbox para inspección.
- **Benchmark:** prueba estandarizada para comparar una dimensión del rendimiento; no predice todos los casos.
- **Contexto:** información disponible para el modelo durante una interacción.
- **Harness:** infraestructura que conecta un modelo con herramientas, controles y ciclos de ejecución.
- **MCP:** protocolo para conectar modelos con herramientas y fuentes externas.
- **Prompt:** instrucción que expresa objetivo, contexto, restricciones y forma de evaluar el resultado.
- **Subagente:** agente al que se delega una tarea acotada para devolver observaciones o trabajo.
- **Token:** unidad de texto que procesa el modelo; no equivale exactamente a una palabra.
- **Workflow:** pasos ordenados y repetibles para completar y verificar un resultado.

## Plan de repaso espaciado

- **Al terminar:** dibuja el mapa mental de tres actos y explica la fórmula del agente sin leer.
- **Al día siguiente:** reconstruye la diferencia entre API y MCP y escribe un prompt con aceptación.
- **Una semana después:** haz un mapa de un repositorio nuevo y verifica las afirmaciones con rutas.
- **Al aplicar al proyecto:** registra modelo, esfuerzo, herramientas, verificaciones e iteraciones para aprender qué funciona en tu caso.

## Material relacionado del repositorio

- [Manual reproducible del proyecto](reproduction-manual.md)
- [Laboratorio guiado de tres horas](three-hour-lab.md)
- [README y ejecución local](../README.md)
