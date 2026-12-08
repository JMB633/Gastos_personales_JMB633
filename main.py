from movimiento import Movimiento
from gestor import GestorFinanzas

def menu():
    gestor = GestorFinanzas()

    while True:
        print("\n1. Cargar Ingreso | 2. Cargar Gasto | 3. Ver por Categoría | 4. Resumen del Mes | 5. Salir")
        opcion = input("Elegí una opción: ")

        if opcion in ["1", "2"]:
            tipo = "ingreso" if opcion == "1" else "gasto"
            fecha = input("Fecha (AAAA-MM-DD): ")
            nombre = input("Nombre: ")
            categoria = input("Categoría: ") if tipo == "gasto" else "Ingresos"
            moneda = input("Moneda (ARS / USD): ").upper().strip()
            if moneda not in ["ARS", "USD"]:
                print("Error: Moneda inválida. Tenés que escribir ARS o USD.")
                continue

            
            try:
                entrada_monto = input("Monto: ").replace("$", "").replace(".", "").replace(",", ".").strip()
                monto = float(entrada_monto)
                if monto <= 0:
                    print("Error: El monto debe ser mayor a 0.")
                    continue
                nuevo = Movimiento(tipo, fecha, nombre, categoria, monto, moneda)
                gestor.agregar(nuevo)
                print("¡Guardado con éxito!")
            except ValueError:
                print("Error: Tenés que ingresar un número válido.")

        elif opcion == "3":
            categorias = gestor.agrupar_por_categoria()
            print("\n--- GASTOS POR CATEGORÍA ---")
            for cat, total in categorias.items():
                print(f"- {cat}: ${total}")

        elif opcion == "4":
            mes = input("Ingresá el mes (AAAA-MM): ")
            ingresos, gastos, balance = gestor.resumen_mes(mes)
            print(f"\n--- RESUMEN {mes} ---")
            print(f"Total Ingresos: ${ingresos} | Total Gastos: ${gastos} | Balance: ${balance}")

        elif opcion == "5":
            print("¡Hasta luego!")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()