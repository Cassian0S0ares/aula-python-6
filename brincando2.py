fila = ["João","Lucia", "Gustavo gomes", "Elimar gonzalez", "final da lista"]
for i in fila:
    pula = input("aperte espaço para proseguir")
    if pula == " ":
        print(f"vez do {fila[0]}")
        fila.pop(0)
print("fila livre")