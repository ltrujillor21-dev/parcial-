# Pedir dos números y dividirlos, controlando errores

try:
    # Entrada de datos
    a = int(input("Escriba un número entero: "))
    b = int(input("Escriba otro número entero: "))

    # Operación de división
    division = a / b

    # Mostrar el resultado
    print("La división es:", division)

# Si escriben letras u otra cosa que no sea número
except ValueError:
    print("Error: Debe ingresar números enteros")

# Si el segundo número es cero
except ZeroDivisionError:
    print("Error: No se puede dividir entre cero")
