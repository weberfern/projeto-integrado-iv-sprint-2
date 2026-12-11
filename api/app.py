from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)

swagger_config = {
    "headers": [],
    "specs": [
        {
            "endpoint": 'apispec_1',
            "route": '/apispec_1.json',
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
}

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API Feira Conectada — Projeto Integrado IV (UFCA)",
        "description": "API RESTful para gerenciamento e consulta de feiras agroecológicas locais.",
        "version": "1.0.0",
    },
    "basePath": "/",
    "schemes": ["http"],
}

swagger = Swagger(app, config=swagger_config, template=swagger_template)

# Armazenamento em memória para o MVP (dados de exemplo)
feiras = [
    {
        "id": 1,
        "nome": "Feira da Glória",
        "cidade": "Juazeiro do Norte",
        "endereco": "Av. Padre Cícero - Centro",
        "horario": "Sábados, 06:00 - 13:00",
        "ativa": True,
    },
    {
        "id": 2,
        "nome": "Feira Agroecológica do Crato",
        "cidade": "Crato",
        "endereco": "Praça Siqueira Campos - Centro",
        "horario": "Quartas, 06:00 - 12:00",
        "ativa": True,
    },
]
proximo_id = 3


@app.route("/api/feiras", methods=["GET"])
def listar_feiras():
    """
    Lista todas as feiras cadastradas (com filtro opcional por cidade).
    ---
    tags:
      - Feiras
    parameters:
      - name: cidade
        in: query
        type: string
        required: false
        description: Filtra feiras pelo nome da cidade (ex. Juazeiro do Norte, Crato)
    responses:
      200:
        description: Lista de feiras retornada com sucesso
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
              nome:
                type: string
              cidade:
                type: string
              endereco:
                type: string
              horario:
                type: string
              ativa:
                type: boolean
    """
    cidade_filtro = request.args.get("cidade")
    if cidade_filtro:
        resultado = [
            f for f in feiras if cidade_filtro.lower() in f["cidade"].lower()
        ]
        return jsonify(resultado), 200
    return jsonify(feiras), 200


@app.route("/api/feiras", methods=["POST"])
def criar_feira():
    """
    Cadastra uma nova feira na plataforma.
    ---
    tags:
      - Feiras
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - nome
            - cidade
            - endereco
            - horario
          properties:
            nome:
              type: string
              example: "Feira EcoVila"
            cidade:
              type: string
              example: "Juazeiro do Norte"
            endereco:
              type: string
              example: "Praça do Giradouro"
            horario:
              type: string
              example: "Domingos, 07:00 - 12:00"
            ativa:
              type: boolean
              example: true
    responses:
      201:
        description: Feira cadastrada com sucesso
      400:
        description: Dados inválidos ou campos obrigatórios ausentes
    """
    global proximo_id
    dados = request.get_json(silent=True)

    if not dados:
        return jsonify({"erro": "Corpo da requisição deve ser um JSON válido."}), 400

    campos_obrigatorios = ["nome", "cidade", "endereco", "horario"]
    faltantes = [c for c in campos_obrigatorios if not dados.get(c)]
    if faltantes:
        return (
            jsonify(
                {
                    "erro": "Campos obrigatórios ausentes.",
                    "campos_faltantes": faltantes,
                }
            ),
            400,
        )

    nova_feira = {
        "id": proximo_id,
        "nome": dados["nome"].strip(),
        "cidade": dados["cidade"].strip(),
        "endereco": dados["endereco"].strip(),
        "horario": dados["horario"].strip(),
        "ativa": bool(dados.get("ativa", True)),
    }
    feiras.append(nova_feira)
    proximo_id += 1

    return jsonify(nova_feira), 201


@app.route("/api/feiras/<int:feira_id>", methods=["PUT"])
def atualizar_feira(feira_id):
    """
    Atualiza os dados de uma feira existente pelo ID.
    ---
    tags:
      - Feiras
    parameters:
      - name: feira_id
        in: path
        type: integer
        required: true
        description: ID da feira a ser atualizada
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            nome:
              type: string
              example: "Feira da Glória (Atualizada)"
            cidade:
              type: string
              example: "Juazeiro do Norte"
            endereco:
              type: string
              example: "Av. Padre Cícero, 500 - Centro"
            horario:
              type: string
              example: "Sábados, 06:00 - 14:00"
            ativa:
              type: boolean
              example: true
    responses:
      200:
        description: Feira atualizada com sucesso
      400:
        description: JSON inválido
      404:
        description: Feira não encontrada
    """
    feira = next((f for f in feiras if f["id"] == feira_id), None)
    if not feira:
        return jsonify({"erro": f"Feira com id {feira_id} não encontrada."}), 404

    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Corpo da requisição deve ser um JSON válido."}), 400

    for campo in ["nome", "cidade", "endereco", "horario"]:
        if campo in dados and dados[campo]:
            feira[campo] = str(dados[campo]).strip()

    if "ativa" in dados:
        feira["ativa"] = bool(dados["ativa"])

    return jsonify(feira), 200


@app.route("/api/feiras/<int:feira_id>", methods=["DELETE"])
def remover_feira(feira_id):
    """
    Remove uma feira cadastrada pelo ID.
    ---
    tags:
      - Feiras
    parameters:
      - name: feira_id
        in: path
        type: integer
        required: true
        description: ID da feira a ser removida
    responses:
      200:
        description: Feira removida com sucesso
      404:
        description: Feira não encontrada
    """
    global feiras
    feira = next((f for f in feiras if f["id"] == feira_id), None)
    if not feira:
        return jsonify({"erro": f"Feira com id {feira_id} não encontrada."}), 404

    feiras = [f for f in feiras if f["id"] != feira_id]
    return jsonify({"mensagem": f"Feira '{feira['nome']}' removida com sucesso."}), 200

@app.route("/", methods=["GET"])
def index():
    return jsonify({
        "projeto": "Feira Conectada — API RESTful",
        "status": "online",
        "documentacao": "/apidocs/",
        "endpoints": {
            "feiras": "/api/feiras"
        }
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)