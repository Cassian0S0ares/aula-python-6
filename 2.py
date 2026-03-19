lista_duplicada = [1,1,3,5,6,4,3,6,12,6,4,3,2,6,5,8,4,7,8]
lista_sem = []
while lista_duplicada:
    elemento = lista_duplicada.pop(0)
    if elemento not in lista_sem:
        lista_sem.append(elemento)

print(f"A lista sem duplicatas é:")
print(lista_sem)