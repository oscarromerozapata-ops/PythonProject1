l = [ ('Hola', 'don Pepito'), ('Hola', 'don Jose'), ('Bon', 'dia'),('Hola', 'don asd') ]

print(l)
ldic={}
for tupla in l:
    if tupla[0] in ldic:
        if type(ldic[tupla[0]]) is list:
            ldic[tupla[0]].append(tupla[1])
            print("a")
        else:
            ldic[tupla[0]]=[ldic[tupla[0]],tupla[1]]
    else:
        ldic[tupla[0]]=tupla[1]
    print(ldic)

#{ 'Hola': ['don Pepito', 'don Jose'], 'Bon': ['dia'] }