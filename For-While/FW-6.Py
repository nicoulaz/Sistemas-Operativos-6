clave_correcta = "1234"
intentos = 3
bloqueado = False

while intentos > 0:
    clave_ingresada = input("Poné tu contraseña: ")
    if clave_ingresada == clave_correcta:
        print("Acceso concedido")
        break
    else:
        intentos = intentos - 1
        if intentos > 0:
            print("Clave incorrecta, te quedan", intentos, "intentos")
        else:
            print("Acceso bloqueado")