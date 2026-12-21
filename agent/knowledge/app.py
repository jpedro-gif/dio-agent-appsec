
import hashlib
import hmac
import os
import sqlite3
from contextlib import closing
from getpass import getpass

BANCO = "usuarios_seguro.db"
ITERACOES = 600_000


def criar_banco():
    with closing(sqlite3.connect(BANCO)) as conexao:
        with conexao:
            conexao.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    usuario TEXT PRIMARY KEY,
                    salt BLOB NOT NULL,
                    senha_hash BLOB NOT NULL
                )
            """)


def cadastrar_usuario(usuario, senha):
    usuario = usuario.strip()

    if not usuario or len(senha) < 12:
        raise ValueError("Informe um usuário e uma senha com pelo menos 12 caracteres.")

    salt = os.urandom(16)
    senha_hash = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        ITERACOES
    )

    with closing(sqlite3.connect(BANCO)) as conexao:
        with conexao:
            conexao.execute(
                """
                INSERT INTO usuarios (usuario, salt, senha_hash)
                VALUES (?, ?, ?)
                """,
                (usuario, salt, senha_hash)
            )


def validar_login(usuario, senha):
    with closing(sqlite3.connect(BANCO)) as conexao:
        registro = conexao.execute(
            "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
            (usuario.strip(),)
        ).fetchone()

    if registro is None:
        return False

    salt, hash_armazenado = registro

    hash_informado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        salt,
        ITERACOES
    )

    return hmac.compare_digest(hash_armazenado, hash_informado)


def banco_tem_usuarios():
    with closing(sqlite3.connect(BANCO)) as conexao:
        registro = conexao.execute(
            "SELECT 1 FROM usuarios LIMIT 1"
        ).fetchone()

    return registro is not None


def main():
    criar_banco()

    if not banco_tem_usuarios():
        print("Cadastre o primeiro usuário.")
        usuario = input("Novo usuário: ")
        senha = getpass("Nova senha: ")
        cadastrar_usuario(usuario, senha)

    print("\nFaça login:")

    usuario = input("Usuário: ")
    senha = getpass("Senha: ")

    if validar_login(usuario, senha):
        print("Login realizado com sucesso!")
    else:
        print("Usuário ou senha incorretos.")


if __name__ == "__main__":
    main()
