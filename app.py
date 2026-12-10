#Importação das Bibliotecas
from flask import Flask, request, jsonify
from flasgger import Swagger

from pathlib import Path
from db import init_app, get_db

#Criação da API
app = Flask(__name__)

#Cria uma pasta para salvar o BD
Path(app.instance_path).mkdir(parents=True, exist_ok=True)
#Coloca o nome da pasta + o arquivo do BD no config["DATABASE"]
app.config["DATABASE"] = str(Path(app.instance_path) / "chamados_sqlite")
#Inicia a aplicação registrando o BD
init_app(app)

#Criação da Interface de Documentação da API
swagger = Swagger(app, template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "version": "0.1",
        "description": "Atividade da Disciplina de Programação WEB - ADS0021"
    }
})

def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return ("Envie um objeto JSON")
    for campo in campos:
        valor = dados.get(campo, None)
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo {campo} está vazio. Por favor, preencha"
    return None



@app.get("/")
def inicio():
    """
    Verifica se a API está funcionando
    ---
    tags:
      - Status
    responses:
      200:
        description: API ativa e funcionando
    """
    
    return {
        "mensagem": "Api de Chamados em Funcionamento"
    }

@app.post("/chamados")
def create_chamado(): #C
    
    """
    Cria um novo chamado
    ---
    tags:
      - Chamados
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
          properties:
            titulo:
              type: string
              example: "Impressora sem conexão"
            descricao:
              type: string
              example: "A impressora do laboratório não aparece na rede"
            solicitante:
              type: string
              example: "Ana"
            prioridade:
              type: string
              example: "Media"
    responses:
      201:
        description: Chamado criado com sucesso
    """

    #Obtem o chamado via POST
    dados = request.get_json()

    #Validação dos Dados
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])

    if erro:
        return {"mensagem": erro}, 400

    #Salvamento no Banco de Dados
    db = get_db()

    with db:
        cursor = db.execute(
    "INSERT INTO chamados (titulo, descricao, solicitante, prioridade) "
    "VALUES (?, ?, ?, ?)",
    (
        dados["titulo"].strip(),
        dados["descricao"].strip(),
        dados["solicitante"].strip(),
        dados["prioridade"].strip(),
    ),
)        

    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (cursor.lastrowid,)).fetchone()

    return {
        "message": "Chamado Criado",
        "chamado": dict(chamado)
    }, 201

@app.get("/chamados")
def listar_chamados(): #R
    """
    Lista todos os chamados cadastrados
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados retornada com sucesso
    """

    db = get_db()
    rows = db.execute("SELECT * FROM chamados").fetchall()
    
    # Converte cada linha do banco em um dicionário Python
    lista_chamados = [dict(row) for row in rows]
    return jsonify(lista_chamados), 200
    

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id): #R
    """
    Busca um chamado específico pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """

    db = get_db()
    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    if chamado is None:
        return {"mensagem": "Chamado não Encontrado"}, 404

    return dict(chamado), 200

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id): #U
    """
    Atualiza um chamado existente pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado a ser editado
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            titulo:
              type: string
              example: "Impressora funcionando"
            descricao:
              type: string
              example: "Problema resolvido pela equipe de TI"
            solicitante:
              type: string
              example: "Ana"
            status:
              type: string
              example: "fechado"
            prioridade:
              type: string
              example: "Média"
    responses:
      200:
        description: Chamado atualizado com sucesso
      404:
        description: Chamado não encontrado
    """

    db = get_db()
    
    #Verifica se o chamado existe antes de tentar editar
    chamado_atual = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    if chamado_atual is None:
        return {"mensagem": "Chamado não Encontrado"}, 404

    # 2. Obtém e valida os novos dados enviados
    dados = request.get_json()
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])
    if erro:
        return {"mensagem": erro}, 400

    #Mantém o status atual caso o usuário não envie um novo
    status = dados.get("status", chamado_atual["status"]).strip()

    #Atualiza o registro no banco
    with db:
        db.execute(
            """
            UPDATE chamados
            SET titulo = ?, descricao = ?, solicitante = ?, status = ?, prioridade = ?
            WHERE id = ?
            """,
            (
                dados["titulo"].strip(),
                dados["descricao"].strip(),
                dados["solicitante"].strip(),
                status,
                dados["prioridade"].strip(),
                chamado_id,
            ),
        )

    #Busca o chamado já atualizado para devolver na resposta
    chamado_atualizado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    return {
        "message": "Chamado Editado",
        "chamado": dict(chamado_atualizado)
    }, 200


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id): #D
    """
    Remove um chamado pelo ID
    ---
    tags:
      - Chamados
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado a ser removido
    responses:
      204:
        description: Chamado removido com sucesso
      404:
        description: Chamado não encontrado
    """

    db = get_db()

    with db:
        cursor = db.execute(
            "DELETE FROM chamados WHERE id = ?",
            (chamado_id,)
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não Encontrado"}, 404

    return "", 204


#CRUD - Create, Read, Update, Delete
