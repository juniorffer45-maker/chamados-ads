# chamados-ads

## Nome do Aluno: 
Aldemir Ferreira da Silva Júnior | Matricula: 2025012892


## Objetivo do Projeto: 
Construir e criar uma de API que atue com a função de Chamados de Suporte.


## Como executar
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

No VsCode, após a URL, digite `"/apidocs"`

Para ter acesso ao registro dos testes manuais, clique em TESTES.md, no presente repositorio

Nota* - O Ambiente Virtual está nomeado com o nome do presente repositório
