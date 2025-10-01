from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import get_db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        login = request.form["login"]
        senha = request.form["senha"]

        db = get_db()
        usuario = db.execute("SELECT * FROM usuario WHERE login = ?", (login,)).fetchone()
        db.close()

        if not usuario:
            flash("Usuário não encontrado.", "danger")
            return redirect(url_for("auth.login"))
        elif usuario["senha"] != senha:
            flash("Senha incorreta.", "danger")
            return redirect(url_for("auth.login"))

        session["usuario_id"] = usuario["id"]
        session["usuario_nome"] = usuario["nome"]
        return redirect(url_for("auth.dashboard"))

    return render_template("login.html")

@auth_bp.route("/dashboard")
def dashboard():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))
    return f"Bem-vindo, {session['usuario_nome']}! <a href='/logout'>Sair</a>"

@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))