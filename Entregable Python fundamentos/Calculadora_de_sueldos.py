# Cálculo de sueldo líquido con impuestos y bono
# usando un ciclo for para N empleados

print("=== Cálculo de sueldos ===")

# Preguntar cuántos empleados se van a procesar
cantidad = input("¿Cuántos empleados vas a ingresar?: ")
cantidad = int(cantidad)

for i in range(1, cantidad +1):
    print("\nEmpleado número", i)

    sueldo = input("Ingresa el sueldo bruto del empleado: ")
    sueldo_bruto = float(sueldo)

    # Calcular descuento de impuestos (21,5%)
    descuento = sueldo_bruto * 0.215
    sueldo_con_descuento = sueldo_bruto - descuento

    # Calcular bono según el rango de sueldo bruto
    if sueldo_bruto < 600000:
        bono = 20000
    elif sueldo_bruto <= 900000:
        bono = 25000
    else:
        bono = 30000

    # Sueldo líquido
    sueldo_liquido = sueldo_con_descuento + bono

    # Mostrar resultados
    print("Sueldo bruto:        ", sueldo_bruto)
    print("Descuento impuestos:", descuento)
    print("Bono:               ", bono)
    print("Sueldo líquido:     ", sueldo_liquido)
