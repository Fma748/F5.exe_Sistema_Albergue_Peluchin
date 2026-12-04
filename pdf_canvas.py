"""
Lienzo PDF con la misma forma de dibujar que un tk.Canvas.

Las gráficas del sistema (graficas.py) y los pasos del «Cálculo de las alertas»
dibujan con create_rectangle, create_text, create_line... Esta clase recibe esas
mismas órdenes y las dibuja dentro de una página PDF (reportlab), así lo que se ve
en pantalla y lo que se imprime sale del mismo código.

Coordenadas: como en Tkinter, (0, 0) es la esquina superior izquierda y la «y» crece
hacia abajo. Aquí se convierten a las coordenadas del PDF (y hacia arriba).
"""
import os

from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

CARPETA = os.path.dirname(os.path.abspath(__file__))
PX_POR_PUNTO = 96 / 72          # Tk mide las letras en puntos; el lienzo, en píxeles

# ----------------------------------------------------------------------
# Fuentes (DejaVu Sans viene con el proyecto: tiene ≤ − ⇔ ✔ ⚠ ᵢ ...)
# ----------------------------------------------------------------------
FUENTE_PDF, FUENTE_PDF_NEGRITA = "Helvetica", "Helvetica-Bold"
_cmap = None


def registrar_fuentes():
    """Registra DejaVu Sans (o Arial / Segoe UI de Windows). Si no hay ninguna, usa Helvetica."""
    global FUENTE_PDF, FUENTE_PDF_NEGRITA, _cmap
    if _cmap is not None:
        return FUENTE_PDF, FUENTE_PDF_NEGRITA
    windows = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
    candidatos = [
        (os.path.join(CARPETA, "fuentes", "DejaVuSans.ttf"), os.path.join(CARPETA, "fuentes", "DejaVuSans-Bold.ttf")),
        (os.path.join(windows, "arial.ttf"), os.path.join(windows, "arialbd.ttf")),
        (os.path.join(windows, "segoeui.ttf"), os.path.join(windows, "segoeuib.ttf")),
        ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ]
    for normal, negrita in candidatos:
        if os.path.exists(normal) and os.path.exists(negrita):
            try:
                pdfmetrics.registerFont(TTFont("Peluchin", normal))
                pdfmetrics.registerFont(TTFont("Peluchin-Bold", negrita))
                pdfmetrics.registerFontFamily("Peluchin", normal="Peluchin", bold="Peluchin-Bold",
                                              italic="Peluchin", boldItalic="Peluchin-Bold")
                FUENTE_PDF, FUENTE_PDF_NEGRITA = "Peluchin", "Peluchin-Bold"
                _cmap = set(pdfmetrics.getFont("Peluchin").face.charToGlyph.keys())
                return FUENTE_PDF, FUENTE_PDF_NEGRITA
            except Exception:
                continue
    _cmap = set(range(32, 256))          # Helvetica: solo Latin-1
    return FUENTE_PDF, FUENTE_PDF_NEGRITA


# Lo que se escribe en lugar de un símbolo que la fuente no tiene
REEMPLAZOS = {
    "−": "-", "≤": "<=", "≥": ">=", "⇔": "<=>", "→": "->", "←": "<-", "…": "...", "·": "·",
    "✔": "OK", "✓": "OK", "✘": "X", "✖": "X", "⚠": "(!)", "▶": ">", "◀": "<", "⏮": "|<", "⏭": ">|",
    "ᵢ": "i", "ₗ": "l", "₀": "0", "₁": "1", "₂": "2", "×": "x", "÷": "/", "•": "-",
}


def texto_pdf(texto):
    """Quita los emojis y cambia los símbolos que la fuente del PDF no puede dibujar."""
    registrar_fuentes()
    salida = []
    for ch in str(texto):
        if ch in "\n\t" or ord(ch) in _cmap:
            salida.append(ch)
        elif ch in REEMPLAZOS:
            rep = REEMPLAZOS[ch]
            salida.append(rep if all(ord(c) in _cmap for c in rep) else "")
        elif ord(ch) in (0xFE0F, 0x200D):    # selectores de emoji
            continue
        # cualquier otro símbolo (emojis 📦 🐶 ...) se omite
    return "".join(salida).replace("  ", " ") if salida else ""


def color(valor):
    if valor in (None, ""):
        return None
    try:
        return colors.toColor(valor)
    except Exception:
        return colors.black


