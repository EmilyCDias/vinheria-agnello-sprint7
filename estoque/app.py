from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/estoque")
def consultar_estoque():
    return jsonify({
        "produto": "Vinho Tinto Reserva",
        "quantidade": 15
    })

if __name__ == "__main__":
    app.run(port=5001)