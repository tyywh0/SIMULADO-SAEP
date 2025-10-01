import sqlite3

def get_db():
    conn = sqlite3.connect("saep_db.sqlite")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS usuario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            login TEXT NOT NULL UNIQUE,
            senha TEXT NOT NULL
        )
    """)
    # Inserindo usuário de teste
    db.execute("""
        INSERT OR IGNORE INTO usuario (nome, login, senha) VALUES
        ('Admin', 'admin', 'admin123')
    """)
    db.commit()
    db.close()

if __name__ == "__main__":
    init_db()
    print("Banco inicializado com sucesso!")
    CREATE TABLE IF NOT EXISTS movimentacao (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto_id INTEGER NOT NULL,
    tipo TEXT NOT NULL,
    quantidade INTEGER NOT NULL,
    responsavel TEXT NOT NULL,
    observacoes TEXT,
    data_mov DATE NOT NULL,
    FOREIGN KEY (produto_id) REFERENCES produto(id)
);
