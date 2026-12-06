## 1 - Listagem sem registros	
Ao iniciar a rota listar_chamados() sem a criação previa de um chamado, a mesma retornou uma lista vazia []


## 2	Cadastrar dois chamados diferentes	201 em ambos, com IDs distintos e status inicial aberto.
Ao usar a rota create_chamados() a mesma retornou o codigo 201 e os chamados criados, com IDs diferentes e o status inicial como "aberto"

## 3	Listar os chamados	Os dois registros cadastrados.
Ao usar a rota listar_chamados() após a criação de um chamado, a mesma retornou o codigo 200 e a lista com os chamados criados

## 4	Consultar cada chamado pelo ID 200 e os dados correspondentes.
Ao usar a rota get_chamado_by_ID() a mesma retornou cada chamado pelo seu numero de ID

## 5	Atualizar o primeiro chamado	200, mesmo ID e campos atualizados.
Ao usar a rota update_chamado(), inserindo o ID = 1 para a escolha da mudança e a posterior atualização do chamado, a mesma retornou o código 200 e o chamado correspondente com suas alterações

## 6	Consultar os dois chamados novamente	Primeiro atualizado e segundo preservado.
Ao usar a rota get_chamado_by_ID() após a alteração do primeiro chamado, a mesma retornou os dois chamados criados com o de ID = 1 atualizado

## 7	Excluir o primeiro chamado	204, sem corpo.
Ao usar a rota delete_chamado() a mesma excluiu o chamado de ID = 1

## 8	Consultar o chamado excluído	404 e mensagem JSON informando que não foi encontrado.
Ao usar a rota get_chamado_by_ID(), a mesma enviou o codigo 404 e a mensagem "Chamado não encontrado"

## 9	Listar novamente	Apenas o segundo chamado.
Ao usar a rota listar_chamados(), a mesma retornou apenas o chamado de ID = 2

## 10	Atualizar e excluir um ID inexistente	404 em ambas as operações, sem alterar os registros existentes.
Ao utilizar a rota update_chamado(), a mesma retornou o codigo 404 e a mensagem "Chamado não encontrado"

Ao utilizar a rota delete_chamado(), a mesma retornou o codigo 404 e a mensagem "Chamado não encontrado"
