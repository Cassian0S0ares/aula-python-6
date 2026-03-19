import time
fila = ["João","Lucia", "Gustavo gomes", "Elimar gonzalez", "final da lista"]
for i in fila:
    print(f"vez do {fila[0]}")
    fila.pop(0)
    time.sleep(3)
print("fila livre")