class Movimiento:
    def __init__(self, tipo, fecha, nombre, categoria, monto, moneda):
        self.tipo = tipo
        self.fecha = fecha
        self.nombre = nombre
        self.categoria = categoria
        self.monto = monto
        self.moneda = moneda  # "ARS" o "USD"

    def a_diccionario(self):
        return {
            "tipo": self.tipo,
            "fecha": self.fecha,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "monto": self.monto,
            "moneda": self.moneda
        }