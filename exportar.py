"""
Exporta reportes a Excel (.xlsx) o CSV.

    exportar(ruta, "Gasto por mascota", [("Mascotas", encabezados, filas)], subtitulo="...")

- .xlsx: una hoja por tabla, con título, fecha, encabezados en negrita, números y fechas
  reales (se pueden sumar y ordenar en Excel) y anchos de columna ajustados.
- .csv: separado por punto y coma (lo abre bien Excel en español), con todas las tablas una
  debajo de otra.
"""
import csv
import re
from datetime import date, datetime
from decimal import Decimal


def valor_real(v):
    """Convierte un texto de la pantalla en número o fecha cuando corresponde.
    '1.234,56' -> 1234.56 · '12.00' (de la base) -> 12.0 · '1.234' -> 1234 · '03/12/2026' -> fecha"""
    if v is None:
        return ""
    if isinstance(v, (int, float, date, datetime)):
        return v
    if isinstance(v, Decimal):
        return float(v)
    s = str(v).strip()
    t = s.replace("Bs", "").replace("%", "").strip()
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})*,\d+|-?\d+,\d+", t):
        return float(t.replace(".", "").replace(",", "."))
    if re.fullmatch(r"-?\d+\.\d{1,2}", t):
        return float(t)
    if re.fullmatch(r"-?\d{1,3}(\.\d{3})+", t):
        return int(t.replace(".", ""))
    if re.fullmatch(r"-?\d{1,12}", t) and not (len(t) > 1 and t.startswith("0")):
        return int(t)
    if re.fullmatch(r"\d{2}/\d{2}/\d{4}", s):
        try:
            return datetime.strptime(s, "%d/%m/%Y").date()
        except ValueError:
            return s
    return s


def exportar(ruta, titulo, hojas, subtitulo=""):
    """hojas: [(nombre, encabezados, filas)]  (filas: listas de valores o textos)."""
    if ruta.lower().endswith(".csv"):
        _csv(ruta, titulo, hojas, subtitulo)
    else:
        _xlsx(ruta, titulo, hojas, subtitulo)
    return ruta


def _csv(ruta, titulo, hojas, subtitulo):
    with open(ruta, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow([titulo])
        if subtitulo:
            w.writerow([subtitulo])
        w.writerow([f"Generado: {datetime.now():%d/%m/%Y %H:%M}"])
        for nombre, enc, filas in hojas:
            w.writerow([])
            if len(hojas) > 1:
                w.writerow([nombre])
            w.writerow(enc)
            for fila in filas:
                w.writerow([_texto_csv(x) for x in fila])


def _texto_csv(x):
    """Números con coma decimal y fechas DD/MM/AAAA (como los espera Excel en español)."""
    v = valor_real(x)
    if isinstance(v, float):
        return f"{v:.2f}".replace(".", ",")
    if isinstance(v, datetime):
        return v.strftime("%d/%m/%Y %H:%M")
    if isinstance(v, date):
        return v.strftime("%d/%m/%Y")
    return v


def _xlsx(ruta, titulo, hojas, subtitulo):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    libro = Workbook()
    libro.remove(libro.active)
    usados = set()
    for nombre, enc, filas in hojas:
        limpio = re.sub(r"[\[\]\*\?/\\:]", "", str(nombre))[:31] or "Datos"
        base, k = limpio, 2
        while limpio in usados:
            limpio = f"{base[:28]} {k}"
            k += 1
        usados.add(limpio)
        hoja = libro.create_sheet(limpio)
        hoja["A1"] = titulo
        hoja["A1"].font = Font(bold=True, size=14)
        hoja["A2"] = (subtitulo + " · " if subtitulo else "") + f"Generado: {datetime.now():%d/%m/%Y %H:%M}"
        hoja["A2"].font = Font(italic=True, color="6B7280")
        fila0 = 4
        for c, h in enumerate(enc, 1):
            celda = hoja.cell(row=fila0, column=c, value=h)
            celda.font = Font(bold=True, color="FFFFFF")
            celda.fill = PatternFill("solid", fgColor="000000")
            celda.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        anchos = [len(str(h)) for h in enc]
        for r, fila in enumerate(filas, fila0 + 1):
            for c, v in enumerate(fila, 1):
                real = valor_real(v)
                celda = hoja.cell(row=r, column=c, value=real)
                if isinstance(real, float):
                    celda.number_format = "#,##0.00"
                elif isinstance(real, date):
                    celda.number_format = "DD/MM/YYYY"
                if str(fila[0]).upper().startswith(("TOTAL", "RESULTADO")) or \
                        (len(fila) > 1 and str(fila[1]).upper() == "TOTAL"):
                    celda.font = Font(bold=True)
                if c <= len(anchos):
                    anchos[c - 1] = max(anchos[c - 1], len(str(v if v is not None else "")))
        for c, a in enumerate(anchos, 1):
            hoja.column_dimensions[get_column_letter(c)].width = min(max(a + 2, 8), 60)
        hoja.freeze_panes = hoja.cell(row=fila0 + 1, column=1)
        if filas:
            hoja.auto_filter.ref = f"A{fila0}:{get_column_letter(len(enc))}{fila0 + len(filas)}"
    if not libro.sheetnames:
        libro.create_sheet("Datos")
    libro.save(ruta)
