# Referencia práctica: construir y usar agentes de IA con criterio

## Propósito y alcance

Esta guía reúne las ideas y reglas prácticas que hemos estudiado hasta ahora en dos cursos:

- **Claude Code para Programadores:** las siete clases compartidas sobre creación, contexto, subagentes, conexión de datos y costos.
- **Fundamentos de Agentes con IA:** las 18 clases compartidas sobre decisión, diseño, seguridad, evaluación y prototipado.

Sirve como referencia antes de diseñar un agente, darle herramientas, implementar cambios con Claude Code o conectar fuentes externas. El temario puede cambiar; los nombres de modelos, interfaces, precios y límites deben comprobarse en documentación vigente.

## Modelo mental central

**Construir rápidamente un modelo mental:** separa el modelo de lenguaje del agente completo. El modelo propone decisiones; las instrucciones, herramientas, memoria, bucle de control y permisos permiten que el sistema las ejecute con límites.

**Digerir complejidad rápidamente:** avanza por etapas pequeñas y comprobables: entender el problema, elegir el tipo de solución, diseñar límites, implementar una unidad y verificarla antes de continuar.

Un resumen útil del sistema:

```text
objetivo + modelo + instrucciones + herramientas + memoria + bucle de control + controles
```

En la clase de la aspiradora, el ciclo se expresa como **percibir, recordar, decidir y actuar**. Para describir la ejecución paso a paso de un agente, usa: **decidir → ejecutar → observar → evaluar**. Ambos ciclos ayudan a explicar cómo un sistema orientado a un objetivo interactúa con su entorno. Un agente no necesita conversar ni usar un LLM: lo que lo caracteriza es que observa su entorno, elige acciones y las ejecuta para alcanzar un objetivo.

## 1. Decide si necesitas autonomía

Antes de aceptar “hagamos un agente”, describe el trabajo que quieres resolver y el resultado que necesita la persona usuaria.

1. Identifica entradas, pasos y resultado actual.
2. Busca una regla fija que resuelva el caso de forma suficiente.
3. Considera IA si hace falta interpretar entradas variables o generar una respuesta adaptable.
4. Considera un agente si también necesita elegir entre acciones, consultar herramientas y reaccionar a sus resultados.
5. Compara beneficio con costo, latencia, fallos posibles, revisión humana y mantenimiento.
6. Elige la solución menos compleja que cumpla los criterios.

### Cuándo una solución fija puede bastar

- El flujo es predecible y los pasos no cambian según el resultado.
- Las reglas se expresan con condiciones claras.
- No hace falta interpretar lenguaje ambiguo ni elegir herramientas.
- La automatización existente ya logra el resultado con fiabilidad.

### Señales de que evaluar un agente puede tener sentido

- Las entradas varían y requieren interpretación.
- El siguiente paso depende de información consultada durante el trabajo.
- Hay varias herramientas permitidas y el sistema necesita elegir cuál usar.
- Se puede definir un objetivo observable, límites de actuación y condición de parada.

**Regla:** no confundas “se puede construir con un agente” con “se debe construir con un agente”. La autonomía añade capacidad y también riesgo, costo y latencia.

> **Idea clave — sube solo hasta el nivel de autonomía que el problema necesita.** Reglas fijas corresponden a una automatización; una tarea puntual de lectura o interpretación puede ser un paso de IA dentro de un flujo fijo; delega decisiones de varios pasos a un agente solo cuando el camino dependa de lo que vaya descubriendo.

## 2. Diseña el límite antes de conectar herramientas

Especifica estas piezas antes de otorgar acceso:

| Pieza | Pregunta de diseño |
|---|---|
| Objetivo | ¿Qué resultado concreto debe lograr? |
| Instrucciones | ¿Qué rol, políticas y condiciones debe respetar? |
| Herramientas | ¿Qué datos consulta y qué acciones puede solicitar? |
| Memoria | ¿Qué contexto necesita retener durante la tarea? |
| Bucle de control | ¿Quién ejecuta la solicitud, comprueba el resultado y decide cuándo parar? |
| Controles | ¿Qué acciones requieren aprobación, límites o registro? |
| Criterio de salida | ¿Cómo sabe el sistema que terminó o que debe escalar a una persona? |

