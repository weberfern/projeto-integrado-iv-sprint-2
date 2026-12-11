# 🎯 Projeto Integrado IV - Entregável Parcial 2 (EP2): API RESTful com Python/Flask e Swagger

Universidade Federal do Cariri (UFCA)  
Análise e Desenvolvimento de Sistemas (ADS)  
Disciplina: Projeto Integrado IV [ADS0039]  
Disciplina Integrada: Programação para WEB<br>
Professor: Prof. Allysson Allex Araújo[cite: 14]

---

## 👥 Equipe

| Nome | Matrícula |
| --- | --- |
| Iago Ronan Almino Oliveira | 2025012453 |
| Jefferson Rodrigues de Oliveira | 2025013432 |
| Lucas Gabriel Correia Gonçalves | 2025013479 |
| Luiz Filipy Soares da Silva | 2025013503 |
| Marcelo dos Santos Alves | 2023010825 |
| Weber Fernandes da Silva | 2025019356[cite: 11] |

---

## 🔗 Navegação entre sprints

- **Sprint 1 (EP1) — Integração Contínua com GitHub Actions:** [Acessar o repositório da Sprint 1](https://github.com/weberfern/Projeto-Integrado-IV)
- **Sprint 2 (EP2) — API RESTful com Python/Flask e Swagger:** repositório atual.

---

## 🌐 Visão Geral do Projeto

Este repositório contém a **API RESTful** da plataforma **Feira Conectada**, desenvolvida em **Python** com **Flask** e documentada interativamente com **Flasgger (Swagger UI)** no âmbito da disciplina integrada de Programação para WEB[cite: 14].

A API tem como objetivo centralizar e padronizar a consulta e o gerenciamento de feiras agroecológicas locais por meio de endpoints RESTful estruturados, troca de dados em JSON e validação de requisições.

### Rotas e Recursos Implementados

* **Status da API (`GET /`)**: Retorna informações básicas do serviço, status de execução e caminhos de acesso à documentação e aos endpoints principais.
* **Listar Feiras (`GET /api/feiras`)**: Retorna todas as feiras cadastradas (`200 OK`) e suporta filtro opcional por query string (`?cidade=Juazeiro do Norte` ou `?cidade=Crato`).
* **Cadastrar Feira (`POST /api/feiras`)**: Cria um novo registro de feira a partir de um payload JSON (`201 Created`), validando o corpo da requisição e os campos obrigatórios `nome`, `cidade`, `endereco` e `horario` (`400 Bad Request` quando inválidos ou ausentes).
* **Atualizar Feira (`PUT /api/feiras/<int:feira_id>`)**: Atualiza parcial ou totalmente os campos de uma feira existente identificada pelo ID (`200 OK`, `400 Bad Request` em JSON inválido ou `404 Not Found` quando o ID não existe).
* **Remover Feira (`DELETE /api/feiras/<int:feira_id>`)**: Remove uma feira cadastrada pelo ID (`200 OK` com mensagem de confirmação ou `404 Not Found` quando o ID não existe).

---

## 📚 Documentação da API

A documentação interativa da API RESTful do **Feira Conectada** é gerada automaticamente com **Flasgger (Swagger UI)**:

* **Documentação Interativa (Swagger UI):** [http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/)
* **Especificação OpenAPI (JSON):** [http://127.0.0.1:5000/apispec_1.json](http://127.0.0.1:5000/apispec_1.json)

Na interface do Swagger UI, cada endpoint exibe os parâmetros aceitos, o esquema do corpo (body) JSON e os códigos de resposta HTTP (`200`, `201`, `400`, `404`), permitindo testar as requisições diretamente no navegador.

---

## ▶️ Como Executar Localmente

Siga o passo a passo abaixo para instalar as dependências e iniciar o servidor da API na sua máquina:

1. **Clone o repositório e acesse a pasta `api/`:**

```bash
git clone https://github.com/weberfern/projeto-integrado-iv-sprint-2.git
cd projeto-integrado-iv-sprint-2/api
```

2. **Crie e ative um ambiente virtual Python:**

```bash
python -m venv .venv
```

* **Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

* **Windows (CMD):**

```cmd
.venv\Scripts\activate.bat
```

* **Linux / macOS / Git Bash:**

```bash
source .venv/bin/activate
```

3. **Instale as dependências do projeto:**

```bash
pip install -r requirements.txt
```

4. **Inicie o servidor Flask:**

```bash
python app.py
```

O servidor ficará disponível em `[http://127.0.0.1:5000](http://127.0.0.1:5000)` (e `http://localhost:5000`). Para encerrar a execução, pressione `Ctrl + C` no terminal.

---

## 🧪 Como Testar a API

Você pode testar todas as rotas da API de forma simples usando qualquer uma das abordagens abaixo:

1. **Pelo navegador (Swagger UI):**
   * Com o servidor rodando, acesse [http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/).
   * Expanda a rota desejada (`GET /api/feiras`, `POST /api/feiras`, `PUT /api/feiras/{feira_id}` ou `DELETE /api/feiras/{feira_id}`).
   * Clique em **Try it out**, informe os parâmetros ou o JSON de entrada (quando aplicável) e clique em **Execute**.
   * Verifique o código de status HTTP (`Response code`) e o corpo retornado (`Response body`).

2. **Pelo terminal (`curl`):**
   * Execute os comandos de exemplo listados na próxima seção para validar listagem, criação, atualização, remoção e cenários de erro (`400` e `404`).

3. **Por clientes HTTP (Postman, Insomnia ou REST Client):**
   * Aponte para `[http://127.0.0.1:5000/api/feiras](http://127.0.0.1:5000/api/feiras)`, defina o cabeçalho `Content-Type: application/json` nas requisições `POST` e `PUT` e envie corpos JSON válidos.

---

## 💻 Exemplos de Requisição e Resposta

### 1. Listar feiras (`GET /api/feiras`)

**Requisição:**

```bash
curl -X GET "http://127.0.0.1:5000/api/feiras"
```

**Resposta (`200 OK`):**

```json
[
  {
    "ativa": true,
    "cidade": "Juazeiro do Norte",
    "endereco": "Av. Padre Cícero - Centro",
    "horario": "Sábados, 06:00 - 13:00",
    "id": 1,
    "nome": "Feira da Glória"
  },
  {
    "ativa": true,
    "cidade": "Crato",
    "endereco": "Praça Siqueira Campos - Centro",
    "horario": "Quartas, 06:00 - 12:00",
    "id": 2,
    "nome": "Feira Agroecológica do Crato"
  }
]
```

### 2. Cadastrar nova feira (`POST /api/feiras`)

**Requisição:**

```bash
curl -X POST "http://127.0.0.1:5000/api/feiras" \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "Feira EcoVila",
    "cidade": "Juazeiro do Norte",
    "endereco": "Praça do Giradouro",
    "horario": "Domingos, 07:00 - 12:00",
    "ativa": true
  }'
```

**Resposta (`201 Created`):**

```json
{
  "ativa": true,
  "cidade": "Juazeiro do Norte",
  "endereco": "Praça do Giradouro",
  "horario": "Domingos, 07:00 - 12:00",
  "id": 3,
  "nome": "Feira EcoVila"
}
```

**Resposta em caso de campo obrigatório ausente (`400 Bad Request`):**

```json
{
  "campos_faltantes": [
    "horario"
  ],
  "erro": "Campos obrigatórios ausentes."
}
```

### 3. Atualizar feira existente (`PUT /api/feiras/1`)

**Requisição:**

```bash
curl -X PUT "http://127.0.0.1:5000/api/feiras/1" \
  -H "Content-Type: application/json" \
  -d '{
    "horario": "Sábados, 06:00 - 14:00",
    "ativa": true
  }'
```

**Resposta (`200 OK`):**

```json
{
  "ativa": true,
  "cidade": "Juazeiro do Norte",
  "endereco": "Av. Padre Cícero - Centro",
  "horario": "Sábados, 06:00 - 14:00",
  "id": 1,
  "nome": "Feira da Glória"
}
```

### 4. Remover feira (`DELETE /api/feiras/3`)

**Requisição:**

```bash
curl -X DELETE "http://127.0.0.1:5000/api/feiras/3"
```

**Resposta (`200 OK`):**

```json
{
  "mensagem": "Feira 'Feira EcoVila' removida com sucesso."
}
```

**Resposta quando o ID não existe (`404 Not Found`):**

```json
{
  "erro": "Feira com id 999 não encontrada."
}
```

---

## 🎓 Componente Extensionista: Possíveis usos da nossa API

### O que é e o que ela resolve?
A API RESTful da **Feira Conectada** é uma interface de programação desenvolvida em Python com Flask que centraliza e padroniza o cadastro, a consulta, a atualização e a remoção de informações sobre feiras agroecológicas locais por meio de rotas HTTP (`GET`, `POST`, `PUT` e `DELETE`) e respostas em JSON. Em muitos contextos locais, a divulgação de dias, horários, endereços e status de funcionamento das feiras ainda depende de avisos dispersos ou informais, o que dificulta tanto a organização de quem coordena quanto o acesso rápido de quem busca alimentos frescos.

### Como ela pode ajudar pessoas e negócios do mundo real?
Para estudantes, empreendedores locais, associações de agricultores familiares ou equipes responsáveis por feiras comunitárias e pequenos negócios de alimentação saudável, a API funciona como uma base de dados acessível e padronizada para alimentar portais web, painéis de gestão ou aplicativos. Uma associação de produtores rurais ou organização de feira no Cariri (como em Juazeiro do Norte ou Crato), por exemplo, pode consultar feiras ativas com `GET /api/feiras`, cadastrar novas feiras com `POST /api/feiras`, ajustar horários ou disponibilidade com `PUT /api/feiras/<id>` e remover registros encerrados com `DELETE /api/feiras/<id>`.

O impacto prático dessa solução para a comunidade e para quem está aprendendo a desenvolver sistemas está em três pontos fundamentais:

1. **Acesso Mais Simples à Informação Local:** Facilita que moradores e consumidores encontrem onde e quando as feiras funcionam, aproximando o público de produtos frescos e da agricultura familiar.
2. **Organização e Visibilidade para Pequenos Negócios:** Ajuda produtores rurais, associações e iniciativas locais a manterem dados atualizados em um único ponto, reduzindo falhas de comunicação e ampliando o alcance de suas feiras.
3. **Conexão Prática com Problemas Reais:** Mostra a estudantes de ADS da UFCA e à comunidade como uma API RESTful simples, bem documentada e testável pode ser aplicada a demandas concretas do cotidiano local.

---

## 📁 Estrutura do Repositório

```text
📦 Projeto-Integrado-IV
 ┣ 📂 api
 ┃ ┣ 📜 app.py            # API RESTful em Flask com documentação Swagger
 ┃ ┗ 📜 requirements.txt  # Dependências Python da API
 ┣ 📂 css
 ┃ ┗ 📜 style.css         # Folha de estilos da interface web
 ┣ 📂 img                 # Imagens e recursos visuais
 ┣ 📂 js
 ┃ ┗ 📜 script.js         # Scripts de interatividade
 ┣ 📂 paginas             # Páginas complementares
 ┣ 📜 index.html          # Página principal
 ┗ 📜 README.md           # Documentação do projeto
```