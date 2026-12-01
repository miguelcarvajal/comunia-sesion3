"""Descarga las tablas del INE de config.json y genera los CSV y la página web.

Se ejecuta a mano (python scripts/actualizar.py) o cada mañana en GitHub Actions.
Solo usa la biblioteca estándar de Python: no necesita paquetes adicionales, pero sí tener Python.
"""

import csv
import datetime as dt
import html
import json
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
API = "https://servicios.ine.es/wstempus/js/ES/DATOS_TABLA/{tabla}"
TABLA_WEB = "https://www.ine.es/jaxiT3/Tabla.htm?t={tabla}"


def descargar(fuente):
    """Pide una tabla del INE con sus filtros y devuelve las filas ordenadas por fecha."""
    params = [("tv", f) for f in fuente.get("filtros", [])]
    params.append(("nult", str(fuente.get("ultimos_periodos", 8))))
    url = API.format(tabla=fuente["tabla_ine"]) + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=60) as r:
        series = json.load(r)
    filas = []
    for serie in series:
        for d in serie.get("Data", []):
            fecha = dt.datetime.fromtimestamp(d["Fecha"] / 1000, tz=dt.timezone.utc)
            fecha = fecha + dt.timedelta(hours=12)  # evita saltos de día por la zona horaria
            filas.append({
                "serie": serie.get("Nombre", "").strip(),
                "fecha": fecha.date().isoformat(),
                "periodo": periodo(fecha, d.get("Anyo")),
                "valor": d.get("Valor"),
            })
    filas.sort(key=lambda f: (f["serie"], f["fecha"]))
    return url, filas


def periodo(fecha, anyo):
    """Etiqueta legible: 2026 T3 para datos trimestrales; 2026-07 para el resto."""
    if fecha.month in (1, 4, 7, 10) and fecha.day <= 2:
        return f"{anyo} T{(fecha.month - 1) // 3 + 1}"
    return fecha.strftime("%Y-%m")


def numero_es(valor):
    """12345.6 -> 12.345,60"""
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def guardar_csv(fuente, filas):
    # Una copia en datos/ (tu tabla de trabajo) y otra en web/datos/ (la que se publica).
    rutas = [RAIZ / "datos" / f"{fuente['id']}.csv", RAIZ / "web" / "datos" / f"{fuente['id']}.csv"]
    for ruta in rutas:
        ruta.parent.mkdir(parents=True, exist_ok=True)
        with ruta.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["serie", "fecha", "periodo", "valor"])
            w.writeheader()
            w.writerows(filas)
    return rutas[0]


def bloque_html(fuente, url, filas):
    validos = [f for f in filas if isinstance(f["valor"], (int, float))]
    maximo = max((f["valor"] for f in validos), default=1) or 1
    barras = "".join(
        f'<div class="fila"><span class="etq">{html.escape(f["periodo"])}</span>'
        f'<span class="barra" style="width:{f["valor"] / maximo * 100:.1f}%"></span>'
        f'<span class="num">{numero_es(f["valor"])}</span></div>'
        for f in validos
    )
    tabla = TABLA_WEB.format(tabla=fuente["tabla_ine"])
    return (
        f'<section><h2>{html.escape(fuente["nombre"])}</h2>{barras}'
        f'<p class="fuente">Fuente: INE, <a href="{tabla}">tabla {fuente["tabla_ine"]}</a> · '
        f'<a href="{html.escape(url)}">datos en JSON</a> · '
        f'<a href="datos/{fuente["id"]}.csv">CSV</a></p></section>'
    )


COLORES = ["#e1071b", "#1f6fd1", "#2a9d5c", "#d98e04"]