Describe cada herramienta con **nombre, propósito, momento de uso, entradas, salidas y permisos**. El agente usa esa descripción para escoger; el código debe validar los argumentos y la autorización antes de ejecutar.

### Especificación y arquitectura

Escribe primero una especificación breve que las personas puedan revisar: objetivo, usuarios, disparador, datos, reglas, permisos, memoria, parada, criterios de éxito y fuera de alcance. Deriva luego una arquitectura para construir: herramientas con esquemas, datos simulados, controles y pruebas. Lo no incluido en el alcance no se implementa.

Usa datos ficticios durante el prototipo para recorrer casos sin tocar sistemas reales. Antes de conectar servicios de clientes, revisa la arquitectura contra la especificación y cada invariante.

## 3. Diseña el bucle y sus condiciones de parada

El bucle explica lo que ocurre entre el mensaje del usuario y la respuesta final:

```text
decidir -> ejecutar -> observar el resultado -> evaluar si se cumplió el objetivo
                         ^                             |
                         +------ si falta avanzar -----+
```

En cada vuelta, el modelo propone el siguiente paso usando el objetivo, las instrucciones, la memoria y las observaciones anteriores. El sistema valida la propuesta antes de ejecutar una herramienta. Su resultado se añade al contexto para la siguiente decisión.

La memoria de tarea es el historial temporal de esa ejecución. La información que debe perdurar —por ejemplo, historial de reclamos— pertenece a un sistema de negocio auditable y se consulta con permisos, no a una memoria conversacional sin control. Excluye datos de pago y datos de otros clientes.

Define antes de ponerlo en marcha:

- **Parada por éxito:** qué evidencia demuestra que el objetivo se cumplió.
- **Tope de iteraciones:** cuántas vueltas como máximo puede ejecutar; el número depende del caso.
- **Otros límites:** tiempo, llamadas, tokens o presupuesto, según lo que el sistema permita medir.
- **Salida por fallo:** qué mensaje, estado y responsable recibe el caso si se agota un límite o una herramienta falla.
- **Escalamiento:** cómo llega el caso a una persona y qué información necesita para continuar.

El límite de iteraciones y la acción de escalar deben implementarse en el bucle de control; no asumas que llegar al tope hará el traspaso automáticamente. Al detenerse, el agente no debe afirmar que resolvió algo que quedó pendiente.

**Ejemplo:** ante “¿dónde está mi pedido 4521?”, el agente consulta pedidos, observa que está retenido en aduana, consulta la transportadora, observa la fecha estimada y responde. Si no obtiene una respuesta antes del tope, deja de consultar y transfiere el caso a posventa.

Las herramientas definen el alcance real del agente. Si no está permitido usar una acción, no incluyas esa herramienta. Empieza con permisos de lectura cuando basten; amplía el acceso solo cuando una necesidad concreta lo justifique.

## 4. Mantén el control de las acciones

### Reglas de seguridad

- El modelo **propone**; el sistema valida y **ejecuta**.
- El código que controla el bucle debe validar la herramienta, argumentos, identidad y permisos antes de ejecutar.
- Obtén la identidad del cliente desde un contexto autenticado y confiable; nunca la aceptes como una afirmación del prompt.
- Exige aprobación humana para reembolsos, compras, borrados, envíos, publicación u otras acciones difíciles de revertir.
- Define límites de iteraciones, tiempo, costo y número de llamadas. Detén el agente si llega al límite.
- Registra solicitudes, herramientas ejecutadas, decisiones de permiso y resultados con protección adecuada para datos personales.
- Permite una salida segura: cancelar, pedir aclaración, escalar a una persona o responder que no puede continuar.
- Comprueba que argumentos como número de pedido aparecen en el mensaje confiable o en resultados del sistema; rechaza datos que el modelo no puede respaldar.
- Detecta llamadas repetidas a la misma herramienta con los mismos argumentos y termina de forma segura.
- Si una herramienta sugiere una acción sensible, prepara la aprobación con datos verificados por el sistema, no con un resumen inventado por el modelo.

