from clases.avanzadas import Operaciones

class Main:
    @staticmethod
    def ejecutar():
        try:
            base = float(input("Introduce el primer número (base): "))
            exponente = float(input("Introduce el segundo número (exponente): "))

            operaciones = Operaciones(base, exponente)

            print("\nElige la operación que deseas realizar:")
            print("1. Potencia")
            print("2. Raíz")
            opcion = input("Escribe 1 o 2: ")

            print("\nResultado:")
            if opcion == "1":
                print(f"{base} elevado a la {exponente} = {operaciones.potencia()}")
            elif opcion == "2":
                print(f"Raíz {exponente}-ésima de {base} = {operaciones.raiz()}")
            else:
                print("Opción no válida. Por favor elige 1 o 2.")

        except ValueError:
            print("Error: Debes ingresar valores numéricos válidos.")

# Ejecutar el programa
if __name__ == "__main__":
    Main.ejecutar()