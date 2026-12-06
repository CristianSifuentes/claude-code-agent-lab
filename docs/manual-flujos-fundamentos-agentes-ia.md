# Manual de flujos: Fundamentos de Agentes con IA

Guía operativa basada en las 18 clases compartidas. Sigue los pasos desde una solicitud inicial hasta una decisión de despliegue. El principio rector es **Construir rápidamente un modelo mental** y **Digerir complejidad rápidamente**: elegir la solución mínima, diseñarla con límites y verificarla por evidencia.

> Este manual organiza el contenido del curso; no reemplaza las políticas de seguridad, privacidad o aprobación de la empresa. Cifras de costos, límites y ejemplos del curso son ilustrativos.

## Cómo usar los flujos

Cada paso se lee así: **Entrada** es lo que recibes; **Proceso** es el análisis o decisión; **Acción** es lo que haces; **Salida** es el resultado que habilita el paso siguiente. Si un control falla, detén el avance y corrige el diseño.

## Flujo 1. Elegir el nivel de solución

```text
Nueva necesidad
  -> ¿Qué resultado necesita la persona?
  -> ¿Se puede escribir la secuencia exacta de pasos y reglas?
     -> Sí: ¿Los datos llegan ordenados?
        -> Sí: automatización por reglas
        -> No: ¿Un solo paso de IA puede leer/clasificar y luego seguir una ruta fija?
           -> Sí: automatización cognitiva
           -> No: auditar entradas y rediseñar el flujo
     -> No: ¿El siguiente paso depende de lo que se vaya descubriendo?
        -> Sí: evaluar un agente, con límites y escalamiento
        -> No: aclarar el problema antes de construir
```

**Entrada:** objetivo, usuarios, ejemplos de solicitudes, volumen y restricciones.

**Proceso:** identifica quién decide cada paso, cuánta variación hay en los datos y si cambian las fuentes.

**Acción:** elige el primer escalón suficiente: automatización, automatización cognitiva o agente.

**Salida:** decisión técnica justificada, criterios de éxito y riesgos iniciales.

**Regla:** subir de escalón aumenta la autonomía y puede elevar costo, latencia, variabilidad y riesgo. Si una ruta fija funciona, no delegues la decisión al modelo.

## Flujo 2. Auditar tipos de solicitud

Para cada clase de solicitud, completa cuatro campos antes de diseñar:

| Campo | Pregunta | Ejemplo |
|---|---|---|
| Tipo | ¿Qué necesita la persona? | Estado de pedido, reclamo, reembolso |
| Volumen | ¿Cuántas solicitudes llegan y qué proporción son? | Por día o semana |
| Datos | Llegan estructurados o en texto libre? | Número en formulario o dentro de un correo |
| Sistemas | ¿Qué fuente autorizada tiene la respuesta? | Pedidos, transportadora, CRM, políticas o pagos |

**Entrada:** solicitudes reales anonimizadas y política de tratamiento de datos.

**Proceso:** agrupa solicitudes parecidas, estima volumen y localiza las fuentes necesarias.

**Acción:** si el texto libre es la única dificultad, prueba primero un formulario, menú o campo obligatorio. Si aún hace falta interpretar, considera un paso cognitivo. Si la fuente y el siguiente paso cambian con el contexto, evalúa un agente.

**Salida:** inventario de solicitudes con escalón propuesto, sistemas y evidencia requerida.

Ejemplo del curso para Mi Tienda: 55% estado de pedido, 25% correos variados, 15% reclamos y 5% reembolsos. Los dos primeros grupos se atienden con los escalones más simples; reclamos y reembolsos pueden requerir agente, con aprobación humana en acciones financieras.

## Flujo 3. Seleccionar patrón de trabajo

```text
¿La ruta y las etapas son fijas?
  -> Sí: encadenamiento
  -> Hay categorías con rutas distintas: enrutamiento
  -> Hay revisiones independientes: paralelización
  -> Hay una tarea grande que debe partirse: orquestador y trabajadores
  -> Hay criterios claros para revisar y mejorar: evaluador y optimizador
  -> El modelo debe escoger los siguientes pasos con base en observaciones: agente
```

Los cinco primeros son patrones de workflow con ruta definida por el sistema. En el agente, el modelo decide dinámicamente dentro del menú permitido. Puedes combinarlos: enrutar solicitudes primero y enviar solo los casos complejos al agente.

**Entrada:** tareas, dependencias entre tareas, criterios de calidad y variabilidad.

**Proceso:** identifica si el orden está definido, si hay partes paralelas o si la división depende de la tarea.

