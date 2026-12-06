## 1 - Listagem sem registros	
Ao iniciar a rota listar_chamados() sem a criação previa de um chamado, a mesma retornou o código 200 e uma lista vazia []. O resultado foi o esperado

<img width="1920" height="226" alt="Captura de Tela (2)" src="https://github.com/user-attachments/assets/017d6a20-6ddc-4386-8ea4-66837ebf6e93" />


## 2	Cadastrar dois chamados diferentes	201 em ambos, com IDs distintos e status inicial aberto.
Ao usar a rota create_chamados() a mesma retornou o codigo 201 e os chamados criados, com IDs diferentes e o status inicial como "aberto". O resultado foi o esperado.

<img width="1920" height="339" alt="Captura de Tela (19)" src="https://github.com/user-attachments/assets/f0d26285-63c3-4db1-8ebe-23b457b1debd" />

<img width="1920" height="390" alt="Captura de Tela (3)" src="https://github.com/user-attachments/assets/291bfae4-bceb-4666-be96-265e8954d185" />

## 3	Listar os chamados	Os dois registros cadastrados.
Ao usar a rota listar_chamados() após a criação de um chamado, a mesma retornou o codigo 200 e a lista com os chamados criados. O resultado foi o esperado

<img width="1920" height="504" alt="Captura de Tela (4)" src="https://github.com/user-attachments/assets/71ba0016-aa56-482e-8d06-562d55ed5c0f" />


## 4	Consultar cada chamado pelo ID 200 e os dados correspondentes.
Ao usar a rota get_chamado_by_ID() a mesma retornou cada chamado pelo seu numero de ID, com o código 200. O resultado foi o esperado

<img width="1201" height="207" alt="Captura de Tela (7)" src="https://github.com/user-attachments/assets/cf305c37-41af-4f8a-9567-fab8b0b1abbb" />

<img width="1920" height="250" alt="Captura de Tela (8)" src="https://github.com/user-attachments/assets/5179616f-9c40-4d02-8b6f-b6018724da83" />

<img width="1920" height="1030" alt="Captura de Tela (9)" src="https://github.com/user-attachments/assets/4852a03c-7547-4c28-86e2-c56c8b51c7fd" />


## 5	Atualizar o primeiro chamado	200, mesmo ID e campos atualizados.
Ao usar a rota update_chamado(), inserindo o ID = 1 para a escolha da mudança e a posterior atualização do chamado, a mesma retornou o código 200 e o chamado correspondente com suas alterações. O resultado foi o esperado

<img width="1920" height="909" alt="Captura de Tela (10)" src="https://github.com/user-attachments/assets/920ece25-2309-4504-b152-454b858fa3cf" />

<img width="1920" height="321" alt="Captura de Tela (11)" src="https://github.com/user-attachments/assets/8772fca9-80d6-4937-a756-8a4b30c675e0" />

## 6	Consultar os dois chamados novamente	Primeiro atualizado e segundo preservado.
Ao usar a rota get_chamado_by_ID() após a alteração do primeiro chamado, a mesma retornou os dois chamados criados com o de ID = 1 atualizado. O resultado foi o esperado

<img width="1920" height="425" alt="Captura de Tela (12)" src="https://github.com/user-attachments/assets/73c52385-37cd-4d22-8ab3-07daa61ea7c2" />

## 7	Excluir o primeiro chamado	204, sem corpo.
Ao usar a rota delete_chamado() a mesma excluiu o chamado de ID = 1, retornando o código 204. O resultado foi o esperado

<img width="1920" height="495" alt="Captura de Tela (13)" src="https://github.com/user-attachments/assets/509f4d2a-c521-48a6-9491-fd6b361fa02f" />

<img width="1842" height="485" alt="Captura de Tela (14)" src="https://github.com/user-attachments/assets/ddd29fa7-be11-4523-9d8c-fe25e70b826d" />


## 8	Consultar o chamado excluído	404 e mensagem JSON informando que não foi encontrado.
Ao usar a rota get_chamado_by_ID(), a mesma enviou o codigo 404 e a mensagem "Chamado não encontrado". O resultado foi o esperado

<img width="1920" height="897" alt="Captura de Tela (15)" src="https://github.com/user-attachments/assets/e10ad284-571a-4be0-bb82-233e408fdfa6" />


## 9	Listar novamente	Apenas o segundo chamado.
Ao usar a rota listar_chamados(), a mesma retornou apenas o chamado de ID = 2. O resultado foi o esperado

<img width="1920" height="383" alt="Captura de Tela (16)" src="https://github.com/user-attachments/assets/731355c4-df1d-45a6-bb47-eaee116c018f" />


## 10	Atualizar e excluir um ID inexistente	404 em ambas as operações, sem alterar os registros existentes.

Ao utilizar a rota update_chamado(), a mesma retornou o codigo 404 e a mensagem "Chamado não encontrado". O resultado foi o esperado

<img width="1920" height="281" alt="Captura de Tela (17)" src="https://github.com/user-attachments/assets/924f87da-866f-469c-bb35-32c19a2456e1" />

Ao utilizar a rota delete_chamado(), a mesma retornou o codigo 404 e a mensagem "Chamado não encontrado". O resultado foi o esperado

<img width="1920" height="214" alt="Captura de Tela (18)" src="https://github.com/user-attachments/assets/5536960f-640e-43ec-82d7-08c7424cc383" />
