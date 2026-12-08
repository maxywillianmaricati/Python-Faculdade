pilha = []

while True:
    print(f"\n1 - Adicionar")
    print("2 - Remover")
    print("3 - Exibir pilha")
    print(f"0 - Sair\n")

    op = input("-> ")

    if op == "1":
        pilha.append(input("Novo elemento: "))
    elif op == "2":
        if pilha:
            print("Removido:", pilha.pop())
        else:
            print("Pilha vazia!")
    elif op == "4":
        print("Pilha:")
        for p in reversed(pilha):
            print(p)
    elif op == "0":
        break

    else:
        print(f"\nOpção inválida!")