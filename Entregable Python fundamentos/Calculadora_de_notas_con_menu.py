# Programa para gestionar notas y calcular promedio

# Lista para guardar las notas
notas = []

def mostrar_menu():
    print("\n=== Menú de Notas ===")
    print("1. Agregar nota")
    print("2. Quitar nota")
    print("3. Mostrar notas")
    print("4. Mostrar promedio")
    print("5. Terminar")

while True:
    mostrar_menu()
    opcion = input("Elige una opción (1-5): ")
    opcion = int(opcion)

    if opcion == 1:
        # Agregar nota
        nota = input("Ingresa la nota a agregar: ")
        nota = float(nota)
        notas.append(nota)
        print("Nota agregada.")

    elif opcion == 2:
        # Quitar nota
        if len(notas) == 0:
            print("No hay notas para quitar.")
        else:
            print("Notas actuales:", notas)
            nota = input("Ingresa la nota que quieres quitar: ")
            nota = float(nota)

            if nota in notas:
                notas.remove(nota)  # elimina la primera coincidencia
                print("Nota quitada.")
            else:
                print("Esa nota no está en la lista.")

    elif opcion == 3:
        # Mostrar notas
        if len(notas) == 0:
            print("No hay notas ingresadas.")
        else:
            print("Notas actuales:", notas)

    elif opcion == 4:
        # Mostrar promedio
        if len(notas) == 0:
            print("No hay notas para calcular el promedio.")
        else:
            suma = sum(notas)
            promedio = suma / len(notas)
            print("El promedio de las notas es:", promedio)

    elif opcion == 5:
        print("Terminando el programa...")
        break

    else:
        print("Opción no válida, intenta nuevamente.")
