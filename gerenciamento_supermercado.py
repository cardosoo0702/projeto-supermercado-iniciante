produtos = []
vendas = []
id_produto = 1

def exibir_menu_principal():
    print("\n=== SISTEMA DE SUPERMERCADO ===")
    print("1 - Gerenciar produtos")
    print("2 - Registrar venda")
    print("3 - Relatórios")
    print("4 - Sair")



def cadastrar_produtos():
    global id_produto
    
    nome = str(input("Digite o nome do produto: "))
    preco = float(input("Digite o valor do produto:\nR$ "))
    quantidade_em_estoque = int(input("Digite a quantidade em estoque: "))

    produto = {
        "id": id_produto,
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade_em_estoque
    }
    produtos.append(produto)
    id_produto += 1
    print(f"✅ Produto '{nome}' cadastrado com sucesso! ")


def listar_produtos():
    if not produtos:
        print("Nenhum produto cadastrado.")
    else:
        print("\n --- LISTA DE PRODUTOS ---")
        for p in produtos:
            print(f"ID: {p['id']} | Nome: {p['nome']} | Preço: R$ {p['preco']:.2f} | Estoque: {p['quantidade']}")

def menu_produtos():
    while True:
        print("\n=== MENU DE PRODUTOS ===")
        print("1. Cadastrar Produto")
        print("2. Listar Produtos")
        print("3. Atualizar Produtos")
        print("4. Voltar")

        try:
            opcao = int(input("Digite a opção: "))
        except ValueError:
            print("Opção inválida. Digite apenas números")
            continue

        if opcao == 1:
            cadastrar_produtos()
        elif opcao == 2:
            listar_produtos()
        elif opcao == 3:
            atualizar_estoque()
        elif opcao == 4:
            break
        else:
            print("Opção inválida.")
            continue

def atualizar_estoque():
    if not produtos:
        print("Nenhum produto disponível")
        return

    listar_produtos()
    try:
        id_atualizar = int(input("Digite o ID do produto que deseja atualizar: "))
        for p in produtos:
            if p["id"] == id_atualizar:
                p["nome"] = str(input("Novo nome: "))
                p["preco"] = float(input("Novo preço: "))
                p["quantidade"] = int(input("Nova quantidade: "))
                print("✅ Produto atualizado com sucesso!")
                return
        
        print("❌ Produto não encontrado.")
    except ValueError:
        print("Digite um número válido!")


def registrar_venda():
    if not produtos:
        print("Nenhum produto disponível para venda: ")
        return
    
    listar_produtos()
    try:
        id_venda = int(input("Digite o ID do produto vendido: "))
    except ValueError:
        print("ID inválido.")
        return

    for p in produtos:
        if p["id"] == id_venda:
            if p["quantidade"] == 0:
                print("❌ Estoque zerado!")
                return

            try:
                qtd = int(input("Quantidade vendida: "))
            except ValueError:
                print("Quantidade inválida.")
                return

            if qtd > p["quantidade"]:
                print("❌ Quantidade maior que o estoque!")
                return

            valor_total = p["preco"] * qtd
            p["quantidade"] -= qtd
            venda = {"produto": p["nome"], "quantidade": qtd, "valor_total": valor_total}
            vendas.append(venda)
            print(f"✅ Venda registrada! Total: R$ {valor_total:.2f}")
            return

    print("❌ Produto não encontrado.")

def relatorios():
    print("\n=== RELATÓRIOS ===")
    print(f"Total de produtos cadastrados: {len(produtos)}")
    print(f"Total de vendas registradas: {len(vendas)}")
    total_ganho = sum(v["valor_total"] for v in vendas)
    print(f"Total Arrecadado: R$ {total_ganho:.2f}")

def exibir_menu_principal():
    print("\n=== SISTEMA DE SUPERMERCADO ===")
    print("1 - Gerenciar produtos")
    print("2 - Registrar venda")
    print("3 - Relatórios")
    print("4 - Sair")


def menu_principal():
    while True:
        exibir_menu_principal()
        try:
            opcao = int(input("Digite a opção: "))
        except ValueError:
            print("Opção inválida. Digite apenas números.")
            continue

        if opcao == 1:
            menu_produtos()
        elif opcao == 2:
            registrar_venda()
        elif opcao == 3:
            relatorios()
        elif opcao == 4:
            print("Você escolheu sair...")
            break
        else:
            print("Digite apenas números de 1 a 4.")

menu_principal()