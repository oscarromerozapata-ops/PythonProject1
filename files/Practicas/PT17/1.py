l = [ ('Hola', 'don Pepito'), ('Hola', 'don Jose'), ('Bon', 'dia'),('Hola', 'don asd') ]

print(l)
ldic={}

for i in range(len(l)):
    for j in range(0,len(l[i]),2):
        print(l[i][j])
        if l[i][0] in ldic:
            if ldic[ldic[l[i][0]]] is
            ldic[l[i][0]]=[ldic[l[i][0]],l[i][1]]
            print("a")
        else:
            ldic[l[i][0]] = l[i][1]
            print("b")
        print(ldic)

print(ldic)

#{ 'Hola': ['don Pepito', 'don Jose'], 'Bon': ['dia'] }