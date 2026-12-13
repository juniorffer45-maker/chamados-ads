# Testes Tag 3 - CRUD Completo e Implementação do Flasger/Swagger

## 1 - Listagem sem registros	
Ao iniciar a rota listar_chamados() sem a criação previa de um chamado, a mesma retornou o código 200 e uma lista vazia []. O resultado foi o esperado

<img width="1920" height="226" alt="Captura de Tela (2)" src="https://github.com/user-attachments/assets/017d6a20-6ddc-4386-8ea4-66837ebf6e93" />


## 2 - Cadastrar dois chamados diferentes	201 em ambos, com IDs distintos e status inicial aberto.
Ao usar a rota create_chamados() a mesma retornou o codigo 201 e os chamados criados, com IDs diferentes e o status inicial como "aberto". O resultado foi o esperado.

<img width="1920" height="339" alt="Captura de Tela (19)" src="https://github.com/user-attachments/assets/f0d26285-63c3-4db1-8ebe-23b457b1debd" />

<img width="1920" height="390" alt="Captura de Tela (3)" src="https://github.com/user-attachments/assets/291bfae4-bceb-4666-be96-265e8954d185" />

## 3 - Listar os chamados	Os dois registros cadastrados.
Ao usar a rota listar_chamados() após a criação de um chamado, a mesma retornou o codigo 200 e a lista com os chamados criados. O resultado foi o esperado

<img width="1920" height="504" alt="Captura de Tela (4)" src="https://github.com/user-attachments/assets/71ba0016-aa56-482e-8d06-562d55ed5c0f" />


## 4 - Consultar cada chamado pelo ID 200 e os dados correspondentes.
Ao usar a rota get_chamado_by_ID() a mesma retornou cada chamado pelo seu numero de ID, com o código 200. O resultado foi o esperado

<img width="1201" height="207" alt="Captura de Tela (7)" src="https://github.com/user-attachments/assets/cf305c37-41af-4f8a-9567-fab8b0b1abbb" />

<img width="1920" height="250" alt="Captura de Tela (8)" src="https://github.com/user-attachments/assets/5179616f-9c40-4d02-8b6f-b6018724da83" />

<img width="1920" height="1030" alt="Captura de Tela (9)" src="https://github.com/user-attachments/assets/4852a03c-7547-4c28-86e2-c56c8b51c7fd" />


## 5 - Atualizar o primeiro chamado	200, mesmo ID e campos atualizados.
Ao usar a rota update_chamado(), inserindo o ID = 1 para a escolha da mudança e a posterior atualização do chamado, a mesma retornou o código 200 e o chamado correspondente com suas alterações. O resultado foi o esperado

<img width="1920" height="909" alt="Captura de Tela (10)" src="https://github.com/user-attachments/assets/920ece25-2309-4504-b152-454b858fa3cf" />

<img width="1920" height="321" alt="Captura de Tela (11)" src="https://github.com/user-attachments/assets/8772fca9-80d6-4937-a756-8a4b30c675e0" />

## 6 - Consultar os dois chamados novamente	Primeiro atualizado e segundo preservado.
Ao usar a rota get_chamado_by_ID() após a alteração do primeiro chamado, a mesma retornou os dois chamados criados com o de ID = 1 atualizado. O resultado foi o esperado

<img width="1920" height="425" alt="Captura de Tela (12)" src="https://github.com/user-attachments/assets/73c52385-37cd-4d22-8ab3-07daa61ea7c2" />

## 7 - Excluir o primeiro chamado	204, sem corpo.
Ao usar a rota delete_chamado() a mesma excluiu o chamado de ID = 1, retornando o código 204. O resultado foi o esperado


<img width="1920" height="495" alt="Captura de Tela (13)" src="https://github.com/user-attachments/assets/509f4d2a-c521-48a6-9491-fd6b361fa02f" />

<img width="1842" height="485" alt="Captura de Tela (14)" src="https://github.com/user-attachments/assets/ddd29fa7-be11-4523-9d8c-fe25e70b826d" />


## 8 - Consultar o chamado excluído	404 e mensagem JSON informando que não foi encontrado.
Ao usar a rota get_chamado_by_ID(), a mesma enviou o codigo 404 e a mensagem "Chamado não encontrado". O resultado foi o esperado

<img width="1920" height="897" alt="Captura de Tela (15)" src="https://github.com/user-attachments/assets/e10ad284-571a-4be0-bb82-233e408fdfa6" />


## 9 - Listar novamente	Apenas o segundo chamado.
Ao usar a rota listar_chamados(), a mesma retornou apenas o chamado de ID = 2. O resultado foi o esperado

