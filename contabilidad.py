"""
Parte contable básica (cálculos, sin interfaz).

Gasto de una mascota desde que entra hasta que sale:
    d = (salida u hoy) − ingreso + 1                 días en el albergue (se cuenta el día de ingreso)
    c = alimento + veterinaria + higiene             costo de un día de su especie (tabla Costo_Especie)
    Gasto = d × c
    Con el plan contable: perro c = Bs 7,62 · gato c = Bs 3,52  →  un perro un mes (30 días) = Bs 228,60

Ventas, ingresos y gastos de un período:
    Vendido            = Σ cantidad × precio de venta
    Costo de lo vendido= Σ cantidad × costo del accesorio
    Ganancia por ventas= Vendido − Costo de lo vendido
    Total de ingresos  = Vendido + donaciones en efectivo + eventos + adopciones + otros
    Resultado          = Total de ingresos − Costo de lo vendido − Cuidado de los animales − Gastos
"""
from collections import OrderedDict
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP

D0 = Decimal(0)
FUENTES = OrderedDict([("DONACION", "Donaciones en efectivo"), ("EVENTO", "Eventos"),
                       ("ADOPCION", "Cuotas de adopción"), ("OTRO", "Otros ingresos")])
# Valores del plan contable (para cargarlos con un botón si la base no los tiene)
PLAN_ESPECIES = OrderedDict([
    ("Perro", (Decimal("6.12"), Decimal("1.00"), Decimal("0.50"), "Alimento 340 g x Bs 18/kg; desinfectante y bolsas")),
    ("Gato", (Decimal("1.92"), Decimal("0.80"), Decimal("0.80"), "Alimento 80 g x Bs 24/kg; arena y desinfectante")),
])


def dec(v):
    if v is None:
        return D0
    return v if isinstance(v, Decimal) else Decimal(str(v))


def r2(v):
    return dec(v).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def leer_costos_especie(cur):
    cur.execute("""SELECT e.id_especie, e.nombre, c.alimento_dia, c.veterinaria_dia, c.higiene_dia, c.detalle
                   FROM Costo_Especie c JOIN Especie e ON e.id_especie = c.id_especie""")
    res = {}
    for ide, nombre, a, v, h, det in cur.fetchall():
        a, v, h = dec(a), dec(v), dec(h)
        res[ide] = dict(nombre=nombre, alimento=a, veterinaria=v, higiene=h, total=a + v + h, detalle=det or "")
    return res


def dias_estadia(ingreso, salida, desde=None, hasta=None, hoy=None):
    """Días en el albergue (contando el día de ingreso), opcionalmente solo dentro de [desde, hasta]."""
    hoy = hoy or date.today()
    fin = min(salida or hoy, hoy)
    ini = max(ingreso, desde) if desde else ingreso
    if hasta:
        fin = min(fin, hasta)
    return max((fin - ini).days + 1, 0)


def gasto_mascotas(cur, id_mascota=None, desde=None, hasta=None, hoy=None):
    """Una fila por mascota con lo que se gastó en ella desde que entró hasta que salió (u hoy)."""
    hoy = hoy or date.today()
    costos = leer_costos_especie(cur)
    sql = """SELECT m.id_mascota, m.codigo, m.nombre, m.id_especie, e.nombre, COALESCE(r.nombre, ''),
                    m.fecha_ingreso, m.fecha_salida
             FROM Mascota m JOIN Especie e ON e.id_especie = m.id_especie
             LEFT JOIN Raza r ON r.id_raza = m.id_raza"""
    params = ()
    if id_mascota:
        sql += " WHERE m.id_mascota = %s"
        params = (id_mascota,)
    cur.execute(sql + " ORDER BY m.fecha_ingreso, m.id_mascota", params)
    filas = []
    for idm, cod, nom, ide, esp, raza, ing, sal in cur.fetchall():
        d = dias_estadia(ing, sal, desde, hasta, hoy)
        c = costos.get(ide)
        f = dict(id=idm, codigo=cod, nombre=nom, id_especie=ide, especie=esp, raza=raza, ingreso=ing, salida=sal,
                 dias=d, configurado=c is not None, estado="SALIÓ" if sal and sal <= hoy else "EN EL ALBERGUE",
                 costo_dia=c["total"] if c else D0,
                 alimento=r2(d * c["alimento"]) if c else D0, veterinaria=r2(d * c["veterinaria"]) if c else D0,
                 higiene=r2(d * c["higiene"]) if c else D0)
        f["total"] = f["alimento"] + f["veterinaria"] + f["higiene"]
        filas.append(f)
    return filas


def consumo_registrado(cur, id_mascota):
    """Lo que el inventario entregó a la mascota (tabla Beneficiario), por categoría."""
    cur.execute("""SELECT c.nombre, u.abreviatura, SUM(b.cantidad), COUNT(*), MIN(b.fecha), MAX(b.fecha)
                   FROM Beneficiario b JOIN Categoria c ON c.id_categoria = b.id_categoria
                   JOIN Unidad_Medida u ON u.id_unidad = b.id_unidad
                   WHERE b.id_mascota = %s GROUP BY c.nombre, u.abreviatura ORDER BY c.nombre""", (id_mascota,))
    return cur.fetchall()


