print("Bienvenido al metoro de melipilla")
print("Tipo de usuario: Estudiante,Adulto Mayor")
Usuario = input("Ingrese el tipo de usuario")

Horario = input("Ingrese el tipo de viaje (normal o punta): ")
#Inicio de tarifa 
tarifa=0
if Usuario=="estudiante":

    if Horario == "normal":
        tarifa=490
    else:
        tarifa=590
elif Usuario=="adulto":
    if Horario=="normal":
        tarifa=790
    else:
        tarifa=890
elif Usuario=="adulto mayor":
    if Horario=="normal":
        tarifa=390
    else:
        tarfia=490
else:
    print("Ingrese un Usuario correcto")

print(f"La tarifa a pagar sera: ${tarifa}")
print("Gracias por viajar con nosotros")
