l = [ ('Hola', 'don Pepito'), ('Hola', 'don Jose'), ('Bon', 'dia') ]

print(l)
for i in range(l):
    primer = input("Primer element de la tupla " + str(i + 1) + ": ")
    segon = input("Segon element de la tupla " + str(i + 1) + ": ")
    l.append((primer, segon))

print(tuples_a_diccionari(l))

#{ 'Hola': ['don Pepito', 'don Jose'], 'Bon': ['dia'] }