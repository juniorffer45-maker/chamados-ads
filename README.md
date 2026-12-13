# chamados-ads

## Nome do Aluno: 
Aldemir Ferreira da Silva Júnior | Matricula: 2025012892


## Objetivo do Projeto: 
Construir e criar uma de API que atue com a função de Chamados de Suporte.


## Como executar(no Codespace)
Para inicializar a aplicação, no terminal, digite o comando `"uv sync"`. Isso irá instalar todas as bibliotecas e funções necessárias para o funcionamento da aplicação, além de abrir automaticamente o Ambiente Virtual (.venv)

Para executar, digite `"uv run flask --app app run --host=0.0.0.0 --port=5000"` ou `"flask run"` no terminal

Para encerrar a execução, no terminal, aplique o comando Ctrl+C, em seguida, para desativar o ambiente virtual digite `"conda deactivate"`

## Criação de Chamados, Listagem Geral e Listagem por ID
Para criar um chamado, no Postman, crie um request POST e cole a URL criada pelo Codespace (adicione `/chamados` no final) no espaço ao lado.

Em seguida, acesse a aba Body e digite o seguinte texto JSON no seguinte formato abaixo

```
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Para ter acesso a Lista Geral de Chamados, crie um request GET copie a URL criada pelo Codespace (adicione `/chamados` no final) e clique em Send

Para buscar uma requisição pelo seu ID, crie um request GET copie a URL criada pelo Codespace, adicione `/chamados/(O numero do ID)`

## Documentação e Testes Manuais da API
Inicialmente, é necessario baixar a biblioteca Flasgger no seu sistema

Para isso, no terminal, digite `"uv add flasgger"`

Para ter acesso a documentação Flasgger da API, no Codespace digite `"/apidocs/"`, após a URL criada pelo sistema 

## API de Chamados com Persistência em Banco de Dados

API RESTful desenvolvida em Python com **Flask**, **SQLite** e documentação interativa via **Swagger (Flasgger)** para gerenciamento de chamados de suporte técnico (CRUD completo), criada como atividade da disciplina de Programação WEB.

---

## Tecnologias Utilizadas

* **Python 3.12+**
* **Flask** (framework web)
* **Flasgger** (documentação Swagger UI)
* **SQLite3** (banco de dados relacional)
* **uv** (gerenciador de pacotes e ambientes virtuais)
* **VsCode** (Editor de Código) ou utilize o próprio **Codespace** no GitHub
* **SQLite Viewer** (extenção no **VsCode**)
---

## Pré-requisitos

Antes de começar, certifique-se de ter instalado em sua máquina:

* [Git](https://git-scm.com)
* [uv](https://astral.sh) (ou Python 3.12+ com `pip`)
* [VsCode](https://code.visualstudio.com/)

---

## Como Executar o Projeto

### 1. Clonar o repositório(Caso use o VsCode)

```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd chamados-ads
```

### 2. Instalar as dependências

Instalação do **uv**:

```bash
uv sync
```


### 3. Inicializar o banco de dados

*(Caso o seu arquivo `db.py` possua o comando CLI `init-db` registrado no Flask, execute antes de iniciar pela primeira vez):*

```bash
uv run flask --app app init-db
```

### 4. Iniciar o servidor

```bash
uv run flask --app app run --debug
```

A API estará disponível em: `http://127.0.0.1:5000`

---

## Documentação e Testes (Swagger UI)

Com o servidor em execução, acesse a interface interativa do Swagger no navegador para visualizar e testar todas as rotas:

`http://127.0.0.1:5000/apidocs`

No Codespace use:

`http://127.0.0.1:5000/apidocs/`

## Acesso a planilha do Banco de Dados

Para ter acesso a planilha do Banco de Dados, use a extensão SQLite Viewer do arquivo "chamados_sqlite"

---

## Endpoints Disponíveis

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está ativa |
| `GET` | `/chamados` | Lista todos os chamados cadastrados |
| `GET` | `/chamados/<id>` | Busca um chamado específico pelo ID |
| `POST` | `/chamados` | Cria um novo chamado |
| `PUT` | `/chamados/<id>` | Atualiza os dados de um chamado existente |
| `DELETE` | `/chamados/<id>` | Remove um chamado pelo ID |

CRUD Completo - Create, Read, Update, Delete

### Exemplo de corpo JSON (`POST /chamados`)

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede",
  "solicitante": "Ana",
  "prioridade": "Media"
}
```

Nota* - O Ambiente Virtual está nomeado com o nome do presente repositório
