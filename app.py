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
def create_chamado(): #C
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
def listar_chamados(): #R
    #Retorna a Lista Completa de Chamados
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id): #R
    #Retorna um Chamado Especifico pelo ID
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"mensagem" : "Chamado não Encontrado"}, 404

@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id); #U
    #Localiza os dados para o usuario
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            #Busca os dados do usuario
            dados = request.get_json()

            #Atualiza as Informações
            dados["id"] = chamado_id
            chamado[indice] = dados

            #Retorna uma resposta para o usuario
            return {
                "message": "Chamado Editado",
                "chamado": dados
            }, 200

    return {"mensagem" : "Chamado não Encontrado"}, 404

    @app.delete("/chamados/<int:chamado_id>")
    def delete_chamado(chamado_id); #D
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