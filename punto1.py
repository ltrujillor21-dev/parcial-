# Pedir número al usuario
numero = int(input("Ingrese un número entero positivo: "))

# Función para comprobar si es primo
def es_primo(valor):
    if valor < 2:
        return False
    divisor = 2
    # Revisar divisores
    while divisor < valor:
        if valor % divisor == 0:
            return False
        divisor += 1
    return True

# Contador de primos
conteo = 0

# Recorrer números hasta el límite
for candidato in range(2, numero + 1):
    if es_primo(candidato):
        # Mostrar los primos
        print(candidato)
        conteo += 1

# Imprimir total de primos
print("Cantidad de primos encontrados:", conteo)
