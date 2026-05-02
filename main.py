from banco import Criar_banco
from usuarios import Cadastrar_usuario, Listar_usuarios, Atualizar_usuario, Deletar_usuario, Fazer_login


def Tela_login():
    print("\n========== BEM VINDO AO SISTEMA ==========")
    print("1 - Login")
    print("2 - Cadastrar novo usuário")
    print("0 - Sair")
    print("=============================================")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        email = input("Email: ")
        senha = input("Senha: ")
        return Fazer_login(email, senha)

    elif opcao == "2":
        nome = input("Nome: ")
        email = input("Email: ")
        senha = input("Senha: ")
        Cadastrar_usuario(nome, email, senha)
        return False

    elif opcao == "0":
        exit()

    else:
        print("Opção invalida, tente novamente")
        return False

def Menu():
    while True:
        print("\n======== SISTEMA DE CADASTRO =======")
        print("1 - Cadastrar usuário")
        print("2 - Listar usuarios")
        print("3 - Atualizar usuario")
        print("4 - Deletar usuario")
        print("0 - Sair")
        print("=======================================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome: ")
            email = input("Email: ")
            senha = input("Senha: ")
            Cadastrar_usuario(nome, email, senha)

        elif opcao == "2":
            Listar_usuarios()

        elif opcao == "3":
            Listar_usuarios()
            id_usuario = (input("Digite o ID do usuário que deseja atualizar: "))
            novo_nome = input("Novo nome: ")
            novo_email = input("Novo email: ")
            Atualizar_usuario(int(id_usuario), novo_nome, novo_email)

        elif opcao == "4":
            Listar_usuarios()
            id_usuario = (input("Digite o ID do usuário que deseja deletar: "))
            Deletar_usuario(int(id_usuario))

        elif opcao == "0":
            print('Saindo do sistema')
            break

        else:
            print('Opção invalida, tente novamente')

# Ponto de entrada do sistema!
Criar_banco()

Logado = False
while not Logado:
    Logado = Tela_login()

Menu()




