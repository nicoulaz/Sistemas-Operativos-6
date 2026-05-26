ninos = 0
adolescentes = 0
adultos = 0

edad = int(input("Poné una edad (con 0 terminás): "))

while edad != 0:
    if edad < 13:
        ninos = ninos + 1
    elif edad >= 13 and edad <= 17:
        adolescentes = adolescentes + 1
    else:
        adultos = adultos + 1
    edad = int(input("Pasame otra edad (con 0 terminás): "))

print("Cantidad de niños:", ninos)
print("Cantidad de adolescentes:", adolescentes)
print("Cantidad de adultos:", adultos)