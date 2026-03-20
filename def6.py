def orderna(lista_des):
    trocado = True
    while trocado:
        trocado = False
        for i in range(len(lista_des) - 1):
            if lista_des[i] > lista_des[i+ 1]:
                trocado = True
                lista_des[i], lista_des[ 1 + i] = \
                lista_des[i + 1], lista_des[i]
        return(lista_des)

lista_des = [20,4,7,42,24]
lista = orderna(lista_des)
print(orderna(lista))