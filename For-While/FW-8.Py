tiene_par = False

for i in range(5):
    num = int(input("Poné un número: "))
    if num % 2 == 0:
        tiene_par = True

if tiene_par:
    print("Al menos uno de los números que pusiste es par")
else:
    print("Ninguno de los números es par")