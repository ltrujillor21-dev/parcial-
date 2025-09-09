def calcular_descuento(precio, descuento=10):
    return precio - (precio * descuento / 100)

# Pedir tres precios
precio1 = int(input("Digite el primer precio: "))
precio2 = int(input("Digite el segundo precio: "))
precio3 = int(input("Digite el tercer precio: "))

# Calcular cada precio con descuento
final1 = calcular_descuento(precio1)
final2 = calcular_descuento(precio2)
final3 = calcular_descuento(precio3)

# Sumar todo
total = final1 + final2 + final3

print("El total a pagar es:", total)
