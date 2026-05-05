from flask import Flask, render_template, request, redirect, url_for, session
from banco import criar_banco
from usuario_poo import Usuario


app = Flask(__name__)
app.secret_key = "sistema_cadastro_secreto"


@app.route("/")
def index():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    erro = None

    if request.method == "POST":
        email = request.form["email"]
        senha = request.form["senha"]

        if Usuario.fazer_login(email, senha):
            session["usuario"] = email
            return redirect(url_for("usuarios"))
        else:
            erro = "Email ou senha incorretos."


    return render_template("login.html", erro=erro)

@app.route("/usuarios")
def usuarios():
    if "usuario" not in session:
        return redirect(url_for("login"))

    lista = Usuario.listar_web()
    return render_template("usuarios.html", usuarios=lista)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    erro = None

    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        senha = request.form["senha"]

        novo_usuario = Usuario(nome, email, senha)
        resultado = novo_usuario.cadastrar()

        if resultado:
            return redirect(url_for("login"))
        else:
            erro = "Erro ao cadastrar. Verifique os dados."

    return render_template("cadastro.html", erro=erro)

@app.route("/deletar/<int:id_usuario>")
def deletar(id_usuario):
    if "usuario" not in session:
        return redirect(url_for("login"))

    Usuario.deletar(id_usuario)
    return redirect(url_for("usuarios"))

@app.route("/atualizar/<int:id_usuario>", methods=["GET", "POST"])
def atualizar(id_usuario):
    if "usuario" not in session:
        return redirect(url_for("login"))

    erro = None

    if request.method == "POST":
        novo_nome = request.form["nome"]
        novo_email = request.form["email"]

        usuario_atualizado = Usuario(novo_nome, novo_email, "senha@placeholder")
        usuario_atualizado.atualizar(id_usuario)
        return redirect(url_for("usuarios"))

    return render_template("atualizar.html", id_usuario=id_usuario, erro=erro)



if __name__ == "__main__":
    criar_banco()
    app.run(debug=True)


