"""
Gráficas del sistema (barras, barras apiladas, dona y líneas).

Cada función dibuja dentro de un rectángulo (x, y, ancho, alto) de un lienzo que
tenga los métodos de tk.Canvas. Por eso la misma gráfica se ve en la pantalla
(tk.Canvas) y se imprime en el PDF (pdf_canvas.CanvasPDF).
"""
import math
from decimal import Decimal

from formato import eje, num, pct

FUENTE = "Segoe UI"
TEXTO, GRIS, GRIS_CLARO, REJILLA = "#222222", "#6B7280", "#B8B0A4", "#ECE4D8"
BLANCO, ROJO, VERDE = "#FFFFFF", "#C93B3B", "#23874B"
# Colores de las series (combinan con la interfaz)
PALETA = ["#F2994A", "#3B9BD9", "#23874B", "#E0608A", "#7C4DC4", "#2563C9", "#E8B33A", "#6B7280",
          "#14A3A3", "#A0522D"]


def _f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def corto(texto, n):
    texto = str(texto)
    return texto if len(texto) <= n else texto[:n - 1] + "…"


def escala_bonita(minimo, maximo, partes=5):
    """Marcas «redondas» para el eje: 0, 250, 500, 750... Devuelve (lista, mínimo, máximo)."""
    minimo, maximo = _f(minimo), _f(maximo)
    if maximo <= minimo:
        maximo = minimo + 1
    bruto = (maximo - minimo) / partes
    mag = 10 ** math.floor(math.log10(bruto))
    paso = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= bruto - 1e-12)
    bajo = math.floor(minimo / paso + 1e-9) * paso
    alto = math.ceil(maximo / paso - 1e-9) * paso
    n = int(round((alto - bajo) / paso))
    return [bajo + i * paso for i in range(n + 1)], bajo, alto


def titulo(c, x, y, w, texto, subtitulo=""):
    if texto:
        c.create_text(x + 4, y + 2, anchor="nw", text=texto, font=(FUENTE, 10, "bold"), fill=TEXTO)
    if subtitulo:
        c.create_text(x + 4, y + (20 if texto else 2), anchor="nw", text=subtitulo, font=(FUENTE, 8), fill=GRIS)
    return (18 if texto else 0) + (14 if subtitulo else 0)


def sin_datos(c, x, y, w, h, texto="Sin datos para mostrar"):
    c.create_rectangle(x + 4, y + 30, x + w - 4, y + h - 4, fill="#FAF7F2", outline=REJILLA, dash=(3, 3))
    c.create_text(x + w / 2, y + h / 2 + 12, text=texto, font=(FUENTE, 10), fill=GRIS)


def leyenda(c, x, y, elementos, maximo_x=None):
    """elementos: [(texto, color)] en una fila; salta de línea si no cabe."""
    cx, cy = x, y
    for texto, col in elementos:
        ancho = 18 + len(texto) * 6.3
        if maximo_x and cx + ancho > maximo_x and cx > x:
            cx, cy = x, cy + 15
        c.create_rectangle(cx, cy + 2, cx + 10, cy + 12, fill=col, outline="")
        c.create_text(cx + 14, cy + 7, anchor="w", text=texto, font=(FUENTE, 8), fill=TEXTO)
        cx += ancho
    return cy + 15 - y


