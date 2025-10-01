from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import get_db
from datetime import datetime

estoque_bp = Blueprint('estoque', __name__)

@estoque_bp.route("/estoque")
def listar_estoque():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    db = get_db()
    # Ordena produtos pelo nome (alfabética)
    produtos = db.execute("SELECT * FROM produto ORDER BY nome ASC").fetchall()
    db.close()
    return render_template("estoque.html", produtos=produtos)

@estoque_bp.route("/estoque/movimentar/<int:id>", methods=["POST"])
def movimentar_produto(id):
    tipo = request.form["tipo"]  # entrada ou saida
    quantidade = int(request.form["quantidade"])
    responsavel = request.form["responsavel"]
    observacoes = request.form.get("observacoes", "")
    data_mov = request.form.get("data_mov", datetime.today().strftime("%Y-%m-%d"))

    db = get_db()
    produto = db.execute("SELECT * FROM produto WHERE id=?", (id,)).fetchone()
    
    if not produto:
        flash("Produto não encontrado.", "danger")
        db.close()
        return redirect(url_for("estoque.listar_estoque"))

    nova_quantidade = produto["quantidade"] + quantidade if tipo == "entrada" else produto["quantidade"] - quantidade

    if tipo == "saida" and quantidade > produto["quantidade"]:
        flash("Quantidade insuficiente para saída.", "danger")
        db.close()
        return redirect(url_for("estoque.listar_estoque"))

    db.execute("UPDATE produto SET quantidade=? WHERE id=?", (nova_quantidade, id))
    db.execute("""
        INSERT INTO movimentacao (produto_id, tipo, quantidade, responsavel, observacoes, data_mov)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (id, tipo, quantidade, responsavel, observacoes, data_mov))
    db.commit()
    db.close()

    if nova_quantidade < produto["estoque_minimo"]:
        flash(f"Atenção! Estoque de {produto['nome']} abaixo do mínimo.", "warning")
    else:
        flash("Movimentação registrada com sucesso.", "success")

    return redirect(url_for("estoque.listar_estoque"))
