# Programa para calcular el promedio de 3 notas
# y decir si aprueba, va a examen o reprueba

# Pedir las 3 notas al usuario
nota1 = input("Ingresa la primera nota: ")
nota2 = input("Ingresa la segunda nota: ")
nota3 = input("Ingresa la tercera nota: ")

# Convertir las notas de texto a número (float)
nota1 = float(nota1)
nota2 = float(nota2)
nota3 = float(nota3)

# Calcular el promedio
promedio = (nota1 + nota2 + nota3) / 3

# Mostrar el promedio
print("El promedio es:", promedio)

# Decidir según el promedio, SIN usar and
if promedio >= 50:
    print("¡Aprobado!")
elif promedio >= 40:
    # Aquí entra todo lo que es 4.0, 4.1, ..., 5.0
    print("Va a examen")
else:
    print("Reprobado")