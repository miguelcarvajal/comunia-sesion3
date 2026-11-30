# E3 · Tu primera API (35 minutos)

Una API es una dirección web que responde con datos. Primero la miras tú en el navegador; luego tu agente la usa por ti.

## Antes: juega con la URL

Abre esta dirección en el navegador:

https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/65349?tv=3:283910&tv=18:454&tv=115:4&nult=4

Es la tasa de paro de la provincia de Alicante/Alacant en los últimos cuatro trimestres (INE, Encuesta de Población Activa). Cambia `nult=4` por `nult=8` y recarga: salen ocho trimestres.

| Pieza | Qué significa |
|---|---|
| `DATOS_TABLA/65349` | La tabla 65349 del INE: tasas de actividad, paro y empleo por provincia y sexo. |
| `tv=3:283910` | Filtro: tasa de paro. |
| `tv=18:454` | Filtro: ambos sexos. |
| `tv=115:4` | Filtro: Alicante/Alacant. |
| `nult=4` | Los últimos cuatro periodos. |

## Nivel A · Sigue

> **Objetivo:** descarga los datos de esta dirección del INE: https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/65349?tv=3:283910&tv=18:454&tv=115:4&nult=8
> **Método:** escribe y ejecuta un pequeño script (o usa tu herramienta para leer webs si no hay Python). Enséñame la URL que usas.
> **Salida:** guarda `datos/mi_api.csv` con columnas periodo y valor, y un resumen de cinco líneas en `resumen.md`.
> **Límites:** no inventes campos. Si la API falla, dime el error.
> **Validación:** comprueba tres cifras del CSV contra la URL con la skill comprobar-cifras.

Abre el CSV con Excel y compara tres cifras con lo que ves en el navegador.

## Nivel B · Tu tarea

Busca una tabla del INE útil para tu sector (salarios, IPC, empresas, población de tu municipio…):

> Usa el servidor MCP ine para encontrar una tabla sobre [tema] para [territorio]. Dime su número y los filtros. Después descarga los datos con la API del INE, guárdalos en `datos/mi_tabla.csv` y explícame cada columna en una frase.

## Nivel C · Vuela

- **Otra API con clave:** AEMET OpenData (clave gratuita por correo). Copia `.env.example` como `.env`, pon la clave allí, **nunca en el chat**, y pide al agente que la lea de ese archivo.
- **Script repetible:** pide que el script quede en `scripts/` y que lo puedas ejecutar cada mes con una orden, como en el E6 de la sesión 2.

## Evidencia

En `portfolio/`: el prompt, el CSV y la tabla de las tres cifras comprobadas.
