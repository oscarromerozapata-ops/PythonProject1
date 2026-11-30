def funcion():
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

menu00=("Create user","Modify User","Show User","Find User","ListUsers","Exit")
def menu(tupla):
    datos=""
    for i in range(len(tupla)):
        datos=datos+str(i+1)+")"+tupla[i]+"\n"
    while True:
        print(datos)
        opc=input("Opción:\n")

        if not opc.isdigit():
            print("opcion no numerica")
            input("Enter to continue")
        elif not int(opc)in range(1,len(tupla)+1):
            print("opcion no valida")
            input("Enter to continue")
        else:
            opc=int(opc)
            return opc
retorno=menu(menu00)
print(retorno)