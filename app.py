from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# -------- Função para conectar ao banco --------
def get_db():
    conn = sqlite3.connect("dados.db")
    conn.row_factory = sqlite3.Row
    return conn

# ---------- Criar tabela se não existir ----------
conn = get_db()
conn.execute("""
CREATE TABLE IF NOT EXISTS registros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    cpf TEXT
)
""")
conn.commit()
conn.close()

# ---------- Rota inicial ----------
@app.route("/")
def home():
    return "API de Certificados Online - Funcionando!"

# ---------- Rota para adicionar dados ----------
@app.route("/add", methods=["POST"])
def add():
    nome = request.form.get("nome")
    cpf = request.form.get("cpf")

    if not nome or not cpf:
        return jsonify({"erro": "Nome e CPF são obrigatórios"}), 400

    conn = get_db()
    conn.execute("INSERT INTO registros (nome, cpf) VALUES (?, ?)", (nome, cpf))
    conn.commit()
    conn.close()

    return jsonify({"status": "OK", "mensagem": "Registro salvo!"})

# ---------- Rota para listar dados ----------
@app.route("/lista")
def lista():
    conn = get_db()
    dados = conn.execute("SELECT * FROM registros").fetchall()
    conn.close()

    return jsonify([dict(linha) for linha in dados])

if __name__ == "__main__":
    app.run(debug=True)
