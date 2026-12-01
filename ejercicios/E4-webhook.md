# E4 · Un webhook de prueba (15 minutos)

Con una API, tú preguntas. Con un **webhook**, el servicio te avisa cuando pasa algo: llega un formulario, entra un pago, se publica algo. Hoy ves llegar un aviso a una dirección tuya.

## Nivel A · Sigue

1. Abre https://webhook.site. Te da una **dirección única** (Your unique URL). Cópiala.
2. Pide a tu agente:

   > Envía a esta dirección [pega tu URL de webhook.site] un mensaje en formato JSON con tres campos: nombre (mi nombre de pila), curso ("COMUNIA") y mensaje ("hola desde mi agente"). Usa una petición POST. Enséñame la orden que usas.

3. Vuelve a webhook.site: verás llegar la petición con su JSON.

## Nivel B · Tu tarea

> Envía a mi dirección de webhook.site el resultado de E3 en JSON: fecha de referencia, regla aplicada, número de resultados y total.

Así es como, mañana, un flujo automático recibirá datos de otro sistema.

## Nivel C · Vuela

> Escribe un script que consulte la API del INE de E3 y envíe un aviso a mi webhook **solo si** el último valor ha cambiado respecto a la última vez. Guarda el último valor en un archivo para comparar.

## Evidencia

En `portfolio/`: captura de lo que llegó a webhook.site.

Aviso: webhook.site es público para quien tenga tu dirección. No envíes datos personales.
