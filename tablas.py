while True:
    cantidad_numeros = int(input("Ingrese la cantidad de números: "))
    if cantidad_numeros >= 0:
        break

for num in range(1, cantidad_numeros + 1):
    print(num, num * num, num + num * num)