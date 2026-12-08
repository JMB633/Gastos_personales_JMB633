import json
import pandas as pd
from movimiento import Movimiento  # <--- Importamos la Clase 1

class GestorFinanzas:
    def __init__(self, archivo="finanzas.json"):
        self.archivo = archivo
        self.movimientos = []
        self.cargar_datos()

    def agregar(self, movimiento):
        self.movimientos.append(movimiento)
        self.guardar_datos()

    def guardar_datos(self):
        datos = [m.a_diccionario() for m in self.movimientos]
        with open(self.archivo, "w", encoding="utf-8") as f:
            json.dump(datos, f, indent=4)

            # Convierte a Excel con Tabla Dinámica
        df = pd.DataFrame(datos)
        tabla = df.pivot_table(index="categoria", columns=["tipo", "moneda"], values="monto", aggfunc="sum", fill_value=0)
        with pd.ExcelWriter("finanzas.xlsx") as writer:
            df.to_excel(writer, sheet_name="Datos", index=False)
            tabla.to_excel(writer, sheet_name="Tabla_Dinamica")


    def cargar_datos(self):
        try:
            with open(self.archivo, "r", encoding="utf-8") as f:
                datos = json.load(f)
                self.movimientos = [Movimiento(**d) for d in datos]
        except FileNotFoundError:
            self.movimientos = []

    def resumen_mes(self, mes_anio):
        ingresos = sum(m.monto for m in self.movimientos if m.tipo == "ingreso" and m.fecha.startswith(mes_anio))
        gastos = sum(m.monto for m in self.movimientos if m.tipo == "gasto" and m.fecha.startswith(mes_anio))
        return ingresos, gastos, (ingresos - gastos)

    def agrupar_por_categoria(self):
        categorias = {}
        for m in self.movimientos:
            if m.tipo == "gasto":
                categorias[m.categoria] = categorias.get(m.categoria, 0) + m.monto
        return categorias