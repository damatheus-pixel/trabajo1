print("Bienvenido al cine")
Usuario=input(":Ingrese el nombre de usuario:")
Clave = int(input("Ingrese la contraseña: "))
Publico = input("Indique el tipo de publico (normal, estudiante o adulto mayor")
sala= input("Ingrese el tipo de sala (normal, 3D, 4DX): ")
tarifa=0
subtotal=0
total=0
if Publico == "normal":
    if sala == "normal":
        tarifa=5600
    elif sala == "3D":
        tarifa=7800
    else:
        tarifa=12000
elif Publico == "Estudiante":
    if sala == "normal":
        tarifa=3400
    elif sala == "3D":
        tarifa=4800
    else:
        tarifa=7000
elif Publico == "adulto mayor":
    if sala == "normal":
        tarifa=2500
    elif sala == "3D":
        tarifa=3500
    else:
        tarifa=4800
else:
    print ("Ingrese un publico correcto")

print(f"la tarifa a pagar es de: ${tarifa}")
cantidad = int(input)




