"""
Parte contable básica y reportes (se usa como «mixin» de PeluchinApp en app.py).

    - Parte contable: pantalla con los reportes y los registros contables
    - Gasto por mascota: lo gastado en cada mascota desde que entró hasta que salió (y su ficha)
    - Ventas, ingresos y gastos: lo vendido, lo ganado y lo gastado en un período
    - Reporte del inventario: existencias, estado de los productos y lotes por vencer
    - Resumen general con gráficas
    - Descarga de cualquier reporte o lista en PDF y en Excel / CSV

Los métodos usan los de PeluchinApp: self.db(), self.limpiar(), self.pantalla_modulo(), self.crud()...
"""
import tkinter as tk
from collections import OrderedDict
from datetime import date, timedelta
from decimal import Decimal
from tkinter import ttk, messagebox

import contabilidad as K
import graficas as G
from exportar import exportar
from formato import bs, num, fecha as ffecha
from reporte_pdf import Reporte
from ui_comun import (FUENTE, NEGRO, FONDO, BLANCO, NARANJA, VERDE, AZUL, CELESTE, ROSA, ROJO, GRIS, TEXTO,
                      BORDE, AYUDA_BG, MORADO, boton, Accion, AreaDesplazable, guardar_archivo)
from utilidades import siguiente_codigo, texto_error

D0 = Decimal(0)
COL_ALIM, COL_VET, COL_HIG = "#F2994A", "#3B9BD9", "#23874B"
ESTADOS_COLOR = {"STOCK BAJO": "#FFE0E0", "SIN STOCK": "#E6E6E6", "VENCIDO": "#FFD0D0", "POR VENCER": "#FFF0C2",
                 "EN EL ALBERGUE": "#E3F0FA", "SALIÓ": "#F1F1F1", "VENTA": "#E3F4E8", "INGRESO": "#E3F0FA",
                 "GASTO": "#FFEAD3", "SIN COSTO DIARIO": "#FFE0E0"}


def _d(v):
    """Texto de una tabla («1.234,56», «12.00») a Decimal."""
    s = str(v).replace("Bs", "").strip()
    if not s or s == "None":
        return D0
    try:
        if "," in s:
            return Decimal(s.replace(".", "").replace(",", "."))
        return Decimal(s)
    except Exception:
        return D0


