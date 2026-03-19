lista = [10,6,4,1,5,8]
trocado = True

while trocado:
    trocado = False
    for i in range(len(lista) - 1):
        if lista[i] > lista[i+ 1]:
            trocado = True
            lista[i], lista[ 1 + i] = \
            lista[i + 1], lista[i]

print(lista)