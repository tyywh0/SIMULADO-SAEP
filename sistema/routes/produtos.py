from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import get_db

produtos_bp = Blueprint('produtos', __name__)

@produtos_bp.route("/produtos")
def listar_produtos():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    db = get_db()
    produtos = db.execute("SELECT * FROM produto").fetchall()
    db.close()
    return render_template("produtos.html", produtos=produtos)

@produtos_bp.route("/produtos/adicionar", methods=["POST"])
def adicionar_produto():
    nome = request.form["nome"]
    categoria = request.form["categoria"]
    marca = request.form["marca"]
    modelo = request.form["modelo"]
    unidade = request.form["unidade"]
    quantidade = int(request.form["quantidade"])
    estoque_minimo = int(request.form["estoque_minimo"])
    local = request.form["local"]
    data_validade = request.form.get("data_validade", None)

    if quantidade < 0 or estoque_minimo < 0:
        flash("Quantidade e estoque mínimo devem ser ≥ 0.", "danger")
        return redirect(url_for("produtos.listar_produtos"))

    db = get_db()
    db.execute("""
        INSERT INTO produto (nome, categoria, marca, modelo, unidade, quantidade, estoque_minimo, local, data_validade)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (nome, categoria, marca, modelo, unidade, quantidade, estoque_minimo, local, data_validade))
    db.commit()
    db.close()
    flash("Produto adicionado com sucesso!", "success")
    return redirect(url_for("produtos.listar_produtos"))

@produtos_bp.route("/produtos/editar/<int:id>", methods=["POST"])
def editar_produto(id):
    nome = request.form["nome"]
    categoria = request.form["categoria"]
    marca = request.form["marca"]
    modelo = request.form["modelo"]
    unidade = request.form["unidade"]
    quantidade = int(request.form["quantidade"])
    estoque_minimo = int(request.form["estoque_minimo"])
    local = request.form["local"]
    data_validade = request.form.get("data_validade", None)

    db = get_db()
    db.execute("""
        UPDATE produto SET nome=?, categoria=?, marca=?, modelo=?, unidade=?, quantidade=?, estoque_minimo=?, local=?, data_validade=?
        WHERE id=?
    """, (nome, categoria, marca, modelo, unidade, quantidade, estoque_minimo, local, data_validade, id))
    db.commit()
    db.close()
    flash("Produto atualizado com sucesso!", "success")
    return redirect(url_for("produtos.listar_produtos"))

@produtos_bp.route("/produtos/excluir/<int:id>")
def excluir_produto(id):
    db = get_db()
    db.execute("DELETE FROM produto WHERE id=?", (id,))
    db.commit()
    db.close()
    flash("Produto excluído com sucesso!", "success")
    return redirect(url_for("produtos.listar_produtos"))
