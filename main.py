pedidos = []

def adicionar_pedido():
    cliente = input("Nome do cliente: ")
    produto = input("Produto: ")
    quantidade = int(input("Quantidade: "))

    pedido = {
        "cliente": cliente,
        "produto": produto,
        "quantidade": quantidade
    }

    pedidos.append(pedido)
    print("\nPedido adicionado com sucesso!\n")


def listar_pedidos():
    if not pedidos:
        print("\nNenhum pedido cadastrado.\n")
        return

    print("\n--- PEDIDOS CADASTRADOS ---")
    for i, pedido in enumerate(pedidos, start=1):
        print(
            f"{i}. Cliente: {pedido['cliente']} | "
            f"Produto: {pedido['produto']} | "
            f"Quantidade: {pedido['quantidade']}"
        )
    print()


while True:
    print("=== CONTROLE DE PEDIDOS ===")
    print("1 - Adicionar pedido")
    print("2 - Listar pedidos")
    print("3 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_pedido()
    elif opcao == "2":
        listar_pedidos()
    elif opcao == "3":
        print("Programa encerrado.")
        break
    else:
        print("\nOpção inválida. Tente novamente.\n")