def resultados(cur, desde, hasta):
    """Lo vendido, lo ganado y lo gastado entre dos fechas."""
    cur.execute("""SELECT a.nombre, SUM(v.cantidad), SUM(v.cantidad * v.precio_unitario),
                          SUM(v.cantidad * v.costo_unitario)
                   FROM Venta v JOIN Accesorio a ON a.id_accesorio = v.id_accesorio
                   WHERE v.fecha BETWEEN %s AND %s GROUP BY a.nombre ORDER BY 3 DESC""", (desde, hasta))
    ventas = [(n, int(q), dec(i), dec(c)) for n, q, i, c in cur.fetchall()]
    vendido = sum((v[2] for v in ventas), D0)
    costo_vendido = sum((v[3] for v in ventas), D0)
    ingresos = OrderedDict((k, D0) for k in FUENTES)
    cur.execute("SELECT fuente, SUM(monto) FROM Ingreso WHERE fecha BETWEEN %s AND %s GROUP BY fuente",
                (desde, hasta))
    for fuente, monto in cur.fetchall():
        ingresos[fuente] = dec(monto)
    otros = sum(ingresos.values(), D0)
    cur.execute("""SELECT concepto, SUM(monto) FROM Gasto WHERE fecha BETWEEN %s AND %s
                   GROUP BY concepto ORDER BY 2 DESC""", (desde, hasta))
    gastos = [(c, dec(m)) for c, m in cur.fetchall()]
    total_gastos = sum((m for _c, m in gastos), D0)
    cuidado = sum((m["total"] for m in gasto_mascotas(cur, desde=desde, hasta=hasta)), D0)
    total_ingresos = vendido + otros
    return dict(desde=desde, hasta=hasta, ventas=ventas, vendido=vendido, costo_vendido=costo_vendido,
                ganancia_ventas=vendido - costo_vendido, unidades=sum(v[1] for v in ventas),
                ingresos=ingresos, otros_ingresos=otros, total_ingresos=total_ingresos,
                gastos=gastos, total_gastos=total_gastos, cuidado=cuidado,
                resultado=total_ingresos - costo_vendido - cuidado - total_gastos)


def movimientos_dinero(cur, desde, hasta):
    """Detalle de ventas, ingresos y gastos del período, por fecha."""
    cur.execute("""SELECT v.fecha, 'VENTA', CONCAT(v.cantidad, ' x ', a.nombre), v.cantidad * v.precio_unitario, v.codigo
                   FROM Venta v JOIN Accesorio a ON a.id_accesorio = v.id_accesorio
                   WHERE v.fecha BETWEEN %s AND %s
                   UNION ALL
                   SELECT fecha, 'INGRESO', CONCAT(fuente, ': ', detalle), monto, codigo
                   FROM Ingreso WHERE fecha BETWEEN %s AND %s
                   UNION ALL
                   SELECT fecha, 'GASTO', concepto, -monto, codigo FROM Gasto WHERE fecha BETWEEN %s AND %s
                   ORDER BY 1 DESC, 5 DESC""", (desde, hasta) * 3)
    return cur.fetchall()


def periodo_mes(anio, mes):
    ini = date(anio, mes, 1)
    fin = date(anio + (mes == 12), mes % 12 + 1, 1) - timedelta(days=1)
    return ini, fin


def meses_atras(n, hoy=None):
    """[(inicio, fin, 'Dic 26')] de los últimos n meses, el actual incluido."""
    from formato import MESES_CORTOS
    hoy = hoy or date.today()
    a, m = hoy.year, hoy.month
    res = []
    for _ in range(n):
        ini, fin = periodo_mes(a, m)
        res.append((ini, min(fin, hoy), f"{MESES_CORTOS[m - 1]} {str(a)[2:]}"))
        m -= 1
        if m == 0:
            a, m = a - 1, 12
    return list(reversed(res))


def por_mes(cur, n=6):
    """Por mes: vendido, otros ingresos, gastos (para las gráficas)."""
    res = []
    for ini, fin, et in meses_atras(n):
        cur.execute("SELECT COALESCE(SUM(cantidad * precio_unitario), 0) FROM Venta WHERE fecha BETWEEN %s AND %s",
                    (ini, fin))
        v = dec(cur.fetchone()[0])
        cur.execute("SELECT COALESCE(SUM(monto), 0) FROM Ingreso WHERE fecha BETWEEN %s AND %s", (ini, fin))
        i = dec(cur.fetchone()[0])
        cur.execute("SELECT COALESCE(SUM(monto), 0) FROM Gasto WHERE fecha BETWEEN %s AND %s", (ini, fin))
        g = dec(cur.fetchone()[0])
        res.append((et, v, i, g))
    return res


# Existencias de cada producto (lo usan «Existencias» y el «Reporte del inventario»)
SQL_EXISTENCIAS = """
SELECT z.*, CASE WHEN z.vigente<=0 THEN 'SIN STOCK'
                 WHEN z.stock_minimo>0 AND z.vigente<=z.stock_minimo THEN 'STOCK BAJO'
                 ELSE 'OK' END AS estado
FROM (
  SELECT p.codigo, p.nombre, c.nombre AS categoria, COALESCE(e.nombre,'Todas') AS especie,
         u.abreviatura, COALESCE(i.stock_actual,0) AS stock_total,
         COALESCE(SUM(CASE WHEN l.fecha_vencimiento IS NULL OR l.fecha_vencimiento>=CURDATE()
                           THEN l.cantidad_actual END),0) AS vigente,
         COALESCE(SUM(CASE WHEN l.fecha_vencimiento<CURDATE() THEN l.cantidad_actual END),0) AS vencido,
         COALESCE(i.stock_minimo,0) AS stock_minimo
  FROM Producto p
  JOIN Categoria c ON c.id_categoria=p.id_categoria
  JOIN Unidad_Medida u ON u.id_unidad=p.id_unidad
  LEFT JOIN Especie e ON e.id_especie=p.id_especie
  LEFT JOIN Inventario i ON i.id_producto=p.id_producto
  LEFT JOIN Lote l ON l.id_producto=p.id_producto
  GROUP BY p.id_producto, p.codigo, p.nombre, c.nombre, e.nombre, u.abreviatura,
           i.stock_actual, i.stock_minimo
) z ORDER BY z.nombre
"""