class PantallasContables:
    # ==================================================================
    # Bloques: el mismo contenido se muestra en pantalla, en PDF y en Excel
    #   ("h", texto) ("p", texto) ("ayuda", texto) ("formula", texto)
    #   ("kpis", [(título, valor)])
    #   ("tabla", encabezados, filas, opciones)    opciones: total, col_estado, alto, hoja
    #   ("graficas", [f(c, x, y, w, h)], ancho, alto)
    # ==================================================================
    def bloques_tk(self, padre, bloques, ancho_texto=1150):
        for b in bloques:
            tipo = b[0]
            if tipo == "h":
                tk.Label(padre, text=b[1], bg=FONDO, fg="#B4621A", anchor="w",
                         font=(FUENTE, 12, "bold")).pack(fill="x", padx=6, pady=(10, 2))
            elif tipo == "p":
                tk.Label(padre, text=b[1], bg=FONDO, fg=TEXTO, anchor="w", justify="left", wraplength=ancho_texto,
                         font=(FUENTE, 10)).pack(fill="x", padx=6, pady=2)
            elif tipo == "ayuda":
                tk.Label(padre, text="ℹ  " + b[1], bg=AYUDA_BG, fg="#5B4A00", anchor="w", justify="left",
                         wraplength=ancho_texto, font=(FUENTE, 9)).pack(fill="x", padx=6, pady=4, ipady=4, ipadx=4)
            elif tipo == "formula":
                tk.Label(padre, text=b[1], bg=BLANCO, fg="#4B2E83", font=(FUENTE, 11, "bold"),
                         highlightbackground=BORDE, highlightthickness=1).pack(fill="x", padx=6, pady=4, ipady=5)
            elif tipo == "kpis":
                fila = tk.Frame(padre, bg=FONDO)
                fila.pack(fill="x", padx=2, pady=4)
                for i, (t, v) in enumerate(b[1]):
                    fila.grid_columnconfigure(i, weight=1, uniform="k")
                    tarj = tk.Frame(fila, bg=BLANCO, highlightbackground=BORDE, highlightthickness=1)
                    tarj.grid(row=0, column=i, sticky="nsew", padx=4)
                    tk.Frame(tarj, bg=G.PALETA[i % len(G.PALETA)], height=5).pack(fill="x")
                    tk.Label(tarj, text=v, bg=BLANCO, fg=NEGRO, font=(FUENTE, 15, "bold")).pack(pady=(6, 0))
                    tk.Label(tarj, text=t, bg=BLANCO, fg=GRIS, font=(FUENTE, 9), wraplength=220).pack(pady=(0, 6))
            elif tipo == "tabla":
                op = dict(b[3]) if len(b) > 3 else {}
                op.pop("hoja", None)
                self.tabla_simple(padre, b[1], b[2], **op)
            elif tipo == "graficas":
                funciones, w, h = b[1], b[2], b[3]
                c = tk.Canvas(padre, width=w * len(funciones), height=h, bg=FONDO, highlightthickness=0)
                c.pack(anchor="w", padx=6, pady=6)
                for i, f in enumerate(funciones):
                    G.marco(c, i * w + 3, 0, w - 6, h)
                    f(c, i * w + 8, 6, w - 16, h - 12)

    @staticmethod
    def bloques_pdf(r, bloques):
        for b in bloques:
            tipo = b[0]
            if tipo == "h":
                r.h3(b[1])
            elif tipo == "p":
                r.parrafo(b[1])
            elif tipo == "ayuda":
                r.ayuda(b[1])
            elif tipo == "formula":
                r.formula(b[1])
            elif tipo == "kpis":
                r.kpis(b[1], por_fila=min(len(b[1]), 5))
            elif tipo == "tabla":
                op = {k: v for k, v in (b[3] if len(b) > 3 else {}).items() if k in ("total", "col_estado")}
                r.tabla(b[1], b[2], **op)
            elif tipo == "graficas":
                funciones = b[1]
                dibujos = [lambda c, f=f: f(c, 0, 0, 520, 250) for f in funciones]
                for i in range(0, len(dibujos), 2):             # de a dos por fila
                    par = dibujos[i:i + 2]
                    if len(par) == 1:
                        r.grafica(par[0], 520, 250, ancho_max=360)
                    else:
                        r.graficas_lado_a_lado(par, 520, 250)

    @staticmethod
    def bloques_excel(bloques):
        """Hojas de Excel: «Resumen» con los números clave y una hoja por cada tabla."""
        hojas, titulo = [], "Datos"
        resumen = []
        for b in bloques:
            if b[0] == "h":
                titulo = b[1]
            elif b[0] == "kpis":
                resumen += [[t, v] for t, v in b[1]]
            elif b[0] == "tabla":
                op = b[3] if len(b) > 3 else {}
                filas = list(b[2]) + ([op["total"]] if op.get("total") else [])
                hojas.append((op.get("hoja") or titulo, b[1], filas))
        if resumen:
            hojas.insert(0, ("Resumen", ["CONCEPTO", "VALOR"], resumen))
        return hojas or [("Datos", ["SIN DATOS"], [])]

    def tabla_simple(self, padre, encabezados, filas, total=None, col_estado=None, alto=None, anchos=None):
        caja = tk.Frame(padre, bg=BLANCO, highlightbackground=BORDE, highlightthickness=1)
        caja.pack(fill="x", padx=6, pady=4)
        cols = [f"c{i}" for i in range(len(encabezados))]
        n = len(filas) + (1 if total else 0)
        tv = ttk.Treeview(caja, columns=cols, show="headings", height=alto or min(max(n, 1), 12))
        for i, (c, h) in enumerate(zip(cols, encabezados)):
            tv.heading(c, text=h)
            ancho = (anchos or {}).get(i) or max(80, len(str(h)) * 10 + 20,
                                                 min(330, max([0] + [len(str(f[i])) for f in filas[:50]]) * 8 + 16))
            tv.column(c, width=ancho, anchor="w" if i == 0 else "center", stretch=i == 0)
        tv.tag_configure("impar", background="#FFF4E5")
        tv.tag_configure("total", background="#FDE7CF", font=(FUENTE, 10, "bold"))
        for nombre, color in ESTADOS_COLOR.items():
            tv.tag_configure(nombre, background=color)
        for k, f in enumerate(filas):
            tag = "impar" if k % 2 else "par"
            if col_estado is not None and str(f[col_estado]) in ESTADOS_COLOR:
                tag = str(f[col_estado])
            tv.insert("", "end", values=["" if v is None else v for v in f], tags=(tag,))
        if total:
            tv.insert("", "end", values=total, tags=("total",))
        if alto and n > alto:
            sb = ttk.Scrollbar(caja, orient="vertical", command=tv.yview)
            tv.configure(yscrollcommand=sb.set)
            sb.pack(side="right", fill="y")
        tv.pack(fill="x", expand=True)
        return tv

    # ------------------------------------------------------------------
    # Descargar en PDF y Excel / CSV
    # ------------------------------------------------------------------
    def nombre_usuario(self):
        return (self.usuario or {}).get("nombre", "")

    def botones_descarga(self, padre, obtener, lado="right", size=9):
        """Botones PDF y EXCEL. obtener() devuelve dict(titulo, subtitulo, bloques, horizontal) o None."""
        b_pdf = boton(padre, "🖨  PDF", lambda: self.descargar(obtener, "pdf"), bg=NEGRO, size=size, pady=6)
        b_xls = boton(padre, "📊  EXCEL", lambda: self.descargar(obtener, "excel"), bg=VERDE, size=size, pady=6)
        for b in ((b_pdf, b_xls) if lado == "left" else (b_xls, b_pdf)):     # siempre PDF y luego EXCEL
            b.pack(side=lado, padx=(6, 0))

    def descargar(self, obtener, tipo, padre=None):
        spec = obtener()
        if not spec:
            return
        titulo, sub, bloques = spec["titulo"], spec.get("subtitulo", ""), spec["bloques"]
        if tipo == "pdf":
            def crear(ruta):
                r = Reporte(titulo, sub, usuario=self.nombre_usuario(), horizontal=spec.get("horizontal", False))
                self.bloques_pdf(r, bloques)
                r.guardar(ruta)
        else:
            def crear(ruta):
                exportar(ruta, titulo, self.bloques_excel(bloques), sub)
        guardar_archivo(crear, titulo, tipo, padre or self.root)

    def spec_treeview(self, titulo, tv, ayuda="", subtitulo="", col_estado=None, total=None):
        """Reporte con lo que se ve en una tabla de la pantalla (respeta la búsqueda)."""
        cols = list(tv["displaycolumns"])
        if cols == ["#all"]:
            cols = list(tv["columns"])
        todas = list(tv["columns"])
        enc = [tv.heading(c, "text") for c in cols]
        filas = []
        for i in tv.get_children():
            dic = dict(zip(todas, tv.item(i, "values")))
            filas.append([dic.get(c, "") for c in cols])
        bloques = ([("ayuda", ayuda)] if ayuda else []) + [("p", f"{len(filas)} registro(s)."),
                                                          ("tabla", enc, filas, {"total": total, "col_estado": col_estado,
                                                                                 "hoja": titulo[:31]})]
        if total:
            bloques[-1][3]["total"] = total(enc, filas)
        return dict(titulo=titulo, subtitulo=subtitulo, bloques=bloques, horizontal=len(cols) > 6)

    @staticmethod
    def total_lista(clave):
        """Fila de totales para el PDF / Excel de algunas listas (suma la columna de montos)."""
        columnas = {"Ventas de accesorios": ["CANTIDAD", "TOTAL (BS)", "GANANCIA (BS)"], "Ingresos": ["MONTO"],
                    "Gastos": ["MONTO"], "Mascotas": ["DÍAS", "GASTO (BS)"]}
        if clave not in columnas:
            return None

        def total(enc, filas):
            fila = [""] * len(enc)
            fila[0] = "TOTAL"
            for nombre in columnas[clave]:
                if nombre in enc:
                    i = enc.index(nombre)
                    fila[i] = num(sum((_d(f[i]) for f in filas), D0))
            return fila
        return total

    def consultar(self, funcion, *args, **kw):
        cn = self.db()
        if cn is None:
            return None
        cur = cn.cursor()
        try:
            return funcion(cur, *args, **kw)
        except Exception as e:
            messagebox.showerror("Consulta", texto_error(e))
            return None
        finally:
            cur.close()
            cn.close()

    def contable_lista(self):
        """True si la base tiene las tablas contables; si no, explica qué hacer."""
        def ver(cur):
            cur.execute("SHOW TABLES LIKE 'Costo_Especie'")
            return cur.fetchone() is not None
        ok = self.consultar(ver)
        if ok is False:
            messagebox.showwarning("Parte contable", "La base de datos todavía no tiene las tablas de la parte "
                                                     "contable.\n\nCierra el programa y ejecuta:   py completar_base.py\n"
                                                     "(agrega las tablas nuevas sin borrar ningún dato).")
        return bool(ok)

    # ==================================================================
    # PARTE CONTABLE (pantalla principal)
    # ==================================================================
    def parte_contable(self, al_terminar=None):
        if not self.contable_lista():
            return
        self.limpiar()
        self.pantalla_modulo("Parte contable", "Reportes de lo que se gasta, se vende, se gana y lo que hay en el "
                                               "inventario. Todos se pueden descargar en PDF y en Excel / CSV.", "💰")
        cuerpo = tk.Frame(self.area, bg=FONDO)
        cuerpo.pack(fill="both", expand=True, padx=24, pady=14)
        secciones = [
            ("📊  REPORTES", "Para revisar, imprimir o descargar", NARANJA, [
                ("🐾", "Gasto por mascota", "Lo gastado en cada mascota desde que entró hasta que salió",
                 self.gasto_por_mascota),
                ("💵", "Ventas, ingresos y gastos", "Lo vendido, lo ganado y lo gastado en un período",
                 self.reporte_resultados),
                ("📦", "Reporte del inventario", "Existencias, productos con poco stock y lotes por vencer",
                 self.reporte_inventario),
            ]),
            ("✏️  REGISTROS", "Datos que alimentan los reportes", MORADO, [
                ("🛒", "Ventas de accesorios", "Cada venta descuenta el stock", lambda: self.crud("Ventas de accesorios")),
                ("💰", "Ingresos", "Donaciones en efectivo, eventos y adopciones", lambda: self.crud("Ingresos")),
                ("🧾", "Gastos", "Alquiler, luz, agua, internet...", lambda: self.crud("Gastos")),
                ("🎀", "Accesorios", "Costo, precio de venta y stock", lambda: self.crud("Accesorios")),
                ("🥣", "Costo diario por especie", "Alimento + veterinaria + higiene de un día",
                 lambda: self.crud("Costo diario por especie")),
            ]),
        ]
        for c, (titulo, desc, color, acciones) in enumerate(secciones):
            cuerpo.grid_columnconfigure(c, weight=1, uniform="col")
            tarj = tk.Frame(cuerpo, bg=BLANCO, highlightbackground=BORDE, highlightthickness=1)
            tarj.grid(row=0, column=c, sticky="nsew", padx=10)
            tk.Frame(tarj, bg=color, height=6).pack(fill="x")
            tk.Label(tarj, text=titulo, bg=BLANCO, fg=NEGRO, font=(FUENTE, 13, "bold"), anchor="w").pack(fill="x", padx=14, pady=(10, 0))
            tk.Label(tarj, text=desc, bg=BLANCO, fg=GRIS, font=(FUENTE, 9), anchor="w").pack(fill="x", padx=14, pady=(0, 8))
            for icono, nombre, d, accion in acciones:
                Accion(tarj, icono, nombre, d, accion, color).pack(fill="x", padx=10, pady=4)
        self.pantalla = dict(secciones=secciones)

    # ==================================================================
    # GASTO POR MASCOTA
    # ==================================================================
    def gasto_por_mascota(self, al_terminar=None):
        if not self.contable_lista():
            return
        self.limpiar()
        self.pantalla_modulo(
            "Gasto por mascota",
            "Lo que se gastó en cada mascota desde que entró hasta que salió (o hasta hoy si sigue en el albergue): "
            "días × costo de un día de su especie (alimento + veterinaria + higiene). "
            "Doble clic en una mascota para ver su ficha.", "🐾")
        barra = tk.Frame(self.area, bg=FONDO)
        barra.pack(fill="x", padx=20, pady=(10, 2))
        tk.Label(barra, text="Mascotas:", bg=FONDO, font=(FUENTE, 9, "bold")).pack(side="left")
        cb_estado = ttk.Combobox(barra, state="readonly", width=15, values=["Todas", "En el albergue", "Ya salieron"])
        cb_estado.set("Todas")
        cb_estado.pack(side="left", padx=(4, 12))
        tk.Label(barra, text="Especie:", bg=FONDO, font=(FUENTE, 9, "bold")).pack(side="left")
        cb_esp = ttk.Combobox(barra, state="readonly", width=12,
                              values=["Todas"] + [o.split(" - ", 1)[1] for o in self.opciones_fk("id_especie")])
        cb_esp.set("Todas")
        cb_esp.pack(side="left", padx=(4, 12))
        tk.Label(barra, text="Buscar:", bg=FONDO, font=(FUENTE, 9, "bold")).pack(side="left")
        buscar = tk.StringVar()
        ttk.Entry(barra, textvariable=buscar, width=16).pack(side="left", padx=(4, 10))
        boton(barra, "🔍  VER FICHA", lambda: ver_ficha(), bg=AZUL, size=9, pady=6).pack(side="left")
        self.botones_descarga(barra, lambda: spec())
        aviso = tk.Label(self.area, text="", bg=FONDO, fg=ROJO, font=(FUENTE, 9, "bold"), anchor="w")
        aviso.pack(fill="x", padx=22)

        cols = ["codigo", "nombre", "especie", "ingreso", "salida", "dias", "costo_dia", "alimento", "veterinaria",
                "higiene", "total", "estado"]
        titulos = ["CÓDIGO", "MASCOTA", "ESPECIE", "INGRESO", "SALIDA", "DÍAS", "COSTO/DÍA", "ALIMENTO",
                   "VETERINARIA", "HIGIENE", "TOTAL BS", "ESTADO"]
        caja = tk.Frame(self.area, bg=BLANCO, highlightbackground=BORDE, highlightthickness=1)
        caja.pack(fill="both", expand=True, padx=20, pady=4)
        tv = ttk.Treeview(caja, columns=cols, show="headings", height=6)
        for c, t, w in zip(cols, titulos, [85, 110, 80, 88, 88, 55, 90, 95, 100, 80, 95, 120]):
            tv.heading(c, text=t)
            tv.column(c, width=w, anchor="w" if c in ("codigo", "nombre", "especie") else "center",
                      stretch=c == "nombre")
        for nombre in ("EN EL ALBERGUE", "SALIÓ", "SIN COSTO DIARIO"):
            tv.tag_configure(nombre, background=ESTADOS_COLOR[nombre])
        sb = ttk.Scrollbar(caja, orient="vertical", command=tv.yview)
        tv.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        tv.pack(fill="both", expand=True)
        totales = tk.Label(self.area, text="", bg=FONDO, fg=NEGRO, font=(FUENTE, 10, "bold"), anchor="w")
        totales.pack(fill="x", padx=22, pady=(2, 0))
        lienzo = tk.Canvas(self.area, height=186, bg=FONDO, highlightthickness=0)
        lienzo.pack(fill="x", padx=20, pady=(4, 6))
        estado = {"filas": self.consultar(K.gasto_mascotas) or [], "vis": []}

        def fila_tabla(f):
            return [f["codigo"], f["nombre"], f["especie"], ffecha(f["ingreso"]), ffecha(f["salida"]) or "—",
                    f["dias"], num(f["costo_dia"]), num(f["alimento"]), num(f["veterinaria"]), num(f["higiene"]),
                    num(f["total"]), f["estado"] if f["configurado"] else "SIN COSTO DIARIO"]

        def fila_total(vis):
            return ["", "TOTAL", "", "", "", num(sum(f["dias"] for f in vis), 0), "",
                    num(sum((f["alimento"] for f in vis), D0)), num(sum((f["veterinaria"] for f in vis), D0)),
                    num(sum((f["higiene"] for f in vis), D0)), num(sum((f["total"] for f in vis), D0)), ""]

        def mostrar(*_):
            tv.delete(*tv.get_children())
            est, esp, txt = cb_estado.get(), cb_esp.get(), buscar.get().strip().lower()
            vis = [f for f in estado["filas"]
                   if not (est == "En el albergue" and f["estado"] != "EN EL ALBERGUE")
                   and not (est == "Ya salieron" and f["estado"] != "SALIÓ")
                   and (esp == "Todas" or f["especie"] == esp)
                   and (not txt or txt in f["nombre"].lower() or txt in f["codigo"].lower())]
            for f in vis:
                tv.insert("", "end", iid=str(f["id"]), values=fila_tabla(f), tags=(fila_tabla(f)[-1],))
            estado["vis"] = vis
            sin = sorted({f["especie"] for f in vis if not f["configurado"]})
            aviso.configure(text=f"⚠  Sin costo diario registrado: {', '.join(sin)}. Regístralo en Parte contable › "
                                 "«Costo diario por especie»." if sin else "")
            total = sum((f["total"] for f in vis), D0)
            dias = sum(f["dias"] for f in vis)
            totales.configure(text=f"{len(vis)} mascota(s)  ·  {num(dias, 0)} días en total  ·  gasto total {bs(total)}"
                                   + (f"  ·  promedio {bs(total / len(vis))} por mascota" if vis else ""))
            dibujar()

        def dibujar():
            lienzo.delete("all")
            w = max(lienzo.winfo_width(), 1150) / 2
            for i, f in enumerate(self.graficas_mascotas(estado["vis"])):
                G.marco(lienzo, i * w + 2, 0, w - 6, 183)
                f(lienzo, i * w + 6, 4, w - 14, 176)

        def ver_ficha():
            sel = tv.selection()
            if not sel:
                messagebox.showinfo("Ficha", "Elige primero una mascota de la lista.")
                return
            self.ficha_mascota(int(sel[0]))

        def spec():
            vis = estado["vis"]
            sub = f"Mascotas: {cb_estado.get()} · Especie: {cb_esp.get()}"
            total = sum((f["total"] for f in vis), D0)
            return dict(titulo="Gasto por mascota", subtitulo=sub, horizontal=True, bloques=[
                ("formula", "Gasto = días en el albergue × (alimento + veterinaria + higiene de un día)"),
                ("kpis", [("Mascotas", str(len(vis))), ("Días en total", num(sum(f["dias"] for f in vis), 0)),
                          ("Gasto total", bs(total)),
                          ("Promedio por mascota", bs(total / len(vis)) if vis else bs(0))]),
                ("graficas", self.graficas_mascotas(vis), 520, 250),
                ("h", "Detalle por mascota"),
                ("tabla", titulos, [fila_tabla(f) for f in vis],
                 {"total": fila_total(vis), "col_estado": 11, "hoja": "Gasto por mascota"})])

        for w in (cb_estado, cb_esp):
            w.bind("<<ComboboxSelected>>", mostrar)
        buscar.trace_add("write", mostrar)
        tv.bind("<Double-1>", lambda e: ver_ficha())
        lienzo.bind("<Configure>", lambda e: dibujar())
        mostrar()
        self.pantalla = dict(tabla=tv, spec=spec, ficha=ver_ficha, estado=estado)

    def graficas_mascotas(self, filas):
        top = sorted(filas, key=lambda f: -f["total"])[:8]
        por_esp = OrderedDict()
        for f in filas:
            por_esp[f["especie"]] = por_esp.get(f["especie"], D0) + f["total"]
        return [
            lambda c, x, y, w, h: G.barras(c, x, y, w, h, [f["nombre"] for f in top],
                                           [("Bs", NARANJA, [f["total"] for f in top])],
                                           "Mascotas en las que más se gastó (Bs)", horizontal=True,
                                           formato=lambda v: num(v, 0)),
            lambda c, x, y, w, h: G.dona(c, x, y, w, h, list(por_esp), list(por_esp.values()),
                                         texto_titulo="Gasto total por especie", formato=lambda v: bs(v, 0),
                                         centro=("Total", bs(sum(por_esp.values(), D0), 0))),
        ]

    # ------------------------------------------------------------------
    # Ficha de una mascota
    # ------------------------------------------------------------------
    def datos_ficha(self, cur, id_mascota):
        filas = K.gasto_mascotas(cur, id_mascota=id_mascota)
        if not filas:
            return None
        m = filas[0]
        return dict(m=m, costo=K.leer_costos_especie(cur).get(m["id_especie"]),
                    consumo=K.consumo_registrado(cur, id_mascota), fin=min(m["salida"] or date.today(), date.today()))

    def bloques_ficha(self, d):
        m, c = d["m"], d["costo"]
        b = [("kpis", [("Días en el albergue", num(m["dias"], 0)), ("Costo de un día", bs(m["costo_dia"])),
                       ("GASTO TOTAL", bs(m["total"]))]),
             ("p", f"{m['nombre']} ({m['codigo']}) · {m['especie']}{' · ' + m['raza'] if m['raza'] else ''} · "
                   f"ingresó el {ffecha(m['ingreso'])} · "
                   + (f"salió el {ffecha(m['salida'])}" if m["salida"] else "sigue en el albergue")),
             ("formula", f"Días = {'salida' if m['salida'] else 'hoy'} − ingreso + 1 = {ffecha(d['fin'])} − "
                         f"{ffecha(m['ingreso'])} + 1 = {m['dias']} días")]
        if c:
            b += [("h", "Cálculo del gasto"),
                  ("tabla", ["CONCEPTO", "COSTO DE UN DÍA", "DÍAS", "GASTO (BS)"], [
                      ["Alimento", num(c["alimento"]), m["dias"], num(m["alimento"])],
                      ["Veterinaria e insumos", num(c["veterinaria"]), m["dias"], num(m["veterinaria"])],
                      ["Higiene", num(c["higiene"]), m["dias"], num(m["higiene"])]],
                   {"total": ["TOTAL", num(c["total"]), m["dias"], num(m["total"])], "hoja": "Cálculo"}),
                  ("formula", f"Gasto = {m['dias']} días × {bs(c['total'])} = {bs(m['total'])}"),
                  ("graficas", [lambda cv, x, y, w, h: G.dona(cv, x, y, w, h, ["Alimento", "Veterinaria", "Higiene"],
                                                              [m["alimento"], m["veterinaria"], m["higiene"]],
                                                              [COL_ALIM, COL_VET, COL_HIG], "¿En qué se gastó?",
                                                              formato=lambda v: bs(v),
                                                              centro=("Total", bs(m["total"], 0)))], 560, 230)]
        else:
            b.append(("ayuda", f"La especie «{m['especie']}» no tiene costo diario registrado: su gasto sale en 0. "
                               "Regístralo en Parte contable › «Costo diario por especie»."))
        b += [("h", "Lo que el inventario le entregó"),
              ("tabla", ["CATEGORÍA", "CANTIDAD", "UNIDAD", "ENTREGAS", "PRIMERA", "ÚLTIMA"],
               [[cat, num(q), u, n, ffecha(a), ffecha(z)] for cat, u, q, n, a, z in d["consumo"]],
               {"hoja": "Consumo"})]
        return b

    def ficha_mascota(self, id_mascota):
        d = self.consultar(self.datos_ficha, id_mascota)
        if not d:
            return
        m = d["m"]
        v = tk.Toplevel(self.root)
        v.title(f"Ficha de gasto · {m['nombre']} ({m['codigo']})")
        v.configure(bg=FONDO)
        v.geometry(f"860x640+{self.root.winfo_rootx() + 40}+{self.root.winfo_rooty() + 20}")
        v.transient(self.root)
        barra = tk.Frame(v, bg=NEGRO)
        barra.pack(fill="x")
        tk.Label(barra, text=f"🐾  {m['nombre']} ({m['codigo']})", bg=NEGRO, fg=BLANCO,
                 font=(FUENTE, 14, "bold")).pack(side="left", padx=14, pady=8)
        boton(barra, "✖  Cerrar", v.destroy, bg="#333333", size=9, pady=5).pack(side="right", padx=8)

        def spec():
            return dict(titulo=f"Ficha de gasto - {m['nombre']}", subtitulo=f"{m['codigo']} · {m['especie']}",
                        bloques=self.bloques_ficha(d))
        boton(barra, "📊  EXCEL", lambda: self.descargar(spec, "excel", v), bg=VERDE, size=9,
              pady=5).pack(side="right")
        boton(barra, "🖨  PDF", lambda: self.descargar(spec, "pdf", v), bg=NARANJA, fg=NEGRO, size=9,
              pady=5).pack(side="right", padx=6)
        tk.Frame(v, bg=NARANJA, height=4).pack(fill="x")
        area = AreaDesplazable(v)
        area.pack(fill="both", expand=True, padx=8, pady=6)
        self.bloques_tk(area.interior, self.bloques_ficha(d), ancho_texto=800)
        self.ventana_ficha = dict(ventana=v, spec=spec)

    # ==================================================================
    # VENTAS, INGRESOS Y GASTOS
    # ==================================================================
    def reporte_resultados(self, al_terminar=None):
        if not self.contable_lista():
            return
        self.limpiar()
        self.pantalla_modulo("Ventas, ingresos y gastos",
                             "Lo que se vendió, lo que se ganó y lo que se gastó en el período elegido. "
                             "Resultado = ingresos − costo de lo vendido − cuidado de los animales − gastos.", "💵")
        barra = tk.Frame(self.area, bg=FONDO)
        barra.pack(fill="x", padx=20, pady=(10, 2))
        tk.Label(barra, text="Período:", bg=FONDO, font=(FUENTE, 10, "bold")).pack(side="left")
        cb = ttk.Combobox(barra, state="readonly", width=15,
                          values=["Este mes", "Mes anterior", "Últimos 6 meses", "Este año", "Personalizado"])
        cb.set("Este mes")
        cb.pack(side="left", padx=6)
        m_d, e_d = self.campo_fecha(barra, 11)
        m_d.pack(side="left", padx=(6, 2))
        tk.Label(barra, text="a", bg=FONDO).pack(side="left")
        m_h, e_h = self.campo_fecha(barra, 11)
        m_h.pack(side="left", padx=2)
        boton(barra, "▶  VER", lambda: calcular(), bg=AZUL, size=9, pady=6).pack(side="left", padx=8)
        self.botones_descarga(barra, lambda: spec())
        area = AreaDesplazable(self.area)
        area.pack(fill="both", expand=True, padx=14, pady=4)
        estado = {"bloques": None, "sub": ""}

        def poner(*_):
            hoy = date.today()
            sel = cb.get()
            if sel == "Personalizado":
                return
            if sel == "Este mes":
                d, h = hoy.replace(day=1), hoy
            elif sel == "Mes anterior":
                fin = hoy.replace(day=1) - timedelta(days=1)
                d, h = fin.replace(day=1), fin
            elif sel == "Últimos 6 meses":
                d, h = K.meses_atras(6)[0][0], hoy
            else:
                d, h = date(hoy.year, 1, 1), hoy
            for e, val in ((e_d, d), (e_h, h)):
                e.delete(0, "end")
                e.insert(0, val.strftime("%d/%m/%Y"))
            calcular()

        def calcular():
            try:
                d = self.leer_fecha(e_d.get(), "Desde")
                h = self.leer_fecha(e_h.get(), "Hasta")
                if h < d:
                    raise ValueError("«Hasta» no puede ser anterior a «Desde».")
            except ValueError as e:
                messagebox.showwarning("Revisa los datos", str(e))
                return
            datos = self.consultar(lambda cur: (K.resultados(cur, d, h), K.movimientos_dinero(cur, d, h),
                                                K.por_mes(cur, 6)))
            if datos is None:
                return
            estado["bloques"] = self.bloques_resultados(*datos)
            estado["sub"] = f"Del {ffecha(d)} al {ffecha(h)}"
            for w in area.interior.winfo_children():
                w.destroy()
            self.bloques_tk(area.interior, estado["bloques"])

        def spec():
            if not estado["bloques"]:
                return None
            return dict(titulo="Ventas, ingresos y gastos", subtitulo=estado["sub"], bloques=estado["bloques"])

        cb.bind("<<ComboboxSelected>>", poner)
        poner()
        self.pantalla = dict(periodo=cb, desde=e_d, hasta=e_h, calcular=calcular, spec=spec)

    def bloques_resultados(self, r, detalle, meses):
        filas = [["Vendido (accesorios)", num(r["vendido"])]]
        filas += [[nombre, num(r["ingresos"][k])] for k, nombre in K.FUENTES.items()]
        filas += [["= Total de ingresos", num(r["total_ingresos"])],
                  ["(−) Costo de lo vendido", num(r["costo_vendido"])],
                  ["(−) Cuidado de los animales (alimento, veterinaria, higiene)", num(r["cuidado"])],
                  ["(−) Gastos", num(r["total_gastos"])]]
        ventas = [[n, q, num(i), num(c), num(i - c)] for n, q, i, c in r["ventas"]]
        gastos = [[c, num(m)] for c, m in r["gastos"]]
        det = [[ffecha(f), t, d, num(m), cod] for f, t, d, m, cod in detalle]
        res = r["resultado"]
        return [
            ("kpis", [("Vendido", bs(r["vendido"])), ("Ganancia por ventas", bs(r["ganancia_ventas"])),
                      ("Otros ingresos", bs(r["otros_ingresos"])), ("Gastos", bs(r["total_gastos"])),
                      ("Resultado" if res >= 0 else "Pérdida", bs(res))]),
            ("graficas", [
                lambda c, x, y, w, h: G.barras(c, x, y, w, h, [m[0] for m in meses],
                                               [("Ingresos (ventas + otros)", VERDE, [m[1] + m[2] for m in meses]),
                                                ("Gastos", ROJO, [m[3] for m in meses])],
                                               "Ingresos y gastos de los últimos 6 meses (Bs)",
                                               formato=lambda v: num(v, 0)),
                lambda c, x, y, w, h: G.dona(c, x, y, w, h, ["Ventas"] + list(K.FUENTES.values()),
                                             [r["vendido"]] + list(r["ingresos"].values()),
                                             texto_titulo="¿De dónde vino el dinero?", formato=lambda v: bs(v, 0),
                                             centro=("Total", bs(r["total_ingresos"], 0)))], 575, 260),
            ("h", "Resumen del período"),
            ("tabla", ["CONCEPTO", "MONTO (BS)"], filas,
             {"total": ["RESULTADO" if res >= 0 else "RESULTADO (PÉRDIDA)", num(res)], "hoja": "Resumen del período"}),
            ("h", "Lo vendido por accesorio"),
            ("tabla", ["ACCESORIO", "UNIDADES", "VENDIDO", "COSTO", "GANANCIA"], ventas,
             {"total": ["TOTAL", r["unidades"], num(r["vendido"]), num(r["costo_vendido"]), num(r["ganancia_ventas"])],
              "hoja": "Ventas"}),
            ("h", "Lo gastado por concepto"),
            ("tabla", ["CONCEPTO", "MONTO (BS)"], gastos, {"total": ["TOTAL", num(r["total_gastos"])], "hoja": "Gastos"}),
            ("h", "Detalle de ventas, ingresos y gastos"),
            ("tabla", ["FECHA", "TIPO", "DETALLE", "MONTO (BS)", "CÓDIGO"], det,
             {"col_estado": 1, "alto": 10, "hoja": "Detalle"}),
        ]

    # ==================================================================
    # REPORTE DEL INVENTARIO
    # ==================================================================
    def reporte_inventario(self, al_terminar=None):
        self.limpiar()
        self.pantalla_modulo("Reporte del inventario", "Cuánto hay de cada producto, cuáles tienen poco stock y qué "
                                                       "lotes vencen en los próximos 30 días.", "📦")
        barra = tk.Frame(self.area, bg=FONDO)
        barra.pack(fill="x", padx=20, pady=(10, 2))
        tk.Label(barra, text="Existencias al " + date.today().strftime("%d/%m/%Y"), bg=FONDO,
                 font=(FUENTE, 10, "bold")).pack(side="left")
        self.botones_descarga(barra, lambda: spec())
        datos = self.consultar(self.datos_inventario)
        if datos is None:
            return
        bloques = self.bloques_inventario(datos)
        area = AreaDesplazable(self.area)
        area.pack(fill="both", expand=True, padx=14, pady=4)
        self.bloques_tk(area.interior, bloques)

        def spec():
            return dict(titulo="Reporte del inventario", subtitulo="Existencias al " + date.today().strftime("%d/%m/%Y"),
                        bloques=bloques, horizontal=True)
        self.pantalla = dict(spec=spec)

    def datos_inventario(self, cur):
        cur.execute(K.SQL_EXISTENCIAS)
        productos = cur.fetchall()
        cur.execute("""SELECT l.codigo, p.nombre, l.cantidad_actual, u.abreviatura, l.fecha_vencimiento,
                              CASE WHEN l.fecha_vencimiento < CURDATE() THEN 'VENCIDO' ELSE 'POR VENCER' END
                       FROM Lote l JOIN Producto p ON p.id_producto = l.id_producto
                       JOIN Unidad_Medida u ON u.id_unidad = p.id_unidad
                       WHERE l.cantidad_actual > 0 AND l.fecha_vencimiento IS NOT NULL
                         AND l.fecha_vencimiento <= DATE_ADD(CURDATE(), INTERVAL 30 DAY)
                       ORDER BY l.fecha_vencimiento""")
        lotes = cur.fetchall()
        cur.execute("""SELECT DATE_FORMAT(m.fecha, '%Y-%m'), m.tipo_movimiento, COUNT(*) FROM Movimiento m
                       WHERE m.fecha >= DATE_SUB(CURDATE(), INTERVAL 6 MONTH) GROUP BY 1, 2""")
        movs = cur.fetchall()
        return dict(productos=productos, lotes=lotes, movs=movs)

    def bloques_inventario(self, d):
        prods = d["productos"]
        estados = OrderedDict([("OK", 0), ("STOCK BAJO", 0), ("SIN STOCK", 0)])
        por_cat = OrderedDict()
        for p in prods:
            estados[p[9]] = estados.get(p[9], 0) + 1
            por_cat[p[2]] = por_cat.get(p[2], 0) + 1
        criticos = sorted([p for p in prods if p[8] and p[8] > 0], key=lambda p: (p[6] or 0) - (p[8] or 0))[:10]
        meses = OrderedDict()
        for _ini, fin, et in K.meses_atras(6):
            meses[fin.strftime("%Y-%m")] = [et, 0, 0]
        for mes, tipo, n in d["movs"]:
            if mes in meses:
                meses[mes][1 if tipo == "ENTRADA" else 2] += n
        filas = [[p[0], p[1], p[2], p[3], p[4], num(p[5]), num(p[6]), num(p[7]), num(p[8]), p[9]] for p in prods]
        lotes = [[c, n, num(q), u, ffecha(v), e] for c, n, q, u, v, e in d["lotes"]]
        return [
            ("kpis", [("Productos", str(len(prods))), ("Con stock bajo o sin stock", str(estados["STOCK BAJO"] + estados["SIN STOCK"])),
                      ("Lotes por vencer (30 días)", str(sum(1 for l in d["lotes"] if l[5] == "POR VENCER"))),
                      ("Lotes vencidos con existencia", str(sum(1 for l in d["lotes"] if l[5] == "VENCIDO")))]),
            ("graficas", [
                lambda c, x, y, w, h: G.dona(c, x, y, w, h, list(estados), list(estados.values()), [VERDE, NARANJA, GRIS],
                                             "Estado de los productos", formato=lambda v: num(v, 0),
                                             centro=("Productos", str(len(prods)))),
                lambda c, x, y, w, h: G.barras(c, x, y, w, h, [p[1] for p in criticos],
                                               [("Vigente", VERDE, [p[6] for p in criticos]),
                                                ("Stock mínimo", ROJO, [p[8] for p in criticos])],
                                               "Productos más cerca de su stock mínimo", horizontal=True)], 575, 260),
            ("graficas", [
                lambda c, x, y, w, h: G.barras(c, x, y, w, h, [v[0] for v in meses.values()],
                                               [("Entradas", VERDE, [v[1] for v in meses.values()]),
                                                ("Salidas", NARANJA, [v[2] for v in meses.values()])],
                                               "Movimientos por mes", formato=lambda v: num(v, 0)),
                lambda c, x, y, w, h: G.barras(c, x, y, w, h, list(por_cat), [("Productos", CELESTE, list(por_cat.values()))],
                                               "Productos por categoría", formato=lambda v: num(v, 0))], 575, 260),
            ("h", "Existencias por producto"),
            ("tabla", ["CÓDIGO", "PRODUCTO", "CATEGORÍA", "ESPECIE", "UNIDAD", "STOCK TOTAL", "VIGENTE", "VENCIDO",
                       "STOCK MÍNIMO", "ESTADO"], filas, {"col_estado": 9, "alto": 12, "hoja": "Existencias"}),
            ("h", "Lotes vencidos o por vencer (próximos 30 días)"),
            ("tabla", ["LOTE", "PRODUCTO", "CANTIDAD", "UNIDAD", "VENCE", "ESTADO"], lotes,
             {"col_estado": 5, "hoja": "Lotes por vencer"}),
        ]

    # ==================================================================
    # RESUMEN GENERAL (con gráficas)
    # ==================================================================
    def resumen(self):
        self.limpiar()
        self.pantalla_modulo("Resumen general", "Un vistazo rápido a los números del albergue.", "📊")
        datos = self.consultar(self.datos_resumen)
        if datos is None:
            return
        barra = tk.Frame(self.area, bg=FONDO)
        barra.pack(fill="x", padx=20, pady=(10, 0))
        bloques = self.bloques_resumen(datos)
        self.botones_descarga(barra, lambda: dict(titulo="Resumen general", bloques=bloques))
        area = AreaDesplazable(self.area)
        area.pack(fill="both", expand=True, padx=14, pady=4)
        self.bloques_tk(area.interior, bloques)
        self.pantalla = dict(spec=lambda: dict(titulo="Resumen general", bloques=bloques))

    def datos_resumen(self, cur):
        consultas = [
            ("Productos registrados", "SELECT COUNT(*) FROM Producto"),
            ("Mascotas en el albergue", "SELECT COUNT(*) FROM Mascota WHERE fecha_salida IS NULL OR fecha_salida > CURDATE()"),
            ("Donaciones recibidas", "SELECT COUNT(*) FROM Donacion"),
            ("Cuidados especiales activos",
             "SELECT COUNT(*) FROM Cuidados_Especiales WHERE fecha_fin IS NULL OR fecha_fin>=CURDATE()"),
            ("Lotes con existencia vigente",
             "SELECT COUNT(*) FROM Lote WHERE cantidad_actual>0 AND (fecha_vencimiento IS NULL OR fecha_vencimiento>=CURDATE())"),
            ("Movimientos registrados", "SELECT COUNT(*) FROM Movimiento"),
        ]
        kpis = []
        for t, sql in consultas:
            cur.execute(sql)
            kpis.append((t, num(cur.fetchone()[0], 0)))
        cur.execute("""SELECT e.nombre, COUNT(*) FROM Mascota m JOIN Especie e ON e.id_especie = m.id_especie
                       WHERE m.fecha_salida IS NULL OR m.fecha_salida > CURDATE() GROUP BY e.nombre ORDER BY 2 DESC""")
        especies = cur.fetchall()
        meses = []
        for ini, fin, et in K.meses_atras(6):
            cur.execute("SELECT COUNT(*) FROM Donacion WHERE fecha_recepcion BETWEEN %s AND %s", (ini, fin))
            meses.append((et, cur.fetchone()[0]))
        cur.execute("SHOW TABLES LIKE 'Gasto'")
        dinero = K.por_mes(cur, 6) if cur.fetchone() else None
        return dict(kpis=kpis, especies=especies, meses=meses, dinero=dinero)

    def bloques_resumen(self, d):
        graf = [lambda c, x, y, w, h: G.dona(c, x, y, w, h, [e for e, _n in d["especies"]], [n for _e, n in d["especies"]],
                                             texto_titulo="Mascotas en el albergue por especie",
                                             formato=lambda v: num(v, 0),
                                             centro=("Mascotas", str(sum(n for _e, n in d["especies"])))),
                lambda c, x, y, w, h: G.barras(c, x, y, w, h, [m[0] for m in d["meses"]],
                                               [("Donaciones", ROSA, [m[1] for m in d["meses"]])],
                                               "Donaciones recibidas por mes", formato=lambda v: num(v, 0))]
        b = [("kpis", d["kpis"][:3]), ("kpis", d["kpis"][3:]), ("graficas", graf, 575, 250)]
        if d["dinero"]:
            m = d["dinero"]
            b.append(("graficas", [
                lambda c, x, y, w, h: G.barras(c, x, y, w, h, [x_[0] for x_ in m],
                                               [("Ingresos", VERDE, [x_[1] + x_[2] for x_ in m]),
                                                ("Gastos", ROJO, [x_[3] for x_ in m])],
                                               "Ingresos y gastos por mes (Bs)", formato=lambda v: num(v, 0)),
                lambda c, x, y, w, h: G.lineas(c, x, y, w, h, [x_[0] for x_ in m],
                                               [("Ventas", NARANJA, [x_[1] for x_ in m])],
                                               "Ventas de accesorios por mes (Bs)", formato=lambda v: num(v, 0))],
                      575, 250))
        return b

    # ==================================================================
    # Carga rápida de los costos del plan contable
    # ==================================================================
    def cargar_costos_plan(self, al_terminar=None):
        cn = self.db()
        if not cn:
            return
        cur = cn.cursor()
        hechos = []
        try:
            for nombre, (a, v, h, det) in K.PLAN_ESPECIES.items():
                cur.execute("SELECT id_especie FROM Especie WHERE nombre=%s", (nombre,))
                f = cur.fetchone()
                if f is None:
                    cur.execute("INSERT INTO Especie(codigo, nombre) VALUES(%s,%s)",
                                (siguiente_codigo(cur, "Especie", "codigo", "ESP"), nombre))
                    ide = cur.lastrowid
                    hechos.append(f"Se creó la especie {nombre}.")
                else:
                    ide = f[0]
                cur.execute("SELECT COUNT(*) FROM Costo_Especie WHERE id_especie=%s", (ide,))
                if cur.fetchone()[0]:
                    hechos.append(f"{nombre}: ya tenía su costo diario (no se cambió).")
                    continue
                cur.execute("INSERT INTO Costo_Especie(codigo, id_especie, alimento_dia, veterinaria_dia, higiene_dia, "
                            "detalle) VALUES(%s,%s,%s,%s,%s,%s)",
                            (siguiente_codigo(cur, "Costo_Especie", "codigo", "CES"), ide, a, v, h, det))
                hechos.append(f"{nombre}: costo diario {bs(a + v + h)} registrado.")
            cn.commit()
        except Exception as e:
            cn.rollback()
            messagebox.showerror("Costo por especie", texto_error(e))
            return
        finally:
            cur.close()
            cn.close()
        messagebox.showinfo("Costo por especie", "\n".join(hechos))
        if al_terminar:
            al_terminar()
