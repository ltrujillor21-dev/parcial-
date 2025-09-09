# Listas
estudiantes = []
notas = []

# Entrada de datos
while True:
    nombre = input("Nombre (fin para salir): ")
    if nombre.lower() == "fin":
        break
    if not nombre.isalpha():  # si todos los caracteres de una cadena de texto son letras del alfabeto
        print("Error: el nombre solo debe tener letras")
        continue
    try:
        nota = float(input("Nota: "))
    except ValueError:
        print("Error: la nota debe ser un número")
        continue
    estudiantes.append(nombre)
    notas.append(nota)

# Promedio
suma = 0
for n in notas:
    suma += n
promedio = suma / len(notas)

# Mejor y peor
mejor = 0
peor = 0
for i in range(1, len(notas)):
    if notas[i] > notas[mejor]:
        mejor = i
    if notas[i] < notas[peor]:
        peor = i

# Reporte
print("\n--- REPORTE ---")
print("Total:", len(estudiantes))
print("Promedio:", promedio)
print("Mejor:", estudiantes[mejor], notas[mejor])
print("Peor:", estudiantes[peor], notas[peor])

# Extra: ordenar
print("\nOrdenados por nota:")
pares = list(zip(notas, estudiantes))
pares.sort()
for n, e in pares:
    print(e, n)
