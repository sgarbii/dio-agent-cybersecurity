"""
LABORATÓRIO - versão corrigida de app.py.

Correções aplicadas:
1. Consulta parametrizada: a entrada do usuário nunca vira parte do comando SQL.
   (corrige o SQL Injection - CWE-89 / OWASP Top 10: Injection)
2. Senha guardada como hash com salt (PBKDF2), não em texto puro.
   Se o banco vazar, as senhas não ficam expostas de cara.
3. Comparação do hash em tempo constante (hmac.compare_digest),
   para não dar pistas pelo tempo de resposta.
4. Validação básica de tamanho da entrada.
5. getpass: a senha não aparece na tela enquanto é digitada.
"""
import getpass
import hashlib
import hmac
import os
import sqlite3

ITERACOES = 600_000   # recomendação atual do OWASP para PBKDF2-HMAC-SHA256
TAMANHO_MAXIMO = 128  # evita entradas absurdamente grandes


def gerar_hash(senha, salt=None):
    """Retorna (salt, hash) da senha usando PBKDF2-HMAC-SHA256."""
    if salt is None:
        salt = os.urandom(16)  # salt aleatório e único por usuário
    hash_senha = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, ITERACOES)
    return salt, hash_senha


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE usuarios (usuario TEXT PRIMARY KEY, salt BLOB, senha_hash BLOB)"
    )
    salt, hash_senha = gerar_hash("S3nh@Forte")
    # Mesmo dados "fixos" entram por parâmetro: é o hábito que protege.
    conn.execute(
        "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
        ("admin", salt, hash_senha),
    )
    conn.commit()
    return conn


def login(conn, usuario, senha):
    # Rejeita entradas vazias ou grandes demais antes de tocar no banco.
    if not usuario or not senha:
        return False
    if len(usuario) > TAMANHO_MAXIMO or len(senha) > TAMANHO_MAXIMO:
        return False

    # SEGURO: o "?" é um espaço reservado. O driver envia o valor separado
    # do comando, então aspas, "--" ou "OR" são tratados só como texto.
    linha = conn.execute(
        "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()

    if linha is None:
        # Calcula um hash mesmo assim, para o tempo de resposta ser parecido
        # com o de um usuário existente (dificulta descobrir usuários válidos).
        gerar_hash(senha)
        return False

    salt, hash_guardado = linha
    _, hash_digitado = gerar_hash(senha, salt)
    return hmac.compare_digest(hash_digitado, hash_guardado)


if __name__ == "__main__":
    conn = criar_banco()
    usuario = input("Usuário: ")
    senha = getpass.getpass("Senha: ")
    # Mensagem genérica: não revela se o erro foi no usuário ou na senha.
    print("Login OK" if login(conn, usuario, senha) else "Acesso negado")
