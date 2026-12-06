# Mission Control Lab

Un laboratorio práctico de tres horas para construir desde cero una aplicación pequeña con Claude Code y aprender a coordinar agentes con control y evidencia.

> **Construir rápidamente un modelo mental:** instrucciones + herramientas + subagentes + MCP conectan el razonamiento del modelo con un trabajo que puedes inspeccionar.
>
> **Digerir complejidad rápidamente:** mapea el problema, divide la investigación, conecta una fuente fiable y verifica el resultado con criterios observables.

## Qué vas a construir

Un briefing espacial que muestra NASA APOD y una galería de las imágenes recientes recibidas por el rover Perseverance. Presenta fechas, descripciones, atribución y enlaces a NASA; la galería no es una transmisión en vivo. Incluye estados de carga y error, tres subagentes de proyecto, una skill de flujo de trabajo, un servidor MCP de lectura limitado a hosts de NASA y comprobaciones reproducibles.

## Empezar

Requisitos: Node.js 20+, Claude Code y conexión a internet. La app no tiene dependencias de ejecución.

```sh
npm start
```

Abre [http://localhost:4173](http://localhost:4173). Para comprobar el código:

```sh
npm run check
```

Para habilitar el MCP del proyecto se necesita `uvx`; Claude Code preguntará si quieres confiar en el servidor `nasa-fetch`. El MCP solo permite consultar `science.nasa.gov`, `assets.science.nasa.gov` y `api.nasa.gov`. La aplicación puede funcionar aunque no conectes el MCP.

## El sistema de agentes

| Agente | Trabajo | Límite |
|---|---|---|
| `codebase-guide` | Mapea la arquitectura y rutas de un cambio. | Solo lectura; siempre cita archivos. |
| `source-researcher` | Verifica API, campos y atribución de NASA. | Investigación; no edita; prefiere fuentes oficiales. |
| `implementation-partner` | Implementa una función aprobada. | Alcance acotado; corre checks; no hace commits ni push. |

La skill `/mission-brief` convierte ese reparto en un proceso repetible de plan, implementación, verificación y reporte.

## Recorrido de tres horas

La [agenda de tres horas](docs/three-hour-lab.md) da el recorrido breve. El [manual reproducible](docs/reproduction-manual.md) parte de una carpeta vacía e incluye comandos, prompts, archivos esperados, salidas y solución de fallos. El [PDF para compartir con una empresa](docs/mission-control-lab.pdf) se genera desde ese manual.

## Arquitectura

```text
NASA APOD ---------------------> proxy fijo + caché 1 h -----> src/apod.js -+
NASA Perseverance raw images --> proxy fijo + caché 10 min --> src/mars.js --+-> public/app.js -> briefing
                                                                                   ^
                                                                      HTML + CSS responsivo

Claude Code -> CLAUDE.md + skill -> subagentes delimitados
                                  -> MCP Fetch con hosts NASA permitidos
```

El servidor consulta fuentes fijas de NASA y las entrega normalizadas con caché. El navegador no construye URLs externas para las APIs. La galería muestra las horas de captura y recepción por separado; si el feed falla, APOD sigue siendo independiente y queda el enlace al catálogo oficial. MCP ayuda a Claude Code a investigar fuentes NASA; no es una fuente de datos de la interfaz.

## Verificación

`npm run check` comprueba la sintaxis del servidor y los módulos del navegador y ejecuta pruebas sobre imágenes, vídeos y respuestas inseguras/incompletas. La guía incluye una pasada manual en navegador para revisar la conexión, errores, atribución y modo móvil.

## Fuente y límites

NASA migró APOD a su API WordPress en septiembre de 2026 y anunció el retiro del endpoint legacy el 1 de diciembre de 2026. Este laboratorio usa el endpoint actual: [NASA APOD API](https://science.nasa.gov/wp-json/wp/v2/apod-basic/?api_key=DEMO_KEY). `DEMO_KEY` tiene límites de uso bajos; solicita una clave propia para un uso sostenido. La respuesta remota se trata como dato no confiable y se muestra como texto. Fuente oficial: [NASA Open APIs](https://api.nasa.gov/).

Este prototipo no incluye autenticación, persistencia, despliegue ni uso de datos confidenciales. El feed de Perseverance es para visualizar imágenes públicas ya recibidas y publicadas, no para enviar órdenes al rover ni ver video en directo. No subas claves, secretos ni datos de la empresa a un modelo sin autorización organizacional.
