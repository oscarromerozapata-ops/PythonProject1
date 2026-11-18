import random

matriz=[]
dimension=3
for fila in range(dimension):
    matriz.append([])
    for columna in range(dimension):
        matriz[fila].append(random.randint(0, 1))


datos=""
for fila in range(dimension):
    for columna in range(dimension):
        datos =datos+ str(matriz[fila][columna]).rjust(5)
    datos=datos+"\n"
print(datos)

#sumar filas
nueva_matriz=[]
for nueva_fila in range(len(matriz)):
    nueva_matriz.append([])
    for nueva_columna in range(len(matriz[fila])):
        nueva_matriz[nueva_fila].append(0)
        for columna in range(dimension):
            if columna != nueva_columna:
                nueva_matriz[nueva_fila][nueva_columna]=nueva_matriz[nueva_fila][nueva_columna]+matriz[nueva_fila][columna]

datos=""
for fila in range(dimension):
    for columna in range(dimension):
        datos =datos+ str(nueva_matriz[fila][columna]).rjust(5)
    datos=datos+"\n"
print(datos)


#sumar columnas
new_matriz=[]
for nueva_fila in range(dimension):
    new_matriz.append([])
    for nueva_columna in range(dimension):
        new_matriz[nueva_fila].append(0)
        for fila in range(dimension):
            if fila != nueva_fila:
                new_matriz[nueva_fila][nueva_columna]=new_matriz[nueva_fila][nueva_columna]+nueva_matriz[fila][nueva_columna]


datos=""
for fila in range(dimension):
    for columna in range(dimension):
        datos =datos+ str(new_matriz[fila][columna]).rjust(5)
    datos=datos+"\n"
print(datos)


#sumar elementos vecinos
nueva_nueva_matriz=[]
for nueva_fila in range(len(matriz)):
    nueva_nueva_matriz.append([])
    for nueva_columna in range(len(matriz[fila])):
        nueva_nueva_matriz[nueva_fila].append(0)
        for fila in range(nueva_fila-1,nueva_fila+2):
            for columna in range(nueva_columna-1,nueva_columna+2):
                if (fila>=0 and fila<dimension and columna>=0 and columna<dimension and (fila!=nueva_fila or columna!=nueva_columna)):
                    nueva_nueva_matriz[nueva_fila][nueva_columna]=nueva_nueva_matriz[nueva_fila][nueva_columna]+nueva_matriz[fila][columna]


datos=""
for fila in range(dimension):
    for columna in range(dimension):
        datos =datos+ str(nueva_nueva_matriz[fila][columna]).rjust(5)
    datos=datos+"\n"
print(datos)