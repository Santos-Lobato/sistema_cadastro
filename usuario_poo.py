import sqlite3
import bcrypt
import re

class Usuario:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha

    def cadastrar(self):
        if not self.validar_dados():
            return False

        conexao = sqlite3.connect("cadastro.db")
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM usuarios WHERE email = ?", (self.email,))
        if cursor.fetchone():
            print(f'O email {self.email} já está em uso. Tente outro')
            conexao.close()
            return False

        senha_hash = bcrypt.hashpw(self.senha.encode("utf-8"), bcrypt.gensalt())

        cursor.execute("""
            INSERT INTO usuarios (nome, email, senha)
            VALUES (?, ?, ?)
        """,    (self.nome, self.email, senha_hash))

        conexao.commit()
        conexao.close()
        return True

    def validar_dados(self):
        if not self.nome.strip():
            print("O nome não pode estar vazio.")
            return False

        padrao_email = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,}$"
        if not re.match(padrao_email, self.email):
            print("Email inválido. Use um email no formato correto.")
            return False

        if len(self.senha) < 8:
            print("A senha precisa ter no mínimo 8 caracteres.")
            return False

        caracteres_especiais = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
        if not any(c in caracteres_especiais for c in self.senha):
            print("A senha precisa ter pelo menos um caractere especial.")
            return False

        return True

    @classmethod
    def listar(cls):
        conexao = sqlite3.connect("cadastro.db")
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()
        conexao.close()

        if not usuarios:
            print("Nenhum usuário cadastrado.")
            return

        print("\n===== USUÁRIOS CADASTRADOS =====")
        for usuario in usuarios:
            print(f"ID: {usuario[0]} | Nome: {usuario[1]} | Email: {usuario[2]}")
        print("================================\n")

    def atualizar(self, id_usuario):
        if not self.validar_dados():
            return

        conexao = sqlite3.connect("cadastro.db")
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM usuarios WHERE id = ?", (id_usuario,))
        if not cursor.fetchone():
            print(f"Usuário com ID {id_usuario} não encontrado.")
            conexao.close()
            return

        cursor.execute("""
                       UPDATE usuarios
                       SET nome  = ?,
                           email = ?
                       WHERE id = ?
                       """, (self.nome, self.email, id_usuario))

        conexao.commit()
        conexao.close()
        print(f"Usuário {id_usuario} atualizado com sucesso!")

    @classmethod
    def deletar(cls, id_usuario):
        conexao = sqlite3.connect("cadastro.db")
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM usuarios WHERE id = ?", (id_usuario,))
        if not cursor.fetchone():
            print(f"Usuário com ID {id_usuario} não encontrado.")
            conexao.close()
            return

        cursor.execute("DELETE FROM usuarios WHERE id = ?", (id_usuario,))

        conexao.commit()
        conexao.close()
        print(f"Usuário {id_usuario} removido com sucesso!")

    @classmethod
    def fazer_login(cls, email, senha):
        conexao = sqlite3.connect("cadastro.db")
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM usuarios WHERE email = ?", (email,))
        usuario = cursor.fetchone()
        conexao.close()

        if not usuario:
            print("Email ou senha incorretos.")
            return False

        senha_correta = bcrypt.checkpw(senha.encode("utf-8"), usuario[3])

        if senha_correta:
            print(f"Bem vindo, {usuario[1]}!")
            return True
        else:
            print("Email ou senha incorretos.")
            return False


    @classmethod
    def listar_web(cls):
        conexao = sqlite3.connect("cadastro.db")
        cursor = conexao.cursor()

        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()

        conexao.close()
        return usuarios

