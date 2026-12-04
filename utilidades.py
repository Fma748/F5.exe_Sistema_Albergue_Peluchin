"""Funciones de base de datos que usan todas las pantallas (códigos automáticos y mensajes de error)."""
import validaciones as V


def siguiente_codigo(cur, tabla, columna, prefijo):
    """Código automático: PRD-0001, PRD-0002..."""
    cur.execute(f"SELECT COALESCE(MAX(CAST(SUBSTRING_INDEX(`{columna}`,'-',-1) AS UNSIGNED)),0)+1 "
                f"FROM `{tabla}`")
    return f"{prefijo}-{int(cur.fetchone()[0]):04d}"


def texto_error(e):
    n = getattr(e, "errno", None)
    msg = getattr(e, "msg", str(e))
    if n == 1062:
        return "Ya existe un registro con esos datos (nombre o código repetido)."
    if n == 1451:
        return "No se puede eliminar: este registro se usa en otras partes del sistema."
    if n == 1452:
        return "Uno de los datos elegidos ya no existe. Actualiza la lista e inténtalo otra vez."
    if n == 1406:
        return "Uno de los textos es demasiado largo. Acórtalo e inténtalo otra vez."
    if n in (1264, 1690):
        return "Una cantidad es demasiado grande para guardarse."
    if n == 1292:
        return "Una fecha no es válida. Usa el formato DD/MM/AAAA con una fecha que exista."
    if n in (3819, 4025):
        for regla, texto in V.MENSAJES_REGLAS.items():
            if f"`{regla}`" in msg or f"'{regla}'" in msg:
                return texto
        if "_rango" in msg:
            return f"Las fechas deben estar entre {V.FECHA_MIN.year} y {V.FECHA_MAX.year}."
        return "Algún valor no cumple las reglas (cantidades o fechas incorrectas)."
    if n == 1644:
        return msg
    return str(e)
