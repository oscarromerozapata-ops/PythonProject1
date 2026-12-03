import random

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

tiradas=55
contador={}
for i in range(tiradas):
    dado1=random.randint(1,6)
    dado2=random.randint(1,6)
    dados=dado1+dado2
    if dados in contador:
        contador[dados]+=1
    else:
        contador[dados]=1
print(contador)