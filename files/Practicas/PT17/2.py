frase="On the border line and of the edge and where I walk alone "
contador={}
palabra=""
for letra in frase:
    if not letra==" ":
        palabra+=letra.upper()
    else:

        if palabra in contador:
            contador[palabra]+=1
        else:
            contador[palabra]=1
        palabra = ""
print(contador)

contador={}
for letra in frase:
    letra= letra.upper()
    if letra in contador:
        contador[letra]+=1
    else:
        contador[letra]=1
print(contador)