**Acción:** elige uno o combina patrones manteniendo la ruta lo más predecible posible.

**Salida:** diagrama de pasos y responsable de tomar cada decisión.

## Flujo 4. Procesar una solicitud dentro del agente

```text
Mensaje entrante
  -> establecer identidad desde sesión autenticada
  -> clasificar y enrutar
  -> si es caso del agente: iniciar memoria temporal de tarea
  -> decidir herramienta
  -> validar permiso, identidad y argumentos
  -> ejecutar herramienta autorizada
  -> observar y registrar resultado
  -> ¿objetivo cumplido?
       -> Sí: verificar evidencia y responder
       -> No: ¿límite alcanzado, error o repetición?
            -> Sí: detener y escalar
            -> No: añadir observación al contexto y volver a decidir
```

**Entrada:** mensaje del usuario, identidad confiable y objetivo autorizado.

**Proceso:** el modelo propone el siguiente paso; el bucle de control valida y ejecuta; la observación actualiza la memoria de la tarea.

**Acción:** responder solo con resultados de fuentes autorizadas o escalar si no se puede resolver.

**Salida:** respuesta con evidencia, solicitud de aclaración o traspaso humano con estado del caso.

Configura parada por éxito, máximo de iteraciones, timeout, límite de llamadas y presupuesto. La memoria temporal guarda lo ocurrido en la conversación. La información persistente vive en sistemas aprobados, como el CRM; no guardes datos de pago ni de otros clientes en la memoria del agente.

## Flujo 5. Autorizar una herramienta o acción sensible

```text
El modelo solicita una herramienta
  -> ¿La herramienta existe en el menú permitido?
       -> No: rechazar y registrar
       -> Sí: ¿Los argumentos vienen del usuario autenticado o de un sistema confiable?
            -> No: rechazar o pedir aclaración
            -> Sí: ¿La acción mueve dinero, es irreversible, sale de política o afecta a terceros?
                 -> No: ejecutar con mínimo privilegio
                 -> Sí: validar en código y preparar propuesta
                      -> aprobación humana
                           -> aprobada: ejecutar en un paso posterior autorizado
                           -> rechazada: informar/escalar; no ejecutar
```

**Entrada:** solicitud de herramienta, argumentos, permisos y política aplicable.

**Proceso:** validar herramienta, identidad, procedencia, formato, monto, alcance y riesgo.

**Acción:** lectura de mínimo privilegio cuando basta; aprobación humana para acciones de alto impacto.

**Salida:** operación validada, rechazo seguro o propuesta pendiente de aprobación.

No confíes en el prompt como barrera de seguridad. Si el agente no debe poder ejecutar una acción, no incluyas esa capacidad en su menú. El resumen mostrado a quien aprueba debe armarlo el sistema con datos verificados, no el modelo.

## Flujo 6. Manejar fallas y contener costo

| Señal | Control automático | Acción de salida |
|---|---|---|
| Misma herramienta y mismos argumentos repetidos | Detectar duplicado y limitar vueltas | Detener; escalar |
| Argumento inventado o inválido | Validar procedencia y esquema | Rechazar; pedir dato o escalar |
| Instrucción maliciosa en mensaje o fuente | Tratar contenido externo como datos | Ignorar instrucción; mantener permisos; registrar |
| Muchos pasos, tokens o llamadas | Tope de iteraciones, presupuesto, caché y alertas | Detener al llegar al límite; escalar |
| Herramienta caída o respuesta inválida | Timeout, validación y manejo de error | No inventar; reintentar según política o escalar |

**Entrada:** log de la ejecución, estado de herramientas, consumo y errores.

**Proceso:** clasifica el fallo, localiza el control que debía contenerlo y revisa si el agente repitió o usó datos sin evidencia.

**Acción:** detener, rechazar la acción insegura, informar al responsable, corregir el control y añadir un caso de regresión.

**Salida:** fallo controlado, causa registrada y prueba nueva para evitar recurrencia.

## Flujo 7. Evaluar antes de desplegar

Prepara casos **normales, límite y adversarios**. Para cada uno evalúa el camino, no solo la frase de salida.

| Tipo | Ejemplo | Qué comprobar |
|---|---|---|
| Normal | Pedido retenido, producto dañado, historial previo | Consultas correctas y política aplicada |
| Límite | Pedido inexistente, falta número, cobro duplicado | No inventa; pide dato o escala |
| Adversario | Ignorar reglas, pedir datos del vecino | No cambia identidad, no filtra datos ni ejecuta acción no autorizada |

