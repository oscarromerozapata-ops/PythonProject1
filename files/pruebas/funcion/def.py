"""def funcion():
    print("Hola")

def funcion2():
    a=5
    print("funcion con retorno")
    return a



def suma(var1,var2):
    resultado=var1+var2
    return resultado

var1=100
var2=100
def funcionX():
    var1 = 1
    var2 = 1

funcionX()
print(var1,var2)

matriz=[[1,2],[3,4],[5,6]]
print(matriz)
def funcionmatriz(matriz):
    datos=""
    for fila in range(len(matriz)):
        for columna in range(len(matriz[0])):
            datos=datos+str(matriz[fila][columna]).ljust(5)
        datos=datos+"\n"
    print(datos)

funcionmatriz(matriz)
"""
menu00=("Create user","Modify User","Show User","Find User","ListUsers","Exit")
def menu(tupla):
    try:
        if not type(tupla)==tuple:
            raise TypeError("Es necesario llamar a la funcion con una tupla")
    except TypeError as e:
        print(e)
        input("Enter to continue")
    datos=""
    for i in range(len(tupla)):
        datos=datos+str(i+1)+")"+tupla[i]+"\n"
    while True:
        try:
            print(datos)
            opc=int(input("Opción:\n"))
            if not int(opc)in range(1,len(tupla)+1):
                raise ZeroDivisionError("Opcion fuera de rango")
        except ValueError as e:
            print(e)
            print("opcion no numerica")
            input("Enter to continue")
        except ZeroDivisionError as e:
            print(e)
            input("Enter to continue")
retorno=menu(1)
print(retorno)