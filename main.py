from services.user_services import (
    insert_cliente, 
    listar_clientes, 
    listar_produtos,
    buscar_produto_por_nome,
    listar_produtos_ordenados,
    atualizar_preco_produto,
    deletar_produto,
    cadastrar_usuario,
    fazer_login
)

def menu_principal():
    while True:
        print("\n========================")
        print("   SISTEMA POKÉCARDS    ")
        print("========================")
        print("1. Cadastrar novo cliente")
        print("2. Listar clientes cadastrados")
        print("3. Listar catálogo de produtos")
        print("4. Buscar produto por nome (LIKE)")
        print("5. Listar produtos ordenados por preço (ORDER BY)")
        print("6. Atualizar preço de um produto (UPDATE)")
        print("7. Deletar produto (DELETE)")
        print("8. Logout / Voltar ao menu de acesso")

        opcao = input("Digite a opção: ")

        if opcao == "1":
            nome = input("Digite o nome: ")
            cpf = input("Digite o CPF: ")
            telefone = input("Digite o telefone: ")
            email = input("Digite o email: ")
            endereco = input("Digite o endereço: ")
            insert_cliente(nome, cpf, telefone, email, endereco)

        elif opcao == "2":
            listar_clientes()

        elif opcao == "3":
            listar_produtos()

        elif opcao == "4":
            termo = input("Digite o nome ou parte do nome do produto: ")
            buscar_produto_por_nome(termo)

        elif opcao == "5":
            listar_produtos_ordenados()

        elif opcao == "6":
            codigo = input("Digite o código do produto que deseja atualizar: ")
            novo_preco = input("Digite o novo preço: ")
            atualizar_preco_produto(codigo, novo_preco)

        elif opcao == "7":
            codigo = input("Digite o código do produto que deseja deletar: ")
            deletar_produto(codigo)

        elif opcao == "8":
            print("Encerrando sessão...")
            break

        else:
            print("Digite uma opção válida!")


# Tela Inicial de Acesso (Login / Cadastro)
while True:
    print("\n========================")
    print("   ACESSO - POKÉCARDS   ")
    print("========================")
    print("1. Fazer Login")
    print("2. Cadastrar novo usuário")
    print("3. Sair do sistema")

    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        email = input("E-mail: ")
        senha = input("Senha: ")
        # Se o login der certo (retornar True), entra no menu principal
        if fazer_login(email, senha):
            menu_principal()

    elif escolha == "2":
        email = input("Novo e-mail: ")
        senha = input("Nova senha: ")
        cadastrar_usuario(email, senha)

    elif escolha == "3":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida!")