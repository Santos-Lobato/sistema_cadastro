import sqlite3
import bcrypt
import re

def Cadastrar_usuario(nome, email, senha):
    # Primeiro valida, depois acessa o banco
    if not Validar_dados(nome, email, senha):
        return # para tudo se algum dado for inválido

    conexao = sqlite3.connect('cadastro.db')
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE email = ?", (email,))
    usuario_existente = cursor.fetchone()

    if usuario_existente:
        print(f'O email {email} já está em uso. Teste outro.')
        conexao.close()
        return

    senha_hash = bcrypt.hashpw(senha.encode("utf-8"), bcrypt.gensalt())

    cursor.execute("""
        INSERT INTO usuarios (nome, email, senha)
        VALUES (?, ?, ?)
    """, (nome, email, senha_hash))

    conexao.commit()
    conexao.close()
    print(f'Usuario {nome} cadastrado com sucesso!')

def Listar_usuarios():
    conexao = sqlite3.connect('cadastro.db')
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM usuarios;")
    usuarios = cursor.fetchall()

    conexao.close()

    if not usuarios:
        print('Nenhum usuário cadastrado.')
        return


    print('\n====== USUÁRIOS CADASTRADOS ======')
    for usuario in usuarios:
        print(f'ID: {usuario[0]} | Nome: {usuario[1]} | Email: {usuario[2]}')
        print('=================================\n')

def Atualizar_usuario(id_usuario, novo_nome, novo_email):
    conexao = sqlite3.connect('cadastro.db')
    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE usuarios
        SET nome = ?, email = ?
        WHERE id = ?
    """, (novo_nome, novo_email, id_usuario))

    conexao.commit()
    conexao.close()
    print(f'Usuario {id_usuario} atualizado com sucesso!')

def Deletar_usuario(id_usuario):
    conexao = sqlite3.connect('cadastro.db')
    cursor = conexao.cursor()

    cursor.execute("""
    DELETE FROM usuarios
        WHERE id = ?
    """, (id_usuario,))

    conexao.commit()
    conexao.close()

    print(f'Usuario {id_usuario} deletado com sucesso!')

def Validar_dados(nome, email, senha):
    #Valida nome
    if not nome.strip():
        print('O nome não pode ser vazio!.')
        return False

    #Valida email
    padrao_email = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$"
    if not re.match(padrao_email, email):
        print("❌ Email inválido. Use um email no formato correto.")
        return False

    if len(senha) < 8:
        print('A senha precisa ter no mínimo 8 caracteres.')
        return False

    # Valida caractere especial na senha
    caracteres_especiais = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
    if not any(c in caracteres_especiais for c in senha):
        print("A senha precisa ter pelo menos um caractere especial.")
        return False

    return True #tudo válido!

def Fazer_login(email, senha):
    conexao = sqlite3.connect('cadastro.db')
    cursos = conexao.cursor()

    #Busca o usuário pelo email
    cursor = conexao.execute("SELECT * FROM usuarios WHERE email = ?", (email,))
    usuario = cursor.fetchone()
    conexao.close()

    #email não encontrado
    if not usuario:
        print("Email ou senha incorretos.")
        return False

    #Compara a senha digitada com o hash do banco
    senha_correta = bcrypt.checkpw(senha.encode("utf-8"), usuario[3])

    if senha_correta:
        print(f"Bem vindo, {usuario[1]}.")
        return True
    else:
        print('Email ou senha incorreta.')
    return False





