import sqlite3
from pathlib import Path

import click
from flask import current_app, g
from flask.cli import with_appcontext

# Conexão ao Banco de Dados
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row #Força o SqLite a usar bibliotecas
    return g.db

# Desconexão com o Banco de Dados
def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

# Execução da DDL
@click.command("init-db")
@with_appcontext
def init_db_command():
    # Lê o conteudo do schema.sql
    schema = Path(__file__).with_name("schema.sql").read_text()
    # Conecta ao BD
    db = get_db()
    # Executa o conteudo do schema.sql
    db.executescript(schema)
    db.commit()

def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command) # Adiciona um comando para que seja possivel iniciar o BD pelo CLI
