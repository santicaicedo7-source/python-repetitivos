cant_e = int(input("Ingrese la cantidad de estudiantes: "))
apro = 0
repro = 0
cont_e = 0
suma = 0.0

while cont_e < cant_e:
    nota = float(input("Ingrese la nota: "))
    if nota >= 3.0:
        apro += 1
    else:
        repro += 1
    suma += nota
    cont_e += 1

promedio = suma / cant_e if cant_e > 0 else 0.0
print("aprobados", apro)
print("reprobados", repro)
print("promedio", promedio)