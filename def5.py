def calcula_media(notas):
    total = sum(notas)
    media = total / len(notas)
    return media
def verificar_situacao(media):
    if media >= 7:
        return 'aprovado'
    return 'reprovado'
notas = [4,8,9,10]
media = calcula_media(notas)
situacao = verificar_situacao(media)
print(f"A media é {media}")
print(f"Situação é {situacao}")