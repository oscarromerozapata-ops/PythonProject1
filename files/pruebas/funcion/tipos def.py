# En una fucnión, así se le pone un parametro con valor por defecto: var3="Valor por defecto"
def funcionA(var1, var2, var3="Valor por defecto"):
    print("Var1: {}\nVar2: {}\nVar3: {}\n".format(var1, var2, var3))

funcionA("Valor1", "Valor2", "Valor3")
# Var1: Valor1
# Var2: Valor2
# Var3: Valor3

# Si no ponemos algo para var3, como tiene un valor por defecto, imprimirá ese valor por defecto
funcionA("Valor1", "Valor2")
# Var1: Valor1
# Var2: Valor2
# Var3: Valor por defecto


# def funcion(parametro_fijo, *parametros_arbitrarios):
# Los parametros arbitrarios siempre atrás de los fijos

# Parametro en forma de Tupla: *var2
def funcionB(var1, *var2):
    print("Var1: {}\nVar2: {}".format(var1, var2))
    print(type(var2))   # var2 es un Tupla

funcionB("Valor1")
# Var1: Valor1
# Var2: ()
# <class 'tuple'>

funcionB("Valor1", "Valor2")
# Var1: Valor1
# Var2: ('Valor2',)
# <class 'tuple'>

funcionB("Valor1", "Valor2", "Valor3", "Valor4")
# Var1: Valor1
# Var2: ('Valor2', 'Valor3', 'Valor4')
# <class 'tuple'>


def funcion_media(*numeros):
    suma = 0
    for i in range(len(numeros)):
        suma += numeros[i]
    resultado = suma / len(numeros)
    return resultado

print(funcion_media(1, 2, 3, 4))
# 2.5


# Parametro en forma de Diccionario: **var2
def funcionC(var1, **var2):
    print("Var1: {}\nVar2: {}".format(var1, var2))
    print(type(var2))   # Var2 es un Diccionario

funcionC("Valor1")
# Var1: Valor1
# Var2: {}
# <class 'dict'>

funcionC("Valor1", clave1="valor1", clave2="valor2")
# Var1: Valor1
# Var2: {'clave1': 'valor1', 'clave2': 'valor2'}
# <class 'dict'>