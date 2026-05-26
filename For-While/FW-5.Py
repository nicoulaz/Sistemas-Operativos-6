num = int(input("Poné un número entero: "))
es_primo = True

if num <= 1:
    es_primo = False
else:
    for i in range(2, num):
        if num % i == 0:
            es_primo = False
            break

if es_primo:
    print("El número", num, "es primo")
else:
    print("El número", num, "no es primo")