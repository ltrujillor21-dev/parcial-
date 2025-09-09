def analizar_texto(*args, **kwargs):
    vocales = 0
    palabras = 0

    # Recorremos los textos recibidos
    for texto in args:
        if kwargs.get("contar_vocales"):
            for letra in texto.lower():
                if letra in "aeiou":
                    vocales += 1
        if kwargs.get("contar_palabras"):
            palabras += len(texto.split())

    # Mostramos los resultados según lo que pidan
    if kwargs.get("contar_vocales"):
        print("Cantidad de vocales:", vocales)
    if kwargs.get("contar_palabras"):
        print("Cantidad de palabras:", palabras)


# Ejemplos de uso
analizar_texto("Hola mundo", "Python es genial", contar_vocales=True)
analizar_texto("Esto es una prueba", contar_palabras=True)
