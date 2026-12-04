cantidad_terminos = int(input("Ingrese la cantidad de términos a generar: "))
contador_numeros = 0
termino = 0

while contador_numeros < cantidad_terminos - 1:
    print(f"{termino}, ", end="")
    termino += 2
    contador_numeros += 1

print("termino")