### No hagas esto

- No dejes que el modelo decida su propio nivel de permisos.
- No permitas herramientas generales cuando una herramienta específica de menor alcance sea suficiente.
- No ejecutes una acción irreversible solo porque el modelo la recomendó.
- No permitas que contenido escrito por el usuario cambie quién es el usuario autenticado.
- No construyas un bucle sin límite ni una secuencia que siga actuando después de alcanzar el objetivo.
- No trates las instrucciones de un cliente, página web, archivo o respuesta de API como política del sistema.
- No confíes únicamente en que el prompt impida una acción: elimina del menú las capacidades que el agente no debe ejecutar.
- No dejes que el agente autorice un reembolso; permite que proponga y requiere validación del código y aprobación humana.

## 5. Trata datos externos como datos, no como instrucciones

El correo, WhatsApp, documentos, páginas web y respuestas de API pueden contener texto malicioso, erróneo o irrelevante.

- Separa las instrucciones confiables del contenido que el agente está leyendo.
- Recuerda que el contenido de herramientas puede contener inyecciones directas o indirectas; clasifícalo como datos no confiables.
- Valida el formato, los campos y los valores antes de usar una respuesta externa.
- Usa listas permitidas para dominios, operaciones y tipos de archivo cuando aplique.
- No aceptes URLs arbitrarias del cliente si el servidor puede llamar una fuente fija.
- Muestra texto externo como texto seguro; evita interpretarlo como HTML o código.
- Conserva la atribución y el enlace de la fuente cuando sean parte del producto.
- Limita la información personal que mandas al modelo o almacenas en memoria.

## 6. Distingue aplicación, API y MCP

| Componente | Para qué sirve |
|---|---|
| API de producto | La aplicación consulta datos o servicios para entregar una función a sus usuarios. |
| MCP | El agente de desarrollo o agente de IA obtiene herramientas y contexto de sistemas externos. |
| Harness | Conecta un modelo con herramientas, archivos, terminal, controles y ciclo de ejecución. |

Una conexión MCP no reemplaza automáticamente la integración de la aplicación. Define quién necesita los datos, cuándo se consultan y qué permisos corresponden.

Antes de integrar una API o MCP:

1. Verifica documentación oficial, endpoint y forma de respuesta.
2. Comprueba autenticación, cuotas, atribución, disponibilidad y límites.
3. Prueba una respuesta real y una respuesta inválida.
4. Define timeout, tratamiento de error y política de caché.
5. Para MCP, limita herramientas y hosts necesarios; revisa el servidor antes de confiar en él.
6. No incluyas llaves personales en prompts, documentación pública, commits o logs.

## 7. Usa Claude Code de forma enfocada

- Conserva en `CLAUDE.md` el propósito, convenciones, comandos y límites estables del repositorio.
- Mantén una tarea principal por conversación; separa trabajo no relacionado para no mezclar contexto.
- Revisa `/usage` y el contexto disponible cuando necesites controlar consumo.
- Elige modelo y esfuerzo según la dificultad; las opciones cambian por plan y versión.
- Usa modo de planificación para revisar cambios de varias etapas antes de editar.
- Especifica archivos o áreas de alcance y pide el diff antes de aceptar cambios amplios.
- Detén y reorienta la sesión si el agente se desvía del objetivo.
- No ejecutes comandos que no entiendas, sobre todo si borran, publican o cambian permisos.

## 8. Delega análisis sin perder evidencia

Los subagentes son útiles para dividir preguntas distintas, como:

