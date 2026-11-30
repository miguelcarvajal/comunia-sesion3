# Chuleta: todo lo que vas a pegar

Copia, cambia lo que va entre [corchetes] y pega en tu agente.

## Para empezar

> Lee AGENTS.md y README.md y explícame en cinco líneas qué hay en esta carpeta y qué vamos a hacer hoy. No cambies nada.

> ¿Qué servidores MCP tienes disponibles ahora mismo? Para cada uno, dime en una línea para qué sirve.

> Vamos con [E3] nivel [A]. Lee el ejercicio y guíame paso a paso.

## Direcciones

| Qué | Dirección |
|---|---|
| API del INE (paro, Alicante) | https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/65349?tv=3:283910&tv=18:454&tv=115:4&nult=4 |
| Tabla en la web del INE | https://www.ine.es/jaxiT3/Tabla.htm?t=65349 |
| Catálogo de MCP de datos públicos | https://reforma-digital.es/developers/mcp |
| Subvenciones | https://reforma-digital.es/mcp/subvenciones |
| Licitaciones | https://reforma-digital.es/mcp/contratacion |
| BOE | https://reforma-digital.es/mcp/boe |
| BORME | https://reforma-digital.es/mcp/borme |
| Ayuntamientos | https://reforma-digital.es/mcp/municipios |
| INE (por MCP) | https://reforma-digital.es/mcp/ine |
| Webhook de prueba | https://webhook.site |
| Publicar una carpeta | https://app.netlify.com/drop |

## E1 · Briefing (camino web)

> **Fuentes:** mi calendario de hoy y el correo de las últimas 24 horas.
> **Tarea:** prepara mi briefing: reuniones, pendientes y urgencias.
> **Formato:** tres bloques, diez líneas como máximo, con enlace a cada correo.
> **Límite:** no respondas ni muevas nada: solo lee y resume.

## E1 · Briefing (camino carpeta)

> Usa los servidores MCP subvenciones y boe. Prepara un briefing en `briefing.md` con dos bloques: (1) las cinco convocatorias de ayudas abiertas más recientes relacionadas con [eficiencia energética], con plazo y enlace; (2) las tres disposiciones del BOE de hoy que más pueden interesar a una pyme, con enlace. Diez líneas por bloque como máximo. Si un dato no aparece, escribe [FALTA].

## E2 · Preguntas por perfil

> ¿Qué ayudas para pymes de la Comunitat Valenciana están abiertas ahora? Dame plazo y enlace.

> ¿Qué licitaciones de obra se han publicado hoy en la provincia de Alicante? Si no hay, revisa más páginas hacia atrás.

> ¿Qué dice el texto vigente del Estatuto de los Trabajadores sobre el periodo de prueba? Cita el artículo y el enlace.

> ¿Cuál es la deuda viva del Ayuntamiento de [Elche] y cuánto tarda en pagar a sus proveedores?

## E3 · Tu primera API

> **Objetivo:** descarga los datos de esta dirección del INE: https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/65349?tv=3:283910&tv=18:454&tv=115:4&nult=8
> **Método:** escribe y ejecuta un pequeño script (o usa tu herramienta para leer webs si no hay Python). Enséñame la URL que usas.
> **Salida:** guarda `datos/mi_api.csv` con columnas periodo y valor, y un resumen de cinco líneas en `resumen.md`.
> **Límites:** no inventes campos. Si la API falla, dime el error.
> **Validación:** comprueba tres cifras del CSV contra la URL con la skill comprobar-cifras.

> Usa el servidor MCP ine para encontrar una tabla sobre [tema] para [territorio]. Dime su número y los filtros. Después descarga los datos con la API del INE, guárdalos en `datos/mi_tabla.csv` y explícame cada columna en una frase.

## E4 · Webhook

> Envía a esta dirección [tu URL de webhook.site] un mensaje en formato JSON con tres campos: nombre, curso ("COMUNIA") y mensaje ("hola desde mi agente"). Usa una petición POST. Enséñame la orden que usas.

## E5 · Panel

> Lee config.json y scripts/actualizar.py y explícame en cinco líneas qué hacen. Después cambia config.json para que el panel muestre [los datos de E3], ejecuta el script y abre web/index.html. Si no hay Python en mi equipo, dímelo antes de hacer nada.

## E6 · Tu harness

> Lee plantillas/seccion-agents.md. Con lo que hemos hecho hoy, propón una sección nueva para mi AGENTS.md: qué conectores y servidores MCP uso, qué permiso tiene cada uno, qué fuentes de datos consulto y cómo compruebo las cifras. Enséñamela antes de guardarla.

## Comprobar y guardar

> Comprueba tres cifras de lo que me has dado contra la fuente original y enséñame la tabla de comprobación.

> Guarda la evidencia de este ejercicio en portfolio/ con la plantilla plantillas/portfolio.md.
