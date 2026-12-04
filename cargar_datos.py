"""
Carga los datos de prueba (Base_de_Datos/datos_prueba.sql) en la base del albergue.

Uso:   py cargar_datos.py

Antes: crear la base (py crear_base.py) y el administrador (py crear_admin.py).
Llena todas las tablas menos Usuario. Solo se puede cargar en una base sin mascotas
ni productos, para no mezclar ni repetir datos.
"""
import os

from conexion import conectar
from lector_sql import leer_sentencias

RUTA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Base_de_Datos", "datos_prueba.sql")


def main():
    print("=== CARGAR DATOS DE PRUEBA ===")
    cn = conectar()
    if cn is None:
        print("No se pudo conectar a la base. Revisa conexion.py y que MySQL esté iniciado.")
        return
    cur = cn.cursor()
    try:
        cur.execute("SELECT COUNT(*) FROM Usuario")
        if cur.fetchone()[0] == 0:
            print("Primero crea el administrador con:  py crear_admin.py")
            return
        cur.execute("SELECT (SELECT COUNT(*) FROM Mascota) + (SELECT COUNT(*) FROM Producto)")
        if cur.fetchone()[0] > 0:
            print("La base ya tiene mascotas o productos: los datos de prueba solo se cargan en una base vacía.\n"
                  "Para empezar de cero: py crear_base.py, py crear_admin.py y luego este script.")
            return
        sentencias = leer_sentencias(RUTA)
        for sql in sentencias:
            cur.execute(sql)
        cn.commit()
        print(f"Datos cargados ({len(sentencias)} sentencias).")
        for tabla in ("Mascota", "Producto", "Lote", "Movimiento", "Donacion", "Venta", "Ingreso", "Gasto"):
            cur.execute(f"SELECT COUNT(*) FROM {tabla}")
            print(f"  {tabla:<12} {cur.fetchone()[0]}")
        print("\nAhora ejecuta:  py app.py")
    except Exception as e:
        cn.rollback()
        print("No se pudieron cargar los datos:", e)
    finally:
        cur.close()
        cn.close()


if __name__ == "__main__":
    main()
