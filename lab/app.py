"""
LABORATÓRIO - código vulnerável de propósito.
Login que monta o SQL juntando o que a pessoa digitou (SQL Injection).
Use só para estudo, na sua própria máquina. Nunca coloque em produção.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios VALUES ('admin', 'S3nh@Forte')")
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # VULNERÁVEL: a entrada do usuário vira parte do comando SQL
    sql = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    return conn.execute(sql).fetchone() is not None


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print("Login OK" if login(conn, usuario, senha) else "Acesso negado")
