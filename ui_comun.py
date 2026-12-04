"""Colores, botones y piezas de la interfaz que comparten todas las pantallas."""
import os
import sys
import subprocess
import tkinter as tk
from datetime import datetime
from tkinter import filedialog, messagebox

CARPETA = os.path.dirname(os.path.abspath(__file__))
CARPETA_REPORTES = os.path.join(CARPETA, "Reportes")
FUENTE = "Segoe UI"
FUENTE_EMOJI = "Segoe UI Emoji"

# ----------------------------------------------------------------------
# Colores (combinan con el logo: fondo negro, líneas blancas)
# ----------------------------------------------------------------------
NEGRO = "#000000"
FONDO = "#FFF8EE"
BLANCO = "#FFFFFF"
NARANJA = "#F2994A"
VERDE = "#23874B"
AZUL = "#2563C9"
CELESTE = "#3B9BD9"
ROSA = "#E0608A"
ROJO = "#C93B3B"
GRIS = "#6B7280"
TEXTO = "#222222"
BORDE = "#E5D9C8"
AYUDA_BG = "#FFF1CC"
MORADO = "#7C4DC4"


def mezclar(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * t) for x, y in zip(a, b))


def boton(parent, texto, comando, bg=VERDE, fg=BLANCO, padx=16, pady=8, size=10):
    b = tk.Button(parent, text=texto, command=comando, bg=bg, fg=fg,
                  activebackground=mezclar(bg, NEGRO, .18), activeforeground=fg,
                  relief="flat", bd=0, cursor="hand2", padx=padx, pady=pady,
                  font=(FUENTE, size, "bold"), disabledforeground="#DDDDDD")
    b.bind("<Enter>", lambda e: b["state"] == "normal" and b.configure(bg=mezclar(bg, NEGRO, .12)))
    b.bind("<Leave>", lambda e: b["state"] == "normal" and b.configure(bg=bg))
    return b


class Accion(tk.Frame):
    """Botón grande con icono, título y una línea que explica para qué sirve."""

    def __init__(self, parent, icono, titulo, descripcion, comando, color):
        super().__init__(parent, bg=BLANCO, cursor="hand2",
                         highlightbackground=BORDE, highlightthickness=1)
        self.comando = comando
        self.tinte = mezclar(color, BLANCO, .82)
        self.normal = BLANCO
        tk.Label(self, text=icono, bg=BLANCO, fg=color,
                 font=(FUENTE_EMOJI, 16), width=2).pack(side="left", padx=(6, 0), pady=8)
        caja = tk.Frame(self, bg=BLANCO)
        caja.pack(side="left", fill="x", expand=True, padx=(2, 8), pady=5)
        tk.Label(caja, text=titulo, bg=BLANCO, fg=NEGRO, anchor="w", justify="left",
                 wraplength=185, font=(FUENTE, 10, "bold")).pack(fill="x")
        tk.Label(caja, text=descripcion, bg=BLANCO, fg=GRIS, anchor="w", justify="left",
                 wraplength=185, font=(FUENTE, 8)).pack(fill="x")
        for w in self.winfo_children():
            self._enlazar(w)

    def _enlazar(self, w):
        w.bind("<Button-1>", lambda e: self.comando())
        w.bind("<Enter>", lambda e: self._fondo(self.tinte))
        w.bind("<Leave>", lambda e: self._fondo(self.normal))
        for h in w.winfo_children():
            self._enlazar(h)

    def _fondo(self, color):
        self.configure(bg=color)
        for w in self._todos(self):
            try:
                w.configure(bg=color)
            except tk.TclError:
                pass

    def _todos(self, w):
        for h in w.winfo_children():
            yield h
            yield from self._todos(h)


