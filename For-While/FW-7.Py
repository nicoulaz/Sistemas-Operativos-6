suma_pos = 0
cant_pos = 0
suma_neg = 0
cant_neg = 0

for i in range(10):
    num = float(input("Pasame un número: "))
    if num > 0:
        suma_pos = suma_pos + num
        cant_pos = cant_pos + 1
    elif num < 0:
        suma_neg = suma_neg + num
        cant_neg = cant_neg + 1

if cant_pos > 0:
    print("Promedio de los positivos:", suma_pos / cant_pos)
else:
    print("No pusiste números positivos")

if cant_neg > 0:
    print("Promedio de los negativos:", suma_neg / cant_neg)
else:
    print("No pusiste números negativos")