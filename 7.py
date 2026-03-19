banda = []
print("etapa 1", banda)
banda.append("John Lennon")
banda.append("Paul McCartney")
banda.append("George Harrison")
print("etapa 2", banda)
for members in range(2):
    banda.append(input("novo membro: "))
print("etapa 3", banda)
del banda[-1]
del banda[-1]
banda.insert(0, "RingoStar")
print("The Beatles: ", banda)
print("Com", len(banda), "membros")