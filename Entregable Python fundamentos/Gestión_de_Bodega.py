# Programa de gestión de inventario de bodega
# Cada artículo: [codigo, nombre, stock, unidad]

inventario = []

def mostrar_menu():
    print("\n=== Menú de Inventario ===")
    print("1. Agregar artículo")
    print("2. Eliminar artículo")
    print("3. Buscar artículo por código")
    print("4. Modificar stock")
    print("5. Mostrar todos los artículos")
    print("6. Salir")

while True:
    mostrar_menu()
    opcion = input("Elige una opción (1-6): ")
    opcion = int(opcion)

    if opcion == 1:
        # Agregar artículo
        print("\n--- Agregar artículo ---")
        codigo = input("Código interno (numérico): ")
        codigo = int(codigo)
        nombre = input("Nombre del artículo: ")
        stock = input("Cantidad en stock: ")
        stock = int(stock)
        unidad = input("Unidad / departamento: ")

        articulo = [codigo, nombre, stock, unidad]
        inventario.append(articulo)
        print("Artículo agregado correctamente.")

    elif opcion == 2:
        # Eliminar artículo
        print("\n--- Eliminar artículo ---")
        codigo = input("Ingresa el código del artículo a eliminar: ")
        codigo = int(codigo)

        encontrado = False
        for art in inventario:
            if art[0] == codigo:
                inventario.remove(art)
                encontrado = True
                print("Artículo eliminado.")
                break

        if not encontrado:
            print("No se encontró un artículo con ese código.")

    elif opcion == 3:
        # Buscar artículo
        print("\n--- Buscar artículo ---")
        codigo = input("Ingresa el código a buscar: ")
        codigo = int(codigo)

        encontrado = False
        for art in inventario:
            if art[0] == codigo:
                print("Código:", art[0])
                print("Nombre:", art[1])
                print("Stock:", art[2])
                print("Unidad/Depto:", art[3])
                encontrado = True
                break

        if not encontrado:
            print("No se encontró un artículo con ese código.")

    elif opcion == 4:
        # Modificar stock
        print("\n--- Modificar stock ---")
        codigo = input("Ingresa el código del artículo: ")
        codigo = int(codigo)

        encontrado = False
        for art in inventario:
            if art[0] == codigo:
                print("Artículo encontrado:", art[1], "- Stock actual:", art[2])
                nuevo_stock = input("Ingresa el nuevo stock: ")
                nuevo_stock = int(nuevo_stock)
                art[2] = nuevo_stock
                print("Stock actualizado.")
                encontrado = True
                break

        if not encontrado:
            print("No se encontró un artículo con ese código.")

    elif opcion == 5:
        # Mostrar todos los artículos
        print("\n--- Listado de artículos ---")
        if len(inventario) == 0:
            print("No hay artículos en el inventario.")
        else:
            for art in inventario:
                print("----------------------------")
                print("Código:", art[0])
                print("Nombre:", art[1])
                print("Stock:", art[2])
                print("Unidad/Depto:", art[3])
            print("----------------------------")

    elif opcion == 6:
        print("Saliendo del programa...")
        break

    else:
        print("Opción no válida, intenta nuevamente.")
