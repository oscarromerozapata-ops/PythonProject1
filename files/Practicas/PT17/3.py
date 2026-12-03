salir=False
agenda={}
while not salir:
    nombre = input("Ingrese el nombre: ")
    if nombre=="*":
        salir=True
    elif not nombre in agenda:
        agenda[nombre]=input("Ingrese el numero: ")
        print(agenda)
    else:
        print(agenda[nombre])