# ----------------------------------------------------------------------
# Barras (verticales u horizontales, agrupadas o apiladas)
# ----------------------------------------------------------------------
def barras(c, x, y, w, h, categorias, series, texto_titulo="", subtitulo="", formato=None,
           apiladas=False, horizontal=False, valores=True, colores_por_barra=None, eje_titulo="",
           linea_ref=None):
    """series: [(nombre, color, [valores])].  linea_ref: (valor, texto) dibuja una línea guía."""
    formato = formato or (lambda v: num(v, 2, True))
    top = y + titulo(c, x, y, w, texto_titulo, subtitulo)
    if not categorias or not series or all(_f(v) == 0 for _n, _c, vs in series for v in vs):
        sin_datos(c, x, y, w, h)
        return
    if len(series) > 1 or apiladas:
        top += leyenda(c, x + 6, top + 2, [(n, col) for n, col, _v in series], x + w - 6) + 4
    n = len(categorias)
    if apiladas:
        tot = [sum(_f(s[2][i]) for s in series) for i in range(n)]
        vmax, vmin = max(tot + [0]), min([0] + [_f(v) for s in series for v in s[2]])
    else:
        vals = [_f(v) for s in series for v in s[2]]
        vmax, vmin = max(vals + [0]), min(vals + [0])
    if linea_ref:
        vmax = max(vmax, _f(linea_ref[0]))
    marcas, bajo, alto = escala_bonita(vmin, vmax * 1.08 if valores else vmax)

    if horizontal:
        etiq_max = min(max(len(str(cat)) for cat in categorias), 26)
        x0, x1 = x + 12 + etiq_max * 6.2, x + w - 14
        y0, y1 = top + 6, y + h - 22
        esc = lambda v: x0 + (_f(v) - bajo) / (alto - bajo) * (x1 - x0)
        for m in marcas:
            xx = esc(m)
            c.create_line(xx, y0, xx, y1, fill=REJILLA, dash=(2, 3) if m else None)
            c.create_text(xx, y1 + 4, anchor="n", text=eje(m), font=(FUENTE, 7), fill=GRIS)
        fila = (y1 - y0) / n
        grosor = min(26, fila * .72)
        for i, cat in enumerate(categorias):
            cy = y0 + fila * i + fila / 2
            c.create_text(x0 - 6, cy, anchor="e", text=corto(cat, 26), font=(FUENTE, 8), fill=TEXTO)
            if apiladas:
                acum = 0.0
                for _nom, col, vs in series:
                    v = _f(vs[i])
                    c.create_rectangle(esc(acum), cy - grosor / 2, esc(acum + v), cy + grosor / 2, fill=col, outline="")
                    acum += v
                if valores:
                    c.create_text(esc(acum) + 4, cy, anchor="w", text=formato(acum), font=(FUENTE, 8, "bold"), fill=TEXTO)
            else:
                g = grosor / len(series)
                for s, (_nom, col, vs) in enumerate(series):
                    v = _f(vs[i])
                    yy = cy - grosor / 2 + g * s
                    colb = (colores_por_barra[i] if colores_por_barra else col)
                    c.create_rectangle(min(esc(0), esc(v)), yy + 1, max(esc(0), esc(v)), yy + g - 1,
                                       fill=ROJO if v < 0 else colb, outline="")
                    if valores:
                        c.create_text(max(esc(0), esc(v)) + 4, yy + g / 2, anchor="w", text=formato(v),
                                      font=(FUENTE, 8, "bold"), fill=TEXTO)
        c.create_line(esc(0), y0, esc(0), y1, fill=GRIS)
        if linea_ref:
            xr = esc(linea_ref[0])
            c.create_line(xr, y0 - 4, xr, y1, fill=ROJO, width=2, dash=(5, 3))
            c.create_text(xr, y0 - 6, anchor="s", text=linea_ref[1], font=(FUENTE, 8, "bold"), fill=ROJO)
        return

    # verticales
    x0, x1 = x + 52, x + w - 10
    y0, y1 = top + 8, y + h - 34
    esc = lambda v: y1 - (_f(v) - bajo) / (alto - bajo) * (y1 - y0)
    for m in marcas:
        yy = esc(m)
        c.create_line(x0, yy, x1, yy, fill=REJILLA, dash=None if m == 0 else (2, 3))
        c.create_text(x0 - 5, yy, anchor="e", text=eje(m), font=(FUENTE, 7), fill=GRIS)
    if eje_titulo:
        c.create_text(x + 8, (y0 + y1) / 2, text=eje_titulo, font=(FUENTE, 7), fill=GRIS, angle=90)
    grupo = (x1 - x0) / n
    ancho_g = min(grupo * .72, 46 * (1 if apiladas else len(series)))
    largo = max(4, int(grupo / 6.0))
    for i, cat in enumerate(categorias):
        gx = x0 + grupo * i + (grupo - ancho_g) / 2
        cx = x0 + grupo * i + grupo / 2
        texto_cat = corto(cat, largo)
        c.create_text(cx, y1 + 5, anchor="n", text=texto_cat, font=(FUENTE, 8), fill=TEXTO,
                      width=max(grupo - 4, 30))
        if apiladas:
            acum = 0.0
            for _nom, col, vs in series:
                v = _f(vs[i])
                c.create_rectangle(gx, esc(acum + v), gx + ancho_g, esc(acum), fill=col, outline=BLANCO)
                if v and (esc(acum) - esc(acum + v)) > 14 and ancho_g > 34:
                    c.create_text(gx + ancho_g / 2, (esc(acum) + esc(acum + v)) / 2, text=formato(v),
                                  font=(FUENTE, 7, "bold"), fill=BLANCO)
                acum += v
            if valores:
                c.create_text(gx + ancho_g / 2, esc(acum) - 3, anchor="s", text=formato(acum),
                              font=(FUENTE, 8, "bold"), fill=TEXTO)
        else:
            b = ancho_g / len(series)
            for s, (_nom, col, vs) in enumerate(series):
                v = _f(vs[i])
                bx = gx + b * s
                colb = colores_por_barra[i] if colores_por_barra else col
                c.create_rectangle(bx + 1, min(esc(v), esc(0)), bx + b - 1, max(esc(v), esc(0)),
                                   fill=ROJO if v < 0 else colb, outline="")
                if valores and b >= 18:
                    c.create_text(bx + b / 2, (esc(v) - 3) if v >= 0 else (esc(v) + 3),
                                  anchor="s" if v >= 0 else "n", text=formato(v),
                                  font=(FUENTE, 7 if b < 34 else 8, "bold"), fill=TEXTO)
    c.create_line(x0, y0, x0, y1, fill=GRIS)
    c.create_line(x0, esc(0), x1, esc(0), fill=GRIS)
    if linea_ref:
        yr = esc(linea_ref[0])
        c.create_line(x0, yr, x1, yr, fill=ROJO, width=2, dash=(5, 3))
        c.create_text(x1, yr - 3, anchor="se", text=linea_ref[1], font=(FUENTE, 8, "bold"), fill=ROJO)


