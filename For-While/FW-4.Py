import random

numero_secreto = random.randint(1, 10)
intentos = 3
acerto = False

print("Tenés 3 intentos para adivinar el número del 1 al 10")

while intentos > 0 and not acerto:
    numero_usuario = int(input("¿Qué número decís?: "))
    if numero_usuario == numero_secreto:
        acerto = True
    else:
        intentos = intentos - 1
        if intentos > 0:
            print("No pegaste, te quedan", intentos, "intentos")

if acerto:
    print("¡Buenísimo, adivinaste!")
else:
    print("Te quedaste sin intentos. El número era el", numero_secreto)