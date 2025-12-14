password_real = "python123"
password_usuario = ""

while password_usuario != password_real:
    password_usuario = input("contraseña: ")

    if password_usuario != password_real:
        print("Incorrecta")

print("Contraseña correcta")