<img width="1920" height="383" alt="Captura de Tela (16)" src="https://github.com/user-attachments/assets/731355c4-df1d-45a6-bb47-eaee116c018f" />


## 10 -	Atualizar e excluir um ID inexistente	404 em ambas as operações, sem alterar os registros existentes.

Ao utilizar a rota update_chamado(), a mesma retornou o codigo 404 e a mensagem "Chamado não encontrado". O resultado foi o esperado

<img width="1920" height="281" alt="Captura de Tela (17)" src="https://github.com/user-attachments/assets/924f87da-866f-469c-bb35-32c19a2456e1" />

Ao utilizar a rota delete_chamado(), a mesma retornou o codigo 404 e a mensagem "Chamado não encontrado". O resultado foi o esperado

<img width="1920" height="214" alt="Captura de Tela (18)" src="https://github.com/user-attachments/assets/5536960f-640e-43ec-82d7-08c7424cc383" />

-------------------------------------------------------------------------------------------------------------------
# Testes Tag 4 - Implentenção do Banco de Dados na API

## 1 - Criação de Chamado e Persistência no Banco de Dados

Após criar um chamado e posteriormente reiniciar a API, o mesmo se manteve salvo no Banco de Dados. Resultado esperado.

<img width="1571" height="650" alt="Captura de Tela (20)" src="https://github.com/user-attachments/assets/e18654ce-96f0-4567-b6d1-197ef4bb45df" />

<img width="1300" height="656" alt="Captura de Tela (21)" src="https://github.com/user-attachments/assets/a3f211af-aa18-4ac4-be19-ac50b8fc9a6c" />

## 2 - Atualização de chamado e Persistência no Banco de Dados

Ao atualizar um chamado e posteriormente reiniciar a API, o chamado alterado se manteve salvo no Banco de Dados. Resultado esperado.

<img width="1562" height="787" alt="Captura de Tela (23)" src="https://github.com/user-attachments/assets/a6565286-a534-4293-9c90-76a2b113f03d" />

<img width="1577" height="793" alt="Captura de Tela (24)" src="https://github.com/user-attachments/assets/c0b09600-ca89-455e-8dd1-760add886873" />

## 3 - Exclusão de chamado e Persistência no Banco de Dados

Ao deletar um chamado e posteriormente reiniciar a API, o mesmo chamado não foi encontrado no Banco de Dados.

<img width="1568" height="797" alt="Captura de Tela (25)" src="https://github.com/user-attachments/assets/d64a8141-862e-43e2-a4df-f09b987a2057" />

<img width="1575" height="799" alt="Captura de Tela (26)" src="https://github.com/user-attachments/assets/d83cbabf-c448-4c2d-9c82-6dbd24831fa7" />

Ao tentar excluir novamente o mesmo chamado, o sistema retornou o código "404". Resultado esperado.

<img width="817" height="118" alt="Captura de Tela (27)" src="https://github.com/user-attachments/assets/f8349e92-a256-4a4b-aa4f-1abbcf9e36e0" />

## 4 - Checagem geral do Banco de Dados com mais de um chamado

Ao criar, buscar e atualizar novos chamados, todos os chamados feitos anteriormente permaneceram inalterados. Resultado esperado.

<img width="1568" height="767" alt="Captura de Tela (28)" src="https://github.com/user-attachments/assets/ef11f959-fa5b-4bf4-a300-acfb64a2a7cb" />

## 5 - Busca, Atualização e Exclusão de chamados inexistentes

Ao buscar um chamado inexistente, o sistema retornou o código "404". Resultado esperado.

<img width="1575" height="1084" alt="Captura de Tela (29)" src="https://github.com/user-attachments/assets/d6b44c06-4fb2-41c9-9287-bfc8935a714f" />

Ao atualizar um chamado inexistente, o sistema retornou o código "404". Resultado esperado.

<img width="1564" height="723" alt="Captura de Tela (30)" src="https://github.com/user-attachments/assets/c3fe1b5a-6431-43ad-94ea-5dcce55ec7dd" />

<img width="1566" height="321" alt="Captura de Tela (31)" src="https://github.com/user-attachments/assets/70543d2e-34f9-4b3e-9490-067c2b0271e0" />

Ao deletar um chamado inexistente, o sistema retornou o código "404". Resultado esperado.

<img width="1575" height="1064" alt="Captura de Tela (32)" src="https://github.com/user-attachments/assets/1384d7f1-f39c-41d7-bc71-d28e46366b8d" />


