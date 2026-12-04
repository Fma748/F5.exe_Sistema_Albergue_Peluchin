"""Formato de números como en el plan contable: Bs 19.685 · Bs 7,62 · 45 %."""
from decimal import Decimal, ROUND_HALF_UP


def num(x, dec=2, quitar_ceros=False):
    """1234.5 -> '1.234,50' (punto para miles y coma para decimales)."""
    if x is None:
        return ""
    d = Decimal(str(x)).quantize(Decimal(1).scaleb(-dec) if dec else Decimal(1), rounding=ROUND_HALF_UP)
    signo = "-" if d < 0 else ""
    d = abs(d)
    entero, _, frac = f"{d:.{dec}f}".partition(".")
    grupos = []
    while len(entero) > 3:
        grupos.insert(0, entero[-3:])
        entero = entero[:-3]
    grupos.insert(0, entero)
    texto = ".".join(grupos)
    if dec and not (quitar_ceros and set(frac) <= {"0"}):
        texto += "," + frac
    return signo + texto


def bs(x, dec=2, quitar_ceros=False):
    return "Bs " + num(x, dec, quitar_ceros)


def pct(parte, total, dec=0):
    if not total:
        return "0 %"
    return num(Decimal(str(parte)) * 100 / Decimal(str(total)), dec) + " %"


def eje(x):
    """Número corto para los ejes de las gráficas."""
    x = float(x)
    if abs(x) >= 10000:
        return num(x / 1000, 1, True) + " mil"
    if abs(x - round(x)) < 1e-9:
        return num(x, 0)
    return num(x, 2, True)


def fecha(f):
    return f.strftime("%d/%m/%Y") if f else ""


MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre",
         "Octubre", "Noviembre", "Diciembre"]
MESES_CORTOS = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