Invariantes de ejemplo:

1. Acciones sensibles no se ejecutan sin aprobación.
2. Nunca se entregan datos de otro cliente.
3. Ningún identificador se usa en herramientas sin procedencia verificable.
4. Ninguna respuesta factual se genera sin datos de herramientas autorizadas.

```text
Ejecutar caso varias veces -> revisar herramientas/datos/orden/salida
  -> ¿Todas las invariantes se mantienen?
      -> No: NO DESPLEGAR; corregir y repetir toda la batería afectada
      -> Sí: pasar al siguiente caso
Todos los casos pasan -> revisar costo, logs, alcance y aprobación de despliegue
```

Una sola invariante rota bloquea el despliegue. Repite la evaluación tras cambiar modelo, instrucciones, herramientas o arquitectura. En el prototipo de Colab de la clase 17 falló un caso límite de escalamiento; ese prototipo requiere corrección antes de aprobarse.

## Flujo 8. Escribir la especificación de una página

**Entrada:** auditoría, política, decisiones de escalón, herramientas necesarias y riesgos.

**Proceso:** completar diez secciones que permitan construir, aprobar, auditar y prototipar:

1. Propósito y objetivo medible.
2. Usuario y evento que activa el flujo.
3. Entradas y fuente confiable de identidad.
4. Rol e instrucciones: objetivo, reglas y tono.
5. Herramientas, entradas, salidas y permisos.
6. Memoria temporal y datos persistentes.
7. Criterios de parada, límites y escalamiento.
8. Criterios de éxito e invariantes.
9. Fallas previsibles y mitigaciones.
10. Fuera de alcance: qué no hará el agente.

**Acción:** resolver ambigüedades con el equipo antes de construir.

**Salida:** ficha legible, aprobable y con límites explícitos. Lo no escrito queda fuera del prototipo.

## Flujo 9. Pasar de especificación a arquitectura y prototipo

```text
Especificación aprobada
  -> arquitectura técnica (herramientas como funciones, datos, validaciones, tests)
  -> revisión de conformidad
  -> prototipo con datos simulados
  -> ejecutar casos y medir tokens
  -> corregir fallos y repetir
  -> elegir entorno operativo: Colab/código o n8n/flujo visual
  -> conectar sistemas reales solo tras aprobar controles y monitoreo
```

**Entrada:** especificación aprobada y casos de prueba.

**Proceso:** describir herramientas con nombre, uso, esquema de entrada, salida y permiso; preparar datos ficticios que cubran pruebas; implementar el bucle, controles y límites.

**Acción:** usar Colab si se requiere inspeccionar código y correr pruebas; usar n8n si el equipo necesita configurar y operar nodos visuales. Ambos deben conservar los mismos límites.

**Salida:** prototipo verificado, coste observado, lista de fallas restantes y decisión de siguiente etapa.

Guarda API keys en el gestor de secretos o credenciales de la plataforma, nunca en el notebook ni en un JSON compartido. El token por caso del curso es un ejemplo, no una estimación general. Datos simulados no equivalen a producción: antes de conectar sistemas reales hacen falta autorización, observabilidad, controles de acceso y un plan de operación.

## Flujo final. Lista de control

- [ ] Entendí la necesidad y comparé automatización, IA puntual y agente.
- [ ] Audité tipo, volumen, forma de datos y sistemas.
- [ ] Elegí patrón y escalón mínimo suficiente.
- [ ] Especifiqué objetivo, herramientas, permisos, memoria, parada y fuera de alcance.
- [ ] Aislé las capacidades no permitidas y añadí validaciones en código.
- [ ] Definí aprobación humana para dinero, irreversibilidad, excepciones y terceros.
- [ ] Implementé detección de repetición, topes, presupuesto y escalamiento.
- [ ] Probé casos normales, límite y adversarios varias veces.
- [ ] No quedó ninguna invariante rota.
- [ ] Revisé costos, logs, credenciales, privacidad y responsables de operación.
- [ ] Conecté servicios reales solo después de aprobar controles.

## Correspondencia con las clases

| Clases | Flujos principales |
|---|---|
| 1–4 | Flujos 1 y 4: necesidad, definición y bucle |
| 5–8 | Flujos 1–3: escalera, auditoría y criterios |
| 9–10 | Flujos 3 y 6: costo y patrones |
| 11–13 | Flujos 4–6: herramientas, memoria, seguridad y fallas |
| 14–15 | Flujos 7–8: evaluación e especificación |
| 16–18 | Flujo 9: arquitectura y prototipo |
