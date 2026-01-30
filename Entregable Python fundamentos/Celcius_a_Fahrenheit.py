# Conversor de grados Celsius a Fahrenheit

# Pedir la temperatura en Celsius al usuario
celsius = input("Ingresa la temperatura en grados Celsius: ")

# Convertir el texto a número (float)
celsius = float(celsius)

# Aplicar la fórmula F = (C * 9/5) + 32
fahrenheit = (celsius * 9/5) + 32

# Mostrar el resultado
print("La temperatura en Fahrenheit es:", fahrenheit)