class AreaDesplazable(tk.Frame):
    """Marco con barra de desplazamiento vertical (pantallas con varias gráficas).
    Lo de adentro se coloca en .interior"""

    def __init__(self, padre, bg=FONDO):
        super().__init__(padre, bg=bg)
        self.lienzo = tk.Canvas(self, bg=bg, highlightthickness=0)
        barra = tk.Scrollbar(self, orient="vertical", command=self.lienzo.yview)
        self.lienzo.configure(yscrollcommand=barra.set)
        barra.pack(side="right", fill="y")
        self.lienzo.pack(side="left", fill="both", expand=True)
        self.interior = tk.Frame(self.lienzo, bg=bg)
        ventana = self.lienzo.create_window(0, 0, window=self.interior, anchor="nw")
        self.interior.bind("<Configure>", lambda e: self.lienzo.configure(scrollregion=self.lienzo.bbox("all")))
        self.lienzo.bind("<Configure>", lambda e: self.lienzo.itemconfigure(ventana, width=e.width))
        # la rueda del ratón mueve esta área solo mientras el puntero está encima
        self.bind("<Enter>", self._activar)
        self.bind("<Leave>", self._desactivar)

    def _activar(self, _e=None):
        self.bind_all("<MouseWheel>", lambda e: self._mover(-1 if e.delta > 0 else 1))
        self.bind_all("<Button-4>", lambda e: self._mover(-1))
        self.bind_all("<Button-5>", lambda e: self._mover(1))

    def _desactivar(self, _e=None):
        for ev in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            self.unbind_all(ev)

    def _mover(self, n):
        try:
            self.lienzo.yview_scroll(n, "units")
        except tk.TclError:
            pass


# ----------------------------------------------------------------------
# Guardar reportes (PDF y Excel / CSV)
# ----------------------------------------------------------------------
def abrir_archivo(ruta):
    """Abre el archivo con el programa predeterminado (desde ahí se imprime)."""
    try:
        if sys.platform.startswith("win"):
            os.startfile(ruta)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", ruta])
        else:
            subprocess.Popen(["xdg-open", ruta])
    except Exception as e:
        messagebox.showwarning("Abrir", f"El archivo se guardó en:\n{ruta}\n\nNo se pudo abrir solo: {e}")


def nombre_archivo(texto):
    limpio = "".join(ch if ch.isalnum() or ch in " _-" else " " for ch in texto)
    return "_".join(limpio.split())[:60] or "Reporte"


def pedir_ruta(nombre, tipo, padre=None):
    """tipo: 'pdf' o 'excel'. Devuelve la ruta elegida o None."""
    os.makedirs(CARPETA_REPORTES, exist_ok=True)
    base = f"{nombre_archivo(nombre)}_{datetime.now():%Y-%m-%d_%H%M}"
    if tipo == "pdf":
        return filedialog.asksaveasfilename(parent=padre, title="Guardar reporte en PDF", initialdir=CARPETA_REPORTES,
                                            initialfile=base + ".pdf", defaultextension=".pdf",
                                            filetypes=[("Documento PDF", "*.pdf")]) or None
    return filedialog.asksaveasfilename(parent=padre, title="Guardar reporte en Excel o CSV",
                                        initialdir=CARPETA_REPORTES, initialfile=base + ".xlsx",
                                        defaultextension=".xlsx",
                                        filetypes=[("Libro de Excel", "*.xlsx"), ("CSV (valores separados)", "*.csv")]) or None


def guardar_archivo(crear, nombre, tipo, padre=None):
    """crear(ruta) escribe el archivo. Pide dónde guardarlo y ofrece abrirlo."""
    ruta = pedir_ruta(nombre, tipo, padre)
    if not ruta:
        return None
    try:
        crear(ruta)
    except PermissionError:
        messagebox.showerror("Reporte", "No se pudo guardar: el archivo está abierto en otro programa.\n"
                                        "Ciérralo o elige otro nombre.", parent=padre)
        return None
    except ModuleNotFoundError as e:
        messagebox.showerror("Reporte", f"Falta instalar una librería ({e.name}).\n"
                                        "Ejecuta:  py -m pip install -r requirements.txt", parent=padre)
        return None
    except Exception as e:
        messagebox.showerror("Reporte", f"No se pudo crear el archivo:\n{e}", parent=padre)
        return None
    texto = "imprimirlo" if tipo == "pdf" else "revisarlo"
    if messagebox.askyesno("Reporte", f"Reporte guardado en:\n{ruta}\n\n¿Abrirlo ahora para {texto}?", parent=padre):
        abrir_archivo(ruta)
    return ruta
