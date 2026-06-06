from flask import Flask, jsonify, request

app = Flask(__name__)

API_KEY = "123456"

@app.route("/estoque")
def consultar_estoque():

    token = request.headers.get("Authorization")

    if token != API_KEY:
        return jsonify({"erro": "Não autorizado"}), 401

    return jsonify({
        "produto": "Vinho Tinto Reserva",
        "quantidade": 15
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)