"""
Reportes en PDF del sistema (listas, tablas, gráficas y cálculos paso a paso).

    r = Reporte("Costo por mascota", "Del 01/11/2026 al 30/11/2026", usuario="Ana")
    r.kpis([("Mascotas", "12"), ("Costo total", "Bs 3.540,00")])
    r.tabla(["CÓDIGO", "NOMBRE"], filas)
    r.grafica(lambda c: graficas.dona(c, 0, 0, 520, 230, ...), 520, 230)
    r.guardar("reporte.pdf")

Cada página lleva el logo del albergue, el título, la fecha y el número de página.
"""
import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, KeepTogether, PageBreak, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle)

from pdf_canvas import CanvasPDF, registrar_fuentes, texto_pdf

CARPETA = os.path.dirname(os.path.abspath(__file__))
NARANJA = colors.HexColor("#F2994A")
NEGRO = colors.HexColor("#000000")
GRIS = colors.HexColor("#6B7280")
FONDO_ALT = colors.HexColor("#FFF4E5")
BORDE = colors.HexColor("#E5D9C8")
AYUDA = colors.HexColor("#FFF1CC")

# Color de fondo de las filas según su estado (como en la pantalla)
COLORES_ESTADO = {
    "STOCK BAJO": "#FFE0E0", "SIN STOCK": "#E6E6E6", "AGOTADO": "#E6E6E6", "VENCIDO": "#FFD0D0",
    "POR VENCER": "#FFF0C2", "ENTRADA": "#E3F4E8", "SALIDA": "#FFEAD3", "EN EL ALBERGUE": "#E3F0FA",
    "SALIÓ": "#F1F1F1", "TOTAL": "#FDE7CF",
}


def _esc(texto):
    t = texto_pdf("" if texto is None else texto)
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br/>")


class Grafica(Flowable):
    """Dibuja con las funciones de graficas.py (o cualquier dibujo de tk.Canvas) dentro del PDF."""

    def __init__(self, dibujar, ancho_px, alto_px, ancho_max):
        super().__init__()
        self.dibujar, self.ancho_px, self.alto_px = dibujar, ancho_px, alto_px
        self.escala = min(1.0, ancho_max / ancho_px)
        self.width, self.height = ancho_px * self.escala, alto_px * self.escala
        self.hAlign = "CENTER"

    def draw(self):
        lienzo = CanvasPDF(self.canv, 0, self.height, self.ancho_px, self.alto_px, self.escala)
        self.dibujar(lienzo)


