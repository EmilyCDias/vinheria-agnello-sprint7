from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/pedido")
def criar_pedido():

    resposta = requests.get(
        "http://127.0.0.1:5001/estoque"
    )

    estoque = resposta.json()

    return jsonify({
        "pedido": 1,
        "status": "Pedido criado",
        "estoque": estoque
    })

if __name__ == "__main__":
    app.run(port=5000)