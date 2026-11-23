import random
# lista=[]
# for i in range(100):
#     lista.append(random.randint(1,100))
# print(lista)
# for pasada in range(len(lista)-1):
#     for i in range(len(lista)-1-pasada):
#         if lista[i] > lista[i+1]:
#             aux=lista[i]
#             lista[i]=lista[i+1]
#             lista[i+1]=aux
# print(lista)

# lista=[]
# for pasada in range(100):
#     lista.append(random.randint(1,100))
# print(lista)
# for pasada in range(len(lista)-1):
#     for i in range(len(lista)-1,pasada,-1):
#         if lista[i-1]>lista[i]:
#             aux=lista[i]
#             lista[i]=lista[i-1]
#             lista[i-1]=aux
# print(lista)

dimension=4
matriz=[]
for fila in range(dimension):
    matriz.append([])
    for columna in range(dimension):
        matriz[fila].append(random.randint(1,100))
print(matriz)

datos=""
for fila in range(dimension):
    for columna in range(dimension):
        datos=datos+str(matriz[fila][columna]).rjust(5)
    datos=datos+"\n"

print(datos)


for columna in range(dimension):
    for pasada in range(dimension-1):
        for i in range(dimension-pasada-1):
            if matriz[i][columna]>matriz[i+1][columna]:
                aux=matriz[i][columna]
                matriz[i][columna]=matriz[i+1][columna]
                matriz[i+1][columna]=aux
print(matriz)
datos=""
for fila in range(dimension):
    for columna in range(dimension):
        datos=datos+str(matriz[fila][columna]).rjust(5)
    datos=datos+"\n"

print(datos)

for columna in range(dimension):
    for pasada in range(dimension-1):
        for i in range(dimension-1,pasada,-1):
            if matriz[i][columna]>matriz[i-1][columna]:
                aux=matriz[i][columna]
                matriz[i][columna]=matriz[i-1][columna]
                matriz[i-1][columna]=aux
print(matriz)

datos=""
for fila in range(dimension):
    for columna in range(dimension):
        datos=datos+str(matriz[fila][columna]).rjust(5)
    datos=datos+"\n"

print(datos)

nueva_matriz=[]
for fila in range(dimension):
    nueva_matriz.append([])
    for columna in range(dimension):
        nueva_matriz[fila].append(0)
        for nueva_columna in range(dimension):
            if matriz[fila][nueva_columna]%2==0 and nueva_columna!=columna:
                nueva_matriz[fila][columna]=nueva_matriz[fila][columna]+1
print(nueva_matriz)

datos=""
for fila in range(dimension):
    for columna in range(dimension):
        datos=datos+str(nueva_matriz[fila][columna]).rjust(5)
    datos=datos+"\n"

print(datos)