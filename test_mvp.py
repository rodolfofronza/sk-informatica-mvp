import sqlite3
import pytest
import app as mvp_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Cria um banco SQLite temporário isolado para o teste
    db_path = tmp_path / "test_sk_informatica.db"
    conn = sqlite3.connect(db_path)
    conn.executescript(
        """
        CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL,
    senha TEXT NOT NULL
);
INSERT INTO usuarios (nome, email, senha) VALUES ('Técnico SK', 'tecnico@skinfo.local', '123456');

        CREATE TABLE ordens_servico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL,
            status TEXT NOT NULL
        );
        INSERT INTO ordens_servico (codigo, status) VALUES
            ('23004', 'Em andamento'),
            ('23005', 'Em andamento'),
            ('23006', 'Aguardando peça');

        CREATE TABLE estoque (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            quantidade INTEGER NOT NULL
        );
        INSERT INTO estoque (nome, quantidade) VALUES ('SSD Kingston 1TB', 50);
        """
    )
    conn.commit()
    conn.close()

    # Aponta o app para o banco temporário caso exista constante/variável de caminho
    for attr in ("DB_PATH", "DATABASE", "DB_NAME"):
        if hasattr(mvp_app.app.config, attr):
            mvp_app.app.config[attr] = str(db_path)
        if hasattr(mvp_app, attr):
            monkeypatch.setattr(mvp_app, attr, str(db_path))

    mvp_app.app.config["TESTING"] = True
    with mvp_app.app.test_client() as test_client:
        yield test_client


def test_pagina_login_carrega(client):
    resp = client.get("/")
    assert resp.status_code == 200


def test_login_e_logout(client):
    # Faz POST na rota raiz '/' (onde geralmente fica a função login)
    resp_login = client.post(
        "/",
        data={"email": "tecnico@skinfo.local", "senha": "123456"},
        follow_redirects=True,
    )
    assert resp_login.status_code == 200

    # Testa também a rota /logout que você encontrou no app.py
    resp_logout = client.get("/logout", follow_redirects=True)
    assert resp_logout.status_code == 200

