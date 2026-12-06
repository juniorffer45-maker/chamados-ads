#Importação das Bibliotecas
from flask import Flask, request
from flasgger import Swagger

#Criação da API
app = Flask(__name__)

#Criação da Interface de Documentação da API
swagger = Swagger(app, template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "version": "0.1",
        "description": "Atividade da Disciplina de Programação WEB - ADS0021"
    }
})

#Variaveis para Salvamento - Temporario
chamados = []
proximo_id = 1
status = "aberto"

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

    #Salva as Variaveis Globais
    global chamados
    global proximo_id

    #Obtem o chamado via POST
    chamado = request.get_json()

    #Atribui uma Identificação ao Chamado
    chamado["id"] = proximo_id

    #Atribui uma Identificação ao Chamado
    chamado["status"] = status
    
    #Adiciona o Chamado a Lista Geral
    chamados.append(chamado)

    #Passa para o proximo valor de Identificação
    proximo_id += 1

    return {
        "message": "Chamado Criado",
        "chamado": chamado,
        "status": "aberto"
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

    #Retorna a Lista Completa de Chamados
    global chamados
    return chamados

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

    #Retorna um Chamado Especifico pelo ID
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem" : "Chamado não Encontrado"}, 404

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
            priopridade:
              type: string
              example: "Média"
    responses:
      200:
        description: Chamado atualizado com sucesso
      404:
        description: Chamado não encontrado
    """

    #Localiza os dados para o usuario
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            #Busca os dados do usuario
            dados = request.get_json()

            #Atualiza as Informações
            dados["id"] = chamado_id
            chamados[indice] = dados

            #Retorna uma resposta para o usuario
            return {
                "message": "Chamado Editado",
                "chamado": dados
            }, 200

    return {"mensagem" : "Chamado não Encontrado"}, 404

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

    #Deleta um chamado pelo ID para a exclusão
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            #Exclusão do chamado da lista
            chamados.pop(indice)
            return {
            "message": "Chamado Removido",
        }, 204

    return {"mensagem" : "Chamado não Encontrado"}, 404


#CRUD - Create, Read, Update, Delete
