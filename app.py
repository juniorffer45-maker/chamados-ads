from flask import Flask, request

app = Flask(__name__)

#Variaveis para Salvamento - Temporario
chamados = []
proximo_id = 1
status = "aberto"

@app.get("/")
def inicio():
    return {
        "mensagem": "Api de Chamados em Funcionamento"
    }

@app.post("/chamados")
def create_chamado():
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
    }, 200

@app.get("/chamados")
def listar_chamados():
    #Retorna a Lista Completa de Chamados
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    #Retorna um Chamado Especifico pelo ID
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem" : "Chamado não Encontrado"}, 404