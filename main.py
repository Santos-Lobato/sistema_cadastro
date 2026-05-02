from banco import Criar_banco
from usuario_poo import Usuario


def tela_login():
    while True:
        print("\n====== BEM VINDO AO SISTEMA ======")
        print("1 - Login")
        print("2 - Cadastrar usuário")
        print("0 - Sair")
        print("====================================")

        opcao = input("Escolha uma opção ")

        if opcao == "1":
            email = input("Informe o seu e-mail: ")
            senha = input("Informe a sua senha: ")
            if Usuario.fazer_login(email, senha):
                return True

        elif opcao == "2":
            nome = input("Informe o seu nome: ")
            email = input("Informe o seu e-mail: ")
            senha = input("Informe a sua senha: ")
            novo_usuario = Usuario(nome, email, senha)
            novo_usuario.cadastrar()

        elif opcao == "0":
            print("SAINDO DO SISTEMA")
            exit()

        else:
            print("Opção inválida! Tente novamente.")


def menu():
    while True:
        print("====== SISTEMA DE CADASTRO ======")
        print("1 - Cadastrar usuário")
        print("2 - Listar usuário")
        print("3 - Atualizar usuário")
        print("4 - Deletar usuário")
        print("0 - Sair")
        print("=================================")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome: ")
            email = input("Email: ")
            senha = input("Senha: ")
            novo_usuario = Usuario(nome, email, senha)
            novo_usuario.cadastrar()

        elif opcao == "2":
            Usuario.listar()

        elif opcao == "3":
            Usuario.listar()
            id_usuario = int(input("ID do usuário que deseja atualizar: "))
            novo_nome = input("Novo nome: ")
            novo_email = input("Novo email: ")
            usuario_atualizado = Usuario(novo_nome, novo_email, "senha@placeholder")
            usuario_atualizado.atualizar(id_usuario)

        elif opcao == "4":
            Usuario.listar()
            id_usuario = int(input("ID do usuário que deseja deletar: "))
            Usuario.deletar(id_usuario)

        elif opcao == "0":
            print("Saindo do sistema. Até logo")
            break

        else:
            print("Opção inválida! Tente novamente.")


# Ponto de entrada
Criar_banco()

Logado = False
while not Logado:
    Logado = tela_login()

menu()
