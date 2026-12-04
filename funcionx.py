def funcion_x(x):
    return (x - 3) + (x - 2) - 5


while True:
    valorx = int(input("Ingrese el máximo valor para x: "))
    if valorx >= 0:
        break

for x in range(0, valorx + 1, 2):
    resultado = funcion_x(x)
    print(f"Para x = {x}, f(x) = {resultado}")