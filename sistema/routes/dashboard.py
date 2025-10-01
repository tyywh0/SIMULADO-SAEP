from flask import Blueprint, render_template, session, redirect, url_for
from database import get_db

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route("/dashboard")
def dashboard():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    db = get_db()
    # Buscar produtos com estoque abaixo do mínimo
    alertas = db.execute("SELECT nome, quantidade, estoque_minimo FROM produto WHERE quantidade < estoque_minimo").fetchall()
    db.close()

    return render_template("dashboard.html", nome=session["usuario_nome"], alertas=alertas)
