usuario_guardado = "admin"
contrasena_guardada = "123456"

usuario = input("Ingrese su nombre de usuario: ")

if usuario == usuario_guardado:

    intentos = 0
    max_intentos = 3

while intentos < max_intentos:

    contrasena = input("Ingrese su contraseña: ")

    if contrasena == contrasena_guardada:
        print("Acceso concedido")
        break

    else:
        intentos += 1
        restantes = max_intentos - intentos

        if restantes > 0:
            print(f"Contraseña incorrecta. Intentos restantes: {restantes}")
        else:
            print("Cuenta bloqueada")

else:
    print("Usuario no encontrado")