# ----------------------------------------------------------------------
# Lienzo
# ----------------------------------------------------------------------
class CanvasPDF:
    """Imita un tk.Canvas de ancho x alto píxeles sobre un rectángulo de la página PDF.

    pdf: reportlab.pdfgen.canvas.Canvas      x0, y_sup: esquina superior izquierda (puntos PDF)
    escala: puntos PDF por cada píxel del lienzo."""

    def __init__(self, pdf, x0, y_sup, ancho, alto, escala=1.0):
        registrar_fuentes()
        self.pdf, self.x0, self.y_sup = pdf, x0, y_sup
        self.ancho, self.alto, self.s = ancho, alto, escala

    # --- lo que Tkinter pregunta a veces ---------------------------------
    def winfo_width(self):
        return self.ancho

    def winfo_height(self):
        return self.alto

    def winfo_exists(self):
        return True

    def delete(self, *_):
        pass

    def tag_bind(self, *_a, **_k):
        pass

    def configure(self, **_k):
        pass

    config = configure

    # --- conversión de coordenadas -----------------------------------------
    def _p(self, x, y):
        return self.x0 + x * self.s, self.y_sup - y * self.s

    @staticmethod
    def _coords(args):
        if len(args) == 1 and isinstance(args[0], (list, tuple)):
            args = args[0]
        pares = []
        planos = []
        for a in args:
            if isinstance(a, (list, tuple)):
                planos.extend(a)
            else:
                planos.append(a)
        for i in range(0, len(planos) - 1, 2):
            pares.append((float(planos[i]), float(planos[i + 1])))
        return pares

    def _trazo(self, outline, width, dash):
        c = self.pdf
        col = color(outline)
        if col is not None:
            c.setStrokeColor(col)
        c.setLineWidth(max(float(width or 1), 0.3) * self.s)
        if dash:
            c.setDash([max(float(d), 0.5) * self.s for d in dash])
        else:
            c.setDash([])
        return col is not None

    # --- figuras ----------------------------------------------------------
    def create_line(self, *coords, fill="black", width=1, dash=None, arrow=None, capstyle=None, **_k):
        pts = self._coords(coords)
        if len(pts) < 2:
            return
        c = self.pdf
        c.saveState()
        if self._trazo(fill, width, dash):
            p = c.beginPath()
            x, y = self._p(*pts[0])
            p.moveTo(x, y)
            for q in pts[1:]:
                p.lineTo(*self._p(*q))
            c.drawPath(p, stroke=1, fill=0)
            if arrow in ("last", "both"):
                self._flecha(pts[-2], pts[-1], fill, width)
            if arrow in ("first", "both"):
                self._flecha(pts[1], pts[0], fill, width)
        c.restoreState()

    def _flecha(self, a, b, fill, width):
        import math
        (x1, y1), (x2, y2) = self._p(*a), self._p(*b)
        ang = math.atan2(y2 - y1, x2 - x1)
        largo = (6 + float(width or 1)) * self.s
        p = self.pdf.beginPath()
        p.moveTo(x2, y2)
        p.lineTo(x2 - largo * math.cos(ang - .4), y2 - largo * math.sin(ang - .4))
        p.lineTo(x2 - largo * math.cos(ang + .4), y2 - largo * math.sin(ang + .4))
        p.close()
        self.pdf.setFillColor(color(fill) or colors.black)
        self.pdf.drawPath(p, stroke=0, fill=1)

    def create_rectangle(self, x1, y1, x2, y2, fill="", outline="black", width=1, dash=None, **_k):
        c = self.pdf
        c.saveState()
        relleno = color(fill)
        if relleno is not None:
            c.setFillColor(relleno)
        borde = self._trazo(outline, width, dash)
        (ax, ay), (bx, by) = self._p(x1, y1), self._p(x2, y2)
        c.rect(min(ax, bx), min(ay, by), abs(bx - ax), abs(by - ay),
               stroke=1 if borde else 0, fill=1 if relleno is not None else 0)
        c.restoreState()

    def create_oval(self, x1, y1, x2, y2, fill="", outline="black", width=1, dash=None, **_k):
        c = self.pdf
        c.saveState()
        relleno = color(fill)
        if relleno is not None:
            c.setFillColor(relleno)
        borde = self._trazo(outline, width, dash)
        (ax, ay), (bx, by) = self._p(x1, y1), self._p(x2, y2)
        c.ellipse(min(ax, bx), min(ay, by), max(ax, bx), max(ay, by),
                  stroke=1 if borde else 0, fill=1 if relleno is not None else 0)
        c.restoreState()

    def create_polygon(self, *coords, fill="black", outline="", width=1, **_k):
        pts = self._coords(coords)
        if len(pts) < 3:
            return
        c = self.pdf
        c.saveState()
        relleno = color(fill)
        if relleno is not None:
            c.setFillColor(relleno)
        borde = self._trazo(outline, width, None)
        p = c.beginPath()
        p.moveTo(*self._p(*pts[0]))
        for q in pts[1:]:
            p.lineTo(*self._p(*q))
        p.close()
        c.drawPath(p, stroke=1 if borde else 0, fill=1 if relleno is not None else 0)
        c.restoreState()

    def create_arc(self, x1, y1, x2, y2, start=0, extent=90, fill="", outline="black", width=1,
                   style="pieslice", **_k):
        c = self.pdf
        c.saveState()
        relleno = color(fill)
        if relleno is not None:
            c.setFillColor(relleno)
        borde = self._trazo(outline, width, None)
        (ax, ay), (bx, by) = self._p(x1, y1), self._p(x2, y2)
        xa, ya, xb, yb = min(ax, bx), min(ay, by), max(ax, bx), max(ay, by)
        if style == "arc":
            c.arc(xa, ya, xb, yb, startAng=start, extent=extent)
        else:
            c.wedge(xa, ya, xb, yb, start, extent, stroke=1 if borde else 0,
                    fill=1 if relleno is not None else 0)
        c.restoreState()

    # --- texto ------------------------------------------------------------
    def create_text(self, x, y, text="", font=None, fill="black", anchor="center", justify="left",
                    width=None, angle=0, **_k):
        registrar_fuentes()
        tam, negrita = 10, False
        if isinstance(font, (tuple, list)) and font:
            tam = abs(float(font[1])) if len(font) > 1 else 10
            negrita = any(str(x).lower() == "bold" for x in font[2:])
        elif isinstance(font, str) and font:
            partes = font.split()
            negrita = "bold" in font.lower()
            for p in partes:
                if p.isdigit():
                    tam = float(p)
        nombre = FUENTE_PDF_NEGRITA if negrita else FUENTE_PDF
        tam_pdf = tam * PX_POR_PUNTO * self.s
        texto = texto_pdf(text)
        lineas = texto.split("\n")
        if width:
            lineas = self._envolver(lineas, nombre, tam_pdf, float(width) * self.s)
        alto_linea = tam_pdf * 1.22
        anchos = [pdfmetrics.stringWidth(l, nombre, tam_pdf) for l in lineas]
        ancho_bloque = max(anchos) if anchos else 0
        alto_bloque = alto_linea * len(lineas)
        px, py = self._p(x, y)
        a = anchor or "center"
        if a == "center":
            a = ""
        # esquina superior izquierda del bloque (en coordenadas PDF, y hacia arriba)
        if "w" in a:
            bx = 0
        elif "e" in a:
            bx = -ancho_bloque
        else:
            bx = -ancho_bloque / 2
        if a.startswith("n"):
            by = 0
        elif a.startswith("s"):
            by = alto_bloque
        else:
            by = alto_bloque / 2
        c = self.pdf
        c.saveState()
        c.setFillColor(color(fill) or colors.black)
        c.translate(px, py)
        if angle:
            c.rotate(float(angle))
        for i, (linea, an) in enumerate(zip(lineas, anchos)):
            if justify == "center":
                dx = bx + (ancho_bloque - an) / 2
            elif justify == "right":
                dx = bx + ancho_bloque - an
            else:
                dx = bx
            base = by - alto_linea * i - tam_pdf * 0.93
            c.setFont(nombre, tam_pdf)
            c.drawString(dx, base, linea)
        c.restoreState()

    @staticmethod
    def _envolver(lineas, fuente, tam, maximo):
        salida = []
        for linea in lineas:
            palabras, actual = linea.split(" "), ""
            for p in palabras:
                prueba = (actual + " " + p).strip()
                if actual and pdfmetrics.stringWidth(prueba, fuente, tam) > maximo:
                    salida.append(actual)
                    actual = p
                else:
                    actual = prueba
            salida.append(actual)
        return salida
