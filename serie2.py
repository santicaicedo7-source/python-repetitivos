cantidad_terminos = int(input("Ingrese la cantidad de términos a generar: "))
termino = 0
contador_numeros = 0

print(termino)

while True:
    termino += 2
    contador_numeros += 1
    if contador_numeros < cantidad_terminos - 1:
        break

print(termino)