from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route("/api/resumo", methods=["GET"])
def obter_resumo():
    try:
        with open("resumo-pipeline-8925.json", "r", encoding="utf-8") as arquivo:
            resumo = json.load(arquivo)
        return jsonify(resumo), 200
    except FileNotFoundError:
        return jsonify({
            "erro": "Resumo do pipeline nao encontrado",
            "device_id": "8925"
        }), 404

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "device_id": "8925"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
