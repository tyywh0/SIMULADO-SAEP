from flask import Flask
from routes.auth import auth_bp

app = Flask(__name__)
app.secret_key = "chave_secreta"

# Registrando blueprint de autenticação
app.register_blueprint(auth_bp)

if __name__ == "__main__":
    app.run(debug=True)
    from routes.dashboard import dashboard_bp
app.register_blueprint(dashboard_bp)
from routes.produtos import produtos_bp
app.register_blueprint(produtos_bp)
from routes.estoque import estoque_bp
app.register_blueprint(estoque_bp)
