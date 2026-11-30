# E2 · Un MCP para todos (15 minutos)

En la sesión 2 viste que TickTick se conecta pegando una URL: es un servidor MCP **remoto**. Hoy haces lo mismo con datos públicos de España. No hace falta cuenta ni clave.

## Los servidores

| Para | Nombre | URL |
|---|---|---|
| Ayudas y subvenciones | subvenciones | https://reforma-digital.es/mcp/subvenciones |
| Contratos públicos | licitaciones | https://reforma-digital.es/mcp/contratacion |
| Leyes y normas vigentes | boe | https://reforma-digital.es/mcp/boe |
| Empresas (altas, cargos, concursos) | borme | https://reforma-digital.es/mcp/borme |
| Cuentas de cada ayuntamiento | ayuntamientos | https://reforma-digital.es/mcp/municipios |
| Estadísticas oficiales | ine | https://reforma-digital.es/mcp/ine |

Hay más en el catálogo: https://reforma-digital.es/developers/mcp. Es un proyecto independiente y experimental: comprueba siempre la fuente que te devuelve.

## Nivel A · Sigue

1. **Elige uno** de la tabla.
2. **Añádelo:**
   - En esta carpeta (Claude Code, VS Code): ya están configurados; solo apruébalos.
   - En la web de Claude: Ajustes › Conectores › Añadir conector personalizado › pega la URL, sin autenticación.
   - En ChatGPT: hace falta activar el modo desarrollador.
   - En otro agente: pídele «Añade el servidor MCP remoto [nombre] con la URL [URL]».
3. **Pregunta** según tu perfil, por ejemplo:
   - Gestión: «¿Qué ayudas para pymes de la Comunitat Valenciana están abiertas ahora? Dame plazo y enlace.»
   - Obra: «¿Qué licitaciones de obra se han publicado hoy en la provincia de Alicante?»
   - RR. HH.: «¿Qué dice el texto vigente del Estatuto de los Trabajadores sobre el periodo de prueba? Cita el artículo.»
4. **Abre el enlace de la fuente** que te devuelve y comprueba que dice lo mismo.

Aviso: licitaciones solo lee lo publicado en las últimas horas. Si no sale nada, pide «revisa más páginas hacia atrás».

## Evidencia

En `portfolio/`: captura del servidor conectado, tu pregunta y la respuesta con su fuente.
