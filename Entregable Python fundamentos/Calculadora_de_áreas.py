# Constante para pi
PI = 3.14159

# Función para calcular área de un triángulo
def area_triangulo(base, altura):
    area = (base * altura) / 2
    return area

# Función para calcular área de un círculo
def area_circulo(radio):
    area = PI * (radio ** 2)
    return area

# Programa principal con menú
while True:
    print("\n=== Cálculo de áreas ===")
    print("1. Calcular triángulo")
    print("2. Calcular círculo")
    print("3. Salir")

    opcion = input("Elige una opción (1-3): ")
    opcion = int(opcion)

    if opcion == 1:
        # Pedir datos del triángulo
        base = input("Ingresa la base del triángulo: ")
        altura = input("Ingresa la altura del triángulo: ")

        base = float(base)
        altura = float(altura)

        area = area_triangulo(base, altura)
        print("El área del triángulo es:", area)

    elif opcion == 2:
        # Pedir dato del círculo
        radio = input("Ingresa el radio del círculo: ")
        radio = float(radio)

        area = area_circulo(radio)
        print("El área del círculo es:", area)

    elif opcion == 3:
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida, intenta nuevamente.")
