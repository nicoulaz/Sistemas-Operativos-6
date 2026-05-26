menores_cero = 0
mayores_treinta = 0

temp = float(input("Cargá una temperatura (con -100 terminás): "))

while temp != -100:
    if temp < 0:
        menores_cero = menores_cero + 1
    elif temp >= 30:
        mayores_treinta = mayores_treinta + 1
    temp = float(input("Cargá otra temperatura (con -100 terminás): "))

print("Temperaturas menores a 0:", menores_cero)
print("Temperaturas mayores o iguales a 30:", mayores_treinta)