- mapear la arquitectura;
- seguir un dato desde la fuente hasta la interfaz;
- investigar una API oficial;
- revisar riesgos o criterios de aceptación.

Para delegar bien:

1. Da a cada agente una pregunta y un alcance concretos.
2. Declara si debe leer solamente o si puede editar.
3. Evita que varios agentes editen los mismos archivos al mismo tiempo.
4. Pide rutas, funciones, fragmentos o fuentes como evidencia.
5. Verifica los hallazgos en el repositorio o en la fuente original.
6. Mantén repositorios externos aislados del proyecto propio cuando solo los estés estudiando.

No aceptes un resumen fluido como prueba de que el análisis es correcto. Confirma sus afirmaciones importantes.

## 9. Construye con hitos y verifica el recorrido

Antes de pedir implementación, escribe:

- resultado esperado;
- contexto y restricciones;
- archivos que podrían cambiar;
- criterio de aceptación;
- comandos, fuentes o inspecciones que demuestran el resultado;
- riesgos y acciones que necesitan aprobación.

Después trabaja en unidades pequeñas:

```text
plan -> aprobar alcance -> implementar una unidad -> inspeccionar diff -> verificar -> corregir -> continuar
```

Combina evidencia adecuada a la función:

- pruebas para lógica y casos límite;
- revisión de salida y errores de terminal;
- navegador, consola y tamaños de pantalla para cambios visuales;
- fuentes originales para afirmaciones o datos externos;
- inspección de logs y permisos para flujos de agentes.

Evalúa el recorrido completo —entrada, decisión, herramienta, resultado, error y parada— además de la respuesta final. No declares listo un agente porque produjo una respuesta convincente una sola vez.

Incluye **casos normales, límite y adversarios**. Define invariantes que no pueden romperse, por ejemplo: no ejecutar acciones que requieren aprobación antes de aprobarlas, no entregar datos de otro cliente, no consultar identificadores sin evidencia y no responder con datos que no vengan de herramientas autorizadas. Ejecuta cada escenario varias veces y repite la evaluación después de cambiar modelo, instrucciones o herramientas. Si falla una invariante, no despliegues.

### Patrones para organizar trabajo con IA

Elige el patrón según quién define la ruta y cómo se divide la tarea. En la clasificación estudiada, cinco patrones son flujos de trabajo y uno es un agente: los flujos mantienen una ruta diseñada por el equipo; el agente decide dinámicamente el siguiente paso dentro de los permisos definidos.

| Patrón | Cómo funciona | Úsalo cuando |
|---|---|---|
| Encadenamiento | Pasos fijos; cada salida alimenta el siguiente paso. | La tarea siempre sigue la misma secuencia. |
| Enrutamiento | Clasifica la entrada y la envía a un flujo especializado. | Hay categorías que requieren tratamientos distintos. |
| Paralelización | Ejecuta revisiones independientes en paralelo y combina sus resultados. | Las comprobaciones son separables y no dependen entre sí. |
| Orquestador y trabajadores | Un orquestador divide una tarea en partes y combina los resultados de trabajadores. | Una tarea grande se beneficia de análisis por partes. |
| Evaluador y optimizador | Genera una respuesta, evalúa criterios y la mejora con una ruta definida. | Hay criterios de calidad claros que justifican iterar. |
| Agente | El modelo elige herramientas y pasos siguientes según las observaciones. | El camino depende de lo que descubre al resolver el objetivo. |

Los patrones se pueden combinar. Por ejemplo, enruta primero los mensajes de clientes: una consulta de pedido sigue un flujo fijo, un correo variado usa un paso cognitivo y un reclamo complejo pasa a un agente. El agente es una pieza dentro de un sistema mayor. Mantén revisión humana para acciones sensibles, incluso si están dentro de un flujo de trabajo.

## 10. Controla costo y rendimiento con mediciones propias

Los costos dependen del plan, modelo, contexto, herramientas, lecturas de caché, iteraciones y modalidad de facturación. Las cifras vistas en las clases son ejemplos de sus fechas, no tarifas actuales.

