import sqlite3

BANCO = "games.db"

def conectar():
    con = sqlite3.connect(BANCO)
    con.row_factory = sqlite3.Row
    return con

def criar_tabela():
    con = conectar()
    con.execute("""
        CREATE TABLE IF NOT EXISTS games (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            genero TEXT NOT NULL,
            plataforma TEXT NOT NULL,
            nota REAL NOT NULL
        )
    """)
    con.commit()
    con.close()

def inserir(nome, genero, plataforma, nota):
    con = conectar()
    con.execute(
        "INSERT INTO games (nome, genero, plataforma, nota) VALUES (?, ?, ?, ?)",
        (nome, genero, plataforma, nota)
    )
    con.commit()
    con.close()

def listar_todos():
    con = conectar()
    games = con.execute("SELECT * FROM games ORDER BY nota DESC, nome ASC").fetchall()
    con.close()
    return games

def pesquisar(termo):
    con = conectar()
    games = con.execute(
        """
        SELECT * FROM games 
        WHERE nome LIKE ? OR plataforma LIKE ? OR genero LIKE ?
        ORDER BY nota DESC
        """,
        (f"%{termo}%", f"%{termo}%", f"%{termo}%")
    ).fetchall()
    con.close()
    return games

criar_tabela()