
from services.user_services import insert_cliente, listar_clientes, listar_produtos

while True:
    print("\n--- SISTEMA POKÉCARDS ---")
    print("1 - Cadastrar novo cliente")
    print("2 - Listar clientes cadastrados")
    print("3 - Listar catálogo de produtos")
    print("4 - Sair do sistema")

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
        print("Saindo do sistema...")
        break

    else:
        print("Digite uma opção válida!")