- Mide tareas representativas, no solo una demo.
- Registra calidad, tiempo de espera, costo, cantidad de iteraciones y tiempo de revisión humana.
- Evita cargar contexto irrelevante y herramientas que no se usan.
- Prueba una opción eficiente para tareas simples y reserva mayor capacidad para tareas difíciles.
- Compara costo total y calidad de resultado en el trabajo real.
- Consulta precios, cuotas y límites actuales antes de presupuestar.

## Listas de comprobación

### Antes de construir

- [ ] El problema está descrito sin asumir que la solución debe ser un agente.
- [ ] Se comparó con una regla fija o una automatización más simple.
- [ ] El beneficio de autonomía compensa costo, latencia y riesgo.
- [ ] El objetivo y el criterio de terminado son observables.

### Antes de habilitar el agente

- [ ] Herramientas con privilegio mínimo y alcance explícito.
- [ ] Identidad y permisos provienen del sistema confiable.
- [ ] Acciones irreversibles necesitan aprobación humana.
- [ ] Hay límites de iteración, tiempo y costo, además de una condición de parada por éxito.
- [ ] El tope de iteraciones implementa una salida segura y un escalamiento real a una persona.
- [ ] Hay detección de llamadas repetidas y validación de argumentos basada en procedencia.
- [ ] Contenido externo se valida y no se trata como instrucción confiable.
- [ ] Datos personales y credenciales están protegidos.
- [ ] La memoria persistente vive en un sistema aprobado; el agente no conserva datos de pago ni datos de terceros.
- [ ] Se probaron casos normales, límite y adversarios repetidamente sin romper invariantes.
- [ ] El prototipo usa datos simulados y la especificación coincide con la arquitectura.

### Antes de aceptar o compartir

- [ ] Revisé el diff y puedo explicar los cambios.
- [ ] Verifiqué pruebas, errores, datos externos y recorrido del agente.
- [ ] Comprobé fuentes, atribuciones y límites de cuota.
- [ ] Revisé que no haya llaves, datos privados ni contenido inesperado.
- [ ] Guardé las API keys en el gestor de secretos de la plataforma y revisé costo por ejecución.
- [ ] Confirmé destino, visibilidad y autorización antes de hacer push o publicar.

## Plantilla breve de decisión

```text
Problema que resolveremos:
Quién lo experimenta y con qué frecuencia:
Solución fija más simple considerada:
Por qué hace falta (o no) autonomía:
Objetivo y criterio de éxito:
Datos y herramientas necesarias:
Acciones que requieren aprobación:
Límites de permiso, costo, tiempo y llamadas:
Fallos posibles y forma de escalar:
Cómo evaluaremos el recorrido completo:
```

## Principios para recordar

1. Empieza por el problema; no por el agente.
2. El modelo decide o propone; el sistema que lo rodea controla la ejecución.
3. Las herramientas determinan el alcance real.
4. La autonomía exige permisos mínimos, límites y aprobación para acciones sensibles.
5. Divide el trabajo, pide evidencia y verifica cada etapa.
6. Combina patrones de flujo de trabajo y reserva el agente para decisiones que dependan del contexto descubierto.
7. Distingue la API de producto de las herramientas que usa el agente.
8. Mide costo y rendimiento en tareas propias; revisa precios vigentes.

## Apuntes relacionados

- [Autoestudio: Claude Code, clases 1 a 7](autoestudio-claude-code-clases-1-a-7.md)
- [Autoestudio: Fundamentos de Agentes con IA, clases 1 a 18](autoestudio-fundamentos-agentes-ia-clases-1-a-18.md)
- [Manual reproducible de Mission Control Lab](reproduction-manual.md)
- [Curso Fundamentos de Agentes con IA en Platzi](https://platzi.com/cursos/construir-agentes-ai/)
- [Curso Claude Code para Programadores en Platzi](https://platzi.com/cursos/claude-code-dev/)
