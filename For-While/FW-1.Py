suma = 0

for i in range(5):
    nota = float(input("Pasame una nota: "))
    suma = suma + nota

promedio = suma / 5
print("El promedio final es:", promedio)

if promedio > 7:
    print("El promedio superó el 7")