import time
from flask import Flask, request, jsonify
from config import TOKENS

app = Flask(__name__)

def validar_token(token, nombre_servicio):
    if TOKENS[nombre_servicio] == token:
        return True
    else:

        return False

respuesta = "asd"

@app.route('/logs', methods=['GET'])
def consulta():
    return jsonify("lista de logs")

@app.route('/logs', methods = ['POST'])
def obtener_logs():
    headers = request.headers
    nombre = headers.get("name")
    token = headers.get("token")
    if (validar_token(token, nombre)):
        return jsonify(respuesta)
    else:
        # ver para enviar un codigo de respuesta distinto a 200
        return jsonify("token invalido, anda palla bobo")


if __name__ == '__main__':
    app.run()

