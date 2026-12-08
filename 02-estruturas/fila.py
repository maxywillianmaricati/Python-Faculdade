fila = []

while True:
    print(f"""\n1. ADICIONAR NA FILA
2. REMOVER DA FILA
3. VER FILA COMPLETA
0. SAIR \n""")
    op = int(input("->"))

    if op == 1:
        num = int(input("Num: "))
        fila.append(num)
    elif op == 2:
        if fila:
            fila.pop()
            print(f"Saiu o primeiro da fila")
        else:
            print(f"\n[!] Fila vazia")
    elif op == 3:
        print(f"Fila:\n")
        for i in fila:
            print(i)
    elif op == 0:
        print("[!] Saindo...")
        break;