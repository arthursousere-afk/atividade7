#atividade 7

filmes = {
 1: ("homem aranha", 10),
 2: ("batman", 15),
 3: ("starwors", 20)}

def menu():
    print("1 - comprar ingressso")
    print("2 - sair")

def escolher_filme():
    print("filmes disponiveis")

    for codigo, dados in filmes.item():
        nome, preco = dados
        print(f"{codigo} - {nome}  | R$ {preco} ")

    opcao = int(input("escolha o filme"))
    if opcao in filmes:
        return filmes[opcao]
    else:
        print("filme invalido")
        return None

def calcular_valor(preco, quantidade):
    total = preco * quantidade
    return total

def pagamento():
    print("formas de pagamento")
    print("1 - pix")
    print("2 - cartao")
    print("3 - dinheiro")

    opcao = input("escolha sua forma de pagamento")

    if opcao == "1":
        return "pix"
    elif opcao == "2":
        return "cartao"
    elif opcao == "3":
        return "Dinheiro"
    else:
        return "Forma de pagamento inválida"

    def finalizar_compra(cliente, filme, quantidade, total, forma_pagamento):
    
     print(f"Cliente: {cliente}")
     print(f"Filme: {filme}")
     print(f"Quantidade de ingressos: {quantidade}")
     print(f"Valor total: R$ {total}")
     print(f"Pagamento: {forma_pagamento}")
     print("Compra realizada com sucesso!")
     print("Bom filme")

     while True:
       menu()

    escolha = input("Digite uma opção: ")

    if escolha == "1":

        cliente = input("\nDigite o nome do cliente: ")

        resultado = escolher_filme()

        if resultado:
            filme, preco = resultado

            quantidade = int(input("Quantidade de ingressos: "))

            total = calcular_valor(preco, quantidade)

            forma_pagamento = pagamento()

            finalizar_compra(
                cliente,
                filme,
                quantidade,
                total,
                forma_pagamento
            )

    elif escolha == "2":
        print("Sistema encerrado.")
    
    else:
        print("Opção inválida!")