class Reporte:
    def __init__(self, titulo, subtitulo="", usuario="", horizontal=False):
        self.fuente, self.negrita = registrar_fuentes()
        self.titulo, self.subtitulo, self.usuario = titulo, subtitulo, usuario
        self.tam_pagina = landscape(letter) if horizontal else letter
        self.margen = 14 * mm
        self.ancho_util = self.tam_pagina[0] - 2 * self.margen
        self.alto_util = self.tam_pagina[1] - 2 * self.margen - 22 * mm
        self.historia = []
        f, b = self.fuente, self.negrita
        self.estilos = {
            "normal": ParagraphStyle("n", fontName=f, fontSize=9.5, leading=13),
            "pequeno": ParagraphStyle("p", fontName=f, fontSize=8, leading=10.5, textColor=GRIS),
            "h2": ParagraphStyle("h2", fontName=b, fontSize=13, leading=17, spaceBefore=8, spaceAfter=4),
            "h3": ParagraphStyle("h3", fontName=b, fontSize=10.5, leading=14, spaceBefore=6, spaceAfter=2,
                                 textColor=colors.HexColor("#B4621A")),
            "formula": ParagraphStyle("f", fontName=b, fontSize=11, leading=16, alignment=TA_CENTER,
                                      textColor=colors.HexColor("#4B2E83")),
            "celda": ParagraphStyle("c", fontName=f, fontSize=8, leading=9.8),
            "celda_der": ParagraphStyle("cd", fontName=f, fontSize=8, leading=9.8, alignment=TA_RIGHT),
            "cab": ParagraphStyle("cab", fontName=b, fontSize=8, leading=9.8, textColor=colors.white),
            "ayuda": ParagraphStyle("a", fontName=f, fontSize=8.5, leading=11.5, textColor=colors.HexColor("#5B4A00"),
                                    backColor=AYUDA, borderPadding=(5, 6, 5, 6), spaceBefore=4, spaceAfter=8),
        }

    # ------------------------------------------------------------------
    # Contenido
    # ------------------------------------------------------------------
    def parrafo(self, texto, estilo="normal"):
        self.historia.append(Paragraph(_esc(texto), self.estilos[estilo]))

    def parrafo_html(self, html, estilo="normal"):
        """Texto con <b> e <i> propios (el resto se escapa antes de llamar)."""
        self.historia.append(Paragraph(html, self.estilos[estilo]))

    def h2(self, texto):
        self.historia.append(Paragraph(_esc(texto), self.estilos["h2"]))

    def h3(self, texto):
        self.historia.append(Paragraph(_esc(texto), self.estilos["h3"]))

    def ayuda(self, texto):
        self.parrafo(texto, "ayuda")

    def formula(self, texto):
        self.parrafo(texto, "formula")

    def espacio(self, alto=6):
        self.historia.append(Spacer(1, alto))

    def salto(self):
        self.historia.append(PageBreak())

    def vinetas(self, lineas):
        for l in lineas:
            self.historia.append(Paragraph("•&nbsp;&nbsp;" + _esc(l), self.estilos["normal"]))

    def kpis(self, datos, por_fila=4):
        """datos: [(título, valor)] tarjetas con números grandes."""
        if not datos:
            return
        st_v = ParagraphStyle("kv", fontName=self.negrita, fontSize=14, leading=17, alignment=TA_CENTER)
        st_t = ParagraphStyle("kt", fontName=self.fuente, fontSize=7.5, leading=9.5, alignment=TA_CENTER,
                              textColor=GRIS)
        celdas = [[Paragraph(_esc(v), st_v), Paragraph(_esc(t), st_t)] for t, v in datos]
        filas = [celdas[i:i + por_fila] for i in range(0, len(celdas), por_fila)]
        ancho = self.ancho_util / por_fila
        for fila in filas:
            while len(fila) < por_fila:
                fila.append("")
            t = Table([fila], colWidths=[ancho] * por_fila)
            t.setStyle(TableStyle([
                ("BOX", (0, 0), (-1, -1), 0.6, BORDE), ("INNERGRID", (0, 0), (-1, -1), 0.6, BORDE),
                ("LINEABOVE", (0, 0), (-1, 0), 3, NARANJA), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]))
            self.historia.append(t)
            self.espacio(4)

    def tabla(self, encabezados, filas, anchos=None, numericas=None, col_estado=None, total=None,
              repetir=True, maximo_filas=None):
        """encabezados: textos  filas: listas de valores  numericas: índices alineados a la derecha
        col_estado: índice cuya palabra colorea la fila (VENCIDO, STOCK BAJO...)  total: fila final."""
        if not filas:
            self.parrafo("No hay registros para mostrar.", "pequeno")
            return
        if maximo_filas and len(filas) > maximo_filas:
            filas = filas[:maximo_filas]
        numericas = set(numericas or self._detectar_numericas(filas))
        tam = 7 if len(encabezados) >= 11 else 8          # tablas muy anchas: letra un poco menor
        st = {k: ParagraphStyle(k + str(tam), parent=self.estilos[k], fontSize=tam, leading=tam * 1.22)
              for k in ("cab", "celda", "celda_der")}
        cab = [Paragraph(_esc(h), st["cab"]) for h in encabezados]
        cuerpo = []
        for f in filas + ([total] if total else []):
            cuerpo.append([Paragraph(_esc("" if v is None else v),
                                     st["celda_der" if i in numericas else "celda"])
                           for i, v in enumerate(f)])
        anchos = anchos or self._anchos(encabezados, filas, tam)
        t = Table([cab] + cuerpo, colWidths=anchos, repeatRows=1 if repetir else 0)
        estilo = [
            ("BACKGROUND", (0, 0), (-1, 0), NEGRO), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("GRID", (0, 0), (-1, -1), 0.4, BORDE), ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ]
        for i, f in enumerate(filas, start=1):
            col = None
            if col_estado is not None:
                col = COLORES_ESTADO.get(str(f[col_estado]).strip().upper())
            if col:
                estilo.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor(col)))
            elif i % 2 == 0:
                estilo.append(("BACKGROUND", (0, i), (-1, i), FONDO_ALT))
        if total:
            n = len(filas) + 1
            estilo += [("BACKGROUND", (0, n), (-1, n), colors.HexColor(COLORES_ESTADO["TOTAL"])),
                       ("LINEABOVE", (0, n), (-1, n), 1.2, NARANJA)]
            for c in range(len(total)):
                cuerpo[-1][c] = Paragraph("<b>" + _esc(total[c] if total[c] is not None else "") + "</b>",
                                          st["celda_der" if c in numericas else "celda"])
        t.setStyle(TableStyle(estilo))
        self.historia.append(t)
        self.espacio(6)

    @staticmethod
    def _detectar_numericas(filas):
        res = set()
        for i in range(len(filas[0])):
            vals = [str(f[i]).strip() for f in filas if f[i] not in (None, "")]
            if vals and all(v.replace("Bs", "").replace(".", "").replace(",", "").replace("-", "")
                            .replace("%", "").replace(" ", "").isdigit() for v in vals):
                res.add(i)
        return res

    def _anchos(self, encabezados, filas, tam=8):
        """Ancho de cada columna según su texto más largo (sin cortar los títulos)."""
        minimos, deseados = [], []
        for i, h in enumerate(encabezados):
            cab = max((pdfmetrics.stringWidth(p, self.negrita, tam) for p in texto_pdf(h).split()), default=10) + 10
            celdas = [pdfmetrics.stringWidth(texto_pdf(str(f[i]))[:60], self.fuente, tam) for f in filas[:300]]
            # una celda corta (fecha, número) no se parte: su ancho es mínimo
            cortas = [w for w in celdas if w < 70]
            minimos.append(max([cab] + [w + 9 for w in cortas]))
            deseados.append(max(cab, pdfmetrics.stringWidth(texto_pdf(h), self.negrita, tam) + 10,
                                (max(celdas) if celdas else 0) + 10))
        total = sum(deseados)
        if total <= self.ancho_util:                       # sobra espacio: se reparte
            return [d * self.ancho_util / total for d in deseados]
        extra = self.ancho_util - sum(minimos)              # falta espacio: los textos largos se parten
        if extra <= 0:
            return [m * self.ancho_util / sum(minimos) for m in minimos]
        resto = [d - m for d, m in zip(deseados, minimos)]
        return [m + extra * r / sum(resto) for m, r in zip(minimos, resto)]

    def grafica(self, dibujar, ancho_px, alto_px, ancho_max=None):
        self.historia.append(Grafica(dibujar, ancho_px, alto_px, min(ancho_max or self.ancho_util, self.ancho_util)))
        self.espacio(6)

    def graficas_lado_a_lado(self, dibujos, ancho_px, alto_px):
        """Varias gráficas en una fila: dibujos = [funcion(c)]."""
        n = len(dibujos)
        ancho = self.ancho_util / n
        celdas = [Grafica(d, ancho_px, alto_px, ancho - 6) for d in dibujos]
        t = Table([celdas], colWidths=[ancho] * n)
        t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 2),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 2)]))
        self.historia.append(t)
        self.espacio(6)

    def junto(self, n=2):
        """Mantiene juntos en la misma página los últimos n elementos agregados (ej. título y gráfica)."""
        bloque = self.historia[-n:]
        del self.historia[-n:]
        self.historia.append(KeepTogether(bloque))

    # ------------------------------------------------------------------
    # Encabezado y pie de cada página
    # ------------------------------------------------------------------
    def _pagina(self, canv, doc):
        canv.saveState()
        ancho, alto = self.tam_pagina
        banda = 20 * mm
        canv.setFillColor(NEGRO)
        canv.rect(0, alto - banda, ancho, banda, stroke=0, fill=1)
        canv.setFillColor(NARANJA)
        canv.rect(0, alto - banda - 1.4 * mm, ancho, 1.4 * mm, stroke=0, fill=1)
        logo = os.path.join(CARPETA, "imagenes", "logo_mini.png")
        x_txt = self.margen
        if os.path.exists(logo):
            canv.drawImage(logo, self.margen, alto - banda + 2 * mm, 16 * mm, 16 * mm, mask=None)
            x_txt += 19 * mm
        canv.setFillColor(colors.white)
        canv.setFont(self.negrita, 14)
        canv.drawString(x_txt, alto - 9.5 * mm, texto_pdf(self.titulo))
        canv.setFont(self.fuente, 8.5)
        canv.setFillColor(colors.HexColor("#BBBBBB"))
        linea = texto_pdf("Albergue de Mascotas «Peluchin»" + (f" · {self.subtitulo}" if self.subtitulo else ""))
        maximo = ancho - self.margen - x_txt - 40 * mm          # sin pisar la fecha de la derecha
        while linea and pdfmetrics.stringWidth(linea, self.fuente, 8.5) > maximo:
            linea = linea[:-2]
        canv.drawString(x_txt, alto - 15 * mm, linea)
        canv.setFillColor(NARANJA)
        canv.setFont(self.negrita, 8.5)
        canv.drawRightString(ancho - self.margen, alto - 9.5 * mm, datetime.now().strftime("%d/%m/%Y %H:%M"))
        canv.setFillColor(colors.HexColor("#BBBBBB"))
        canv.setFont(self.fuente, 7.5)
        canv.drawRightString(ancho - self.margen, alto - 15 * mm, "Sistema de Inventario y Suministros")
        # pie
        canv.setStrokeColor(BORDE)
        canv.line(self.margen, 11 * mm, ancho - self.margen, 11 * mm)
        canv.setFillColor(GRIS)
        canv.setFont(self.fuente, 7.5)
        canv.drawString(self.margen, 7 * mm, texto_pdf(self.titulo))
        if self.usuario:
            canv.drawCentredString(ancho / 2, 7 * mm, texto_pdf(f"Generado por: {self.usuario}"))
        canv.drawRightString(ancho - self.margen, 7 * mm, f"Página {doc.page}")
        canv.restoreState()

    def guardar(self, ruta):
        doc = BaseDocTemplate(ruta, pagesize=self.tam_pagina, title=texto_pdf(self.titulo),
                              author="Sistema Albergue Peluchin", leftMargin=self.margen,
                              rightMargin=self.margen, topMargin=self.margen + 18 * mm, bottomMargin=15 * mm)
        marco = Frame(self.margen, 15 * mm, self.ancho_util, self.tam_pagina[1] - 15 * mm - (self.margen + 18 * mm),
                      id="cuerpo", leftPadding=0, rightPadding=0, topPadding=6, bottomPadding=0)
        doc.addPageTemplates([PageTemplate(id="pagina", frames=[marco], onPage=self._pagina)])
        doc.build(self.historia or [Paragraph("Sin contenido.", self.estilos["normal"])])
        return ruta


def tabla_desde_treeview(reporte, tv, columnas=None, col_estado_nombre=None, total=None):
    """Pasa al reporte las filas visibles de un ttk.Treeview (lo que el usuario está viendo)."""
    cols = columnas or list(tv["displaycolumns"])
    if cols == ["#all"]:
        cols = list(tv["columns"])
    encabezados = [tv.heading(c, "text") for c in cols]
    todas = list(tv["columns"])
    filas = []
    for iid in tv.get_children():
        vals = tv.item(iid, "values")
        dic = dict(zip(todas, vals))
        filas.append([dic.get(c, "") for c in cols])
    col_estado = None
    if col_estado_nombre is not None and col_estado_nombre in encabezados:
        col_estado = encabezados.index(col_estado_nombre)
    reporte.tabla(encabezados, filas, col_estado=col_estado, total=total)
    return len(filas)
