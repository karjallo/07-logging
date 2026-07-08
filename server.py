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

@app.route('/logs', methods=['GET', 'POST'])

def consulta():
    if request.method == "GET":
        return jsonify("lista de logs")

    elif request.method == "POST":
        headers = request.headers
        nombre = headers.get("name")
        token = headers.get("token")
        if (validar_token(token, nombre)):
            return jsonify(respuesta)
        else:
            return jsonify("token invalido, anda palla bobo")

    else:
        return jsonify('''
                       Para enviar un log, utilizar metodo POST
                       Para ver los logs, utilizar metodo GET
                       Para stats hacer un request GET en {URL_BASE}/stats
                       ''')



if __name__ == '__main__':
    app.run()

