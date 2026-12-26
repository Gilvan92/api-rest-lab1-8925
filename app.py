from flask import Flask, jsonify, request

app = Flask(__name__)

DEVICE_ID = "8925"

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "device_id": DEVICE_ID
    }), 200

@app.route("/clientes/<int:uid>", methods=["PUT"])
def atualizar_cliente(uid):
    dados = request.get_json(silent=True)

    if not dados or "nome" not in dados:
        return jsonify({
            "erro": "Campo nome obrigatorio",
            "device_id": DEVICE_ID
        }), 400

    return jsonify({
        "mensagem": "Dados recebidos com sucesso",
        "id": uid,
        "nome": dados["nome"],
        "device_id": DEVICE_ID
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
