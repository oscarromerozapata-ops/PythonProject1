dicionario={}
frase=input("Ingrese una frase")
frase=frase+" "
palabra=""
for i in frase:
    if i.isalpha():
        palabra+=i
    else:
        dicionario_agregar={palabra:len(palabra)}
        dicionario.update(dicionario_agregar)
        palabra=""
        print(dicionario)