import requests
from flask import Flask, jsonify

app = Flask(__name__)

API_KEY = "123456"

@app.route("/pedido")
def criar_pedido():

    headers = {
        "Authorization": API_KEY
    }

    resposta = requests.get(
        "http://estoque:5001/estoque",
        headers=headers
    )

    estoque = resposta.json()

    return jsonify({
        "pedido": 1,
        "status": "Pedido criado",
        "estoque": estoque
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)