def grafico_html(grafico, filas_por_id):
    """Gráfico de líneas en SVG con una línea por fuente indicada en config.json."""
    series = []
    for i, id_fuente in enumerate(grafico["fuentes"]):
        puntos = {f["fecha"]: f for f in filas_por_id.get(id_fuente, []) if isinstance(f["valor"], (int, float))}
        etiqueta = grafico.get("etiquetas", [])[i] if i < len(grafico.get("etiquetas", [])) else id_fuente
        series.append((etiqueta, puntos))
    fechas = sorted({fecha for _, puntos in series for fecha in puntos})
    valores = [p["valor"] for _, puntos in series for p in puntos.values()]
    if not fechas or not valores:
        return ""
    ancho, alto, izq, der, arriba, abajo = 720, 320, 48, 16, 16, 56
    vmin, vmax = min(valores), max(valores)
    margen = (vmax - vmin) * 0.1 or 1
    vmin, vmax = vmin - margen, vmax + margen
    x = lambda i: izq + (ancho - izq - der) * (i / max(len(fechas) - 1, 1))
    y = lambda v: arriba + (alto - arriba - abajo) * (1 - (v - vmin) / (vmax - vmin))
    partes = []
    for k in range(5):
        v = vmin + (vmax - vmin) * k / 4
        partes.append(
            f'<line x1="{izq}" x2="{ancho - der}" y1="{y(v):.1f}" y2="{y(v):.1f}" class="rejilla"/>'
            f'<text x="{izq - 6}" y="{y(v) + 4:.1f}" text-anchor="end" class="eje">{numero_es(v)}</text>'
        )
    periodos = {}
    for _, puntos in series:
        for fecha, p in puntos.items():
            periodos[fecha] = p["periodo"]
    for i, fecha in enumerate(fechas):
        partes.append(
            f'<text x="{x(i):.1f}" y="{alto - abajo + 18}" text-anchor="middle" class="eje">'
            f'{html.escape(periodos[fecha])}</text>'
        )
    leyenda = []
    for n, (etiqueta, puntos) in enumerate(series):
        color = COLORES[n % len(COLORES)]
        trazo = [(x(fechas.index(f)), y(p["valor"])) for f, p in sorted(puntos.items())]
        partes.append(
            f'<polyline fill="none" stroke="{color}" stroke-width="2.5" '
            f'points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in trazo)}"/>'
        )
        partes.extend(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3.5" fill="{color}"/>' for px, py in trazo)
        leyenda.append(f'<span><i style="background:{color}"></i>{html.escape(etiqueta)}</span>')
    return (
        f'<section><h2>{html.escape(grafico["titulo"])}</h2>'
        f'<svg viewBox="0 0 {ancho} {alto - abajo + 30}" class="grafico" role="img" '
        f'aria-label="{html.escape(grafico["titulo"])}">{"".join(partes)}</svg>'
        f'<p class="leyenda">{"".join(leyenda)}</p></section>'
    )


def main():
    config = json.loads((RAIZ / "config.json").read_text(encoding="utf-8"))
    bloques = []
    filas_por_id = {}
    for fuente in config["fuentes"]:
        url, filas = descargar(fuente)
        filas_por_id[fuente["id"]] = filas
        ruta = guardar_csv(fuente, filas)
        print(f"{fuente['id']}: {len(filas)} filas -> {ruta.relative_to(RAIZ)}")
        bloques.append(bloque_html(fuente, url, filas))
    if "grafico" in config:
        bloques.insert(0, grafico_html(config["grafico"], filas_por_id))
    hoy = dt.datetime.now(dt.timezone.utc).strftime("%d/%m/%Y %H:%M UTC")
    plantilla = (RAIZ / "web" / "plantilla.html").read_text(encoding="utf-8")
    pagina = (
        plantilla.replace("{{titulo}}", html.escape(config["titulo"]))
        .replace("{{descripcion}}", html.escape(config.get("descripcion", "")))
        .replace("{{bloques}}", "\n".join(bloques))
        .replace("{{actualizado}}", hoy)
    )
    (RAIZ / "web" / "index.html").write_text(pagina, encoding="utf-8")
    print("web/index.html actualizado")


if __name__ == "__main__":
    main()
