import os
import sqlite3
from flask import Flask, flash, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "sk-informatica-mvp-secret")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "sk_informatica.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            nome TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS ordens_servico (
            id TEXT PRIMARY KEY,
            cliente TEXT NOT NULL,
            equipamento TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS estoque (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            peca TEXT NOT NULL,
            quantidade INTEGER NOT NULL
        )
    """)

    # Popula dados iniciais do roteiro de validação apenas se estiver vazio
    cur.execute("SELECT COUNT(*) FROM usuarios")
    if cur.fetchone()[0] == 0:
        cur.execute(
            "INSERT INTO usuarios (email, senha, nome) VALUES (?, ?, ?)",
            ("tecnico@skinfo.local", "123456", "Carlos Eduardo Silveira"),
        )

    cur.execute("SELECT COUNT(*) FROM ordens_servico")
    if cur.fetchone()[0] == 0:
        ordens = [
            ("#23004", "João Pereira", "Dell Inspiron 15", "Aguardando"),
            ("#23005", "Maria Souza", "Lenovo ThinkPad", "Em Manutenção"),
            ("#23006", "Ana Costa", "HP Pavilion", "Concluído"),
        ]
        cur.executemany(
            "INSERT INTO ordens_servico (id, cliente, equipamento, status) VALUES (?, ?, ?, ?)",
            ordens,
        )

    cur.execute("SELECT COUNT(*) FROM estoque")
    if cur.fetchone()[0] == 0:
        cur.execute(
            "INSERT INTO estoque (peca, quantidade) VALUES (?, ?)",
            ("SSD Kingston 1TB", 50),
        )

    conn.commit()
    conn.close()


# Garante a criação das tabelas e dados iniciais também quando rodado via Gunicorn no Render
init_db()


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        senha = request.form.get("senha", "").strip()

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM usuarios WHERE email = ? AND senha = ?", (email, senha)
        ).fetchone()
        conn.close()

        if user:
            session["usuario"] = user["nome"]
            return redirect(url_for("kanban"))
        flash("Credenciais inválidas. Verifique e-mail e senha.", "erro")

    return render_template("login.html")


@app.route("/kanban")
def kanban():
    if "usuario" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    ordens = conn.execute("SELECT * FROM ordens_servico").fetchall()
    conn.close()
    return render_template("kanban.html", ordens=ordens, usuario=session["usuario"])


@app.route("/mover_os/<path:os_id>/<novo_status>", methods=["POST"])
def mover_os(os_id, novo_status):
    if "usuario" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    conn.execute(
        "UPDATE ordens_servico SET status = ? WHERE id = ?", (novo_status, os_id)
    )
    conn.commit()
    conn.close()
    return redirect(url_for("kanban"))


@app.route("/estoque", methods=["GET", "POST"])
def estoque():
    if "usuario" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    if request.method == "POST":
        item_id = request.form.get("item_id")
        try:
            consumo = int(request.form.get("consumo", 0))
        except ValueError:
            consumo = 0

        item = conn.execute("SELECT * FROM estoque WHERE id = ?", (item_id,)).fetchone()

        if item and 0 < consumo <= item["quantidade"]:
            novo_saldo = item["quantidade"] - consumo
            conn.execute(
                "UPDATE estoque SET quantidade = ? WHERE id = ?", (novo_saldo, item_id)
            )
            conn.commit()
            flash(
                f"Baixa realizada com sucesso! Novo saldo de {item['peca']}: {novo_saldo} unidades.",
                "sucesso",
            )
        else:
            flash("Erro: quantidade inválida ou superior ao saldo disponível.", "erro")

    itens = conn.execute("SELECT * FROM estoque").fetchall()
    conn.close()
    return render_template("estoque.html", itens=itens)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
