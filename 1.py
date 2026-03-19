numeros = [5, 4, 230, 12, 200, 1000]
maior_numero = numeros[0]
for i in numeros:
    if i > maior_numero:
        maior_numero = i

print(f"o maior numero é {maior_numero}")