# ----------------------------------------------------------------------
# Dona (partes de un total)
# ----------------------------------------------------------------------
def dona(c, x, y, w, h, etiquetas, valores, colores=None, texto_titulo="", subtitulo="", centro=None,
         formato=None):
    formato = formato or (lambda v: num(v, 2, True))
    top = y + titulo(c, x, y, w, texto_titulo, subtitulo)
    datos = [(e, _f(v), (colores or PALETA)[i % len(colores or PALETA)])
             for i, (e, v) in enumerate(zip(etiquetas, valores)) if _f(v) > 0]
    total = sum(v for _e, v, _c in datos)
    if not datos or total <= 0:
        sin_datos(c, x, y, w, h)
        return
    alto_libre = y + h - top - 8
    r = max(min(alto_libre, w * .46) / 2, 20)
    cx, cy = x + 10 + r, top + 4 + alto_libre / 2
    inicio = 90.0
    for e, v, col in datos:
        ext = -360.0 * v / total
        if abs(ext) >= 359.99:
            c.create_oval(cx - r, cy - r, cx + r, cy + r, fill=col, outline=BLANCO)
        else:
            c.create_arc(cx - r, cy - r, cx + r, cy + r, start=inicio, extent=ext, fill=col, outline=BLANCO,
                         width=2, style="pieslice")
        # porcentaje sobre el anillo
        if v / total >= .06:
            medio = math.radians(inicio + ext / 2)
            rr = r * .80
            c.create_text(cx + rr * math.cos(medio), cy - rr * math.sin(medio), text=pct(v, total),
                          font=(FUENTE, 7, "bold"), fill=BLANCO)
        inicio += ext
    ri = r * .58
    c.create_oval(cx - ri, cy - ri, cx + ri, cy + ri, fill=BLANCO, outline=BLANCO)
    if centro:
        c.create_text(cx, cy - 7, text=centro[0], font=(FUENTE, 7), fill=GRIS)
        c.create_text(cx, cy + 7, text=centro[1], font=(FUENTE, 9 if len(centro[1]) < 12 else 8, "bold"),
                      fill=TEXTO)
    # leyenda con valor y porcentaje
    lx = cx + r + 16
    ancho_txt = max(int((x + w - lx - 14) / 6.0), 10)
    alto_fila = min(30, (alto_libre) / max(len(datos), 1))
    ly = cy - alto_fila * len(datos) / 2
    for i, (e, v, col) in enumerate(datos):
        yy = ly + alto_fila * i
        c.create_rectangle(lx, yy + 3, lx + 10, yy + 13, fill=col, outline="")
        c.create_text(lx + 15, yy + 8, anchor="w", text=corto(e, ancho_txt), font=(FUENTE, 8), fill=TEXTO)
        if alto_fila >= 22:
            c.create_text(lx + 15, yy + 20, anchor="w", text=f"{formato(v)}  ·  {pct(v, total)}",
                          font=(FUENTE, 7, "bold"), fill=GRIS)
        else:
            c.create_text(x + w - 6, yy + 8, anchor="e", text=pct(v, total), font=(FUENTE, 7, "bold"), fill=GRIS)


# ----------------------------------------------------------------------
# Líneas (evolución en el tiempo)
# ----------------------------------------------------------------------
def lineas(c, x, y, w, h, etiquetas, series, texto_titulo="", subtitulo="", formato=None, area=True,
           puntos=True, desde_cero=True, marcas_x=None):
    """series: [(nombre, color, [valores])].  marcas_x: [(indice, texto)] líneas verticales de referencia."""
    formato = formato or (lambda v: num(v, 2, True))
    top = y + titulo(c, x, y, w, texto_titulo, subtitulo)
    n = len(etiquetas)
    if n == 0 or not series:
        sin_datos(c, x, y, w, h)
        return
    if len(series) > 1:
        top += leyenda(c, x + 6, top + 2, [(nm, col) for nm, col, _v in series], x + w - 6) + 2
    vals = [_f(v) for s in series for v in s[2]]
    vmin = min(vals + ([0] if desde_cero else []))
    vmax = max(vals + [0])
    marcas, bajo, alto = escala_bonita(vmin, vmax * 1.1 if vmax > 0 else 1)
    x0, x1 = x + 52, x + w - 16
    y0, y1 = top + 10, y + h - 30
    sx = lambda i: x0 + ((x1 - x0) * i / (n - 1) if n > 1 else (x1 - x0) / 2)
    sy = lambda v: y1 - (_f(v) - bajo) / (alto - bajo) * (y1 - y0)
    for m in marcas:
        yy = sy(m)
        c.create_line(x0, yy, x1, yy, fill=REJILLA, dash=None if m == 0 else (2, 3))
        c.create_text(x0 - 5, yy, anchor="e", text=eje(m), font=(FUENTE, 7), fill=GRIS)
    salto = max(1, int(math.ceil(n / max((x1 - x0) / 48, 1))))
    for i, et in enumerate(etiquetas):
        if i % salto == 0 or i == n - 1:
            c.create_text(sx(i), y1 + 5, anchor="n", text=corto(et, 9), font=(FUENTE, 7), fill=TEXTO)
    for idx, texto in (marcas_x or []):
        if 0 <= idx < n:
            c.create_line(sx(idx), y0, sx(idx), y1, fill=GRIS_CLARO, dash=(4, 3))
            c.create_text(sx(idx) + 3, y0, anchor="nw", text=texto, font=(FUENTE, 7), fill=GRIS)
    for nombre, col, vs in series:
        pts = [(sx(i), sy(v)) for i, v in enumerate(vs)]
        if area and len(series) == 1 and len(pts) > 1:
            c.create_polygon(*([pts[0][0], sy(max(bajo, 0))] + [k for p in pts for k in p] +
                               [pts[-1][0], sy(max(bajo, 0))]), fill=_aclarar(col, .78), outline="")
        if len(pts) > 1:
            c.create_line(*[k for p in pts for k in p], fill=col, width=2)
        if puntos and n <= 40:
            for px, py in pts:
                c.create_oval(px - 3, py - 3, px + 3, py + 3, fill=BLANCO, outline=col, width=2)
        if pts:
            c.create_text(pts[-1][0] - 2, pts[-1][1] - 6, anchor="se", text=formato(vs[-1]),
                          font=(FUENTE, 8, "bold"), fill=col)
    c.create_line(x0, y0, x0, y1, fill=GRIS)


def _aclarar(col, t):
    a = [int(col[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(v + (255 - v) * t) for v in a)


def marco(c, x, y, w, h):
    """Fondo blanco con borde suave para cada gráfica."""
    c.create_rectangle(x, y, x + w, y + h, fill=BLANCO, outline="#E5D9C8")


def a_decimal(v):
    return v if isinstance(v, Decimal) else Decimal(str(v))
