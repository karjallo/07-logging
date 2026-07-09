import datetime
from flask import Flask, request, jsonify
import sqlite3

TOKEN_VALIDOS = {
        "apuestas-service": "apuestas-12345",
        "billetera-service": "billetera-12345",
        "resultados-service": "resultados-12345",
        "verificiacion-service": "verificacion-12345",
        "consultas": "consultas-12345"
        }
app = Flask(__name__)

def validar_token(auth):
    if not auth:
        return False
    # como el auth es Token {token}, parsear segundo dato
    lista = auth.split(" ")
    # asegurarse de que en caso que tenga mas de 2 palabras, tambier sea erroneo
    if len(lista) != 2 or lista[0] != "Token":
        return False

    #.values crea una lista de los values del diccionario token validos
    if lista[1] in TOKEN_VALIDOS.values():
        return True

def conectar_db():
    conn = sqlite3.connect('logs.db')
    # para poder pasar a formato json es necesaria esta config
    conn.row_factory = sqlite3.Row
    # activamos WAL write ahead logging, pudiendo asi realizar consultas
    # mientras se sigue escribiendo la base de datos (no concurrencia de
    # escritura, solo escritura-lectura)
    conn.execute("PRAGMA journal_mode=WAL")
    return conn

def inicializar_db():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            service TEXT,
            severity TEXT,
            message TEXT,
            received_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

def cargar_db(lista_logs):
    received_at = datetime.datetime.now().isoformat()
    conn = conectar_db()
    cursor = conn.cursor()

    # como tenemos una lista de logs, recorrer lista y cargar de forma
    # parametrizada
    for log in lista_logs:
        cursor.execute(
            'INSERT INTO logs (timestamp, service, severity, message, received_at) VALUES (?, ?, ?, ?, ?)',
            (log.get('timestamp'), log.get('service'), log.get('severity'), log.get('message'), received_at)
        )
    conn.commit()
    conn.close()


@app.route('/logs', methods = ['POST'])
def obtener_logs():
    #obtener header auth para validar
    headers = request.headers
    auth = headers.get("Authorization")
    # si no es valido el header mandar mensaje y error http no autorizado
    if not validar_token(auth):
        return jsonify({"error" : "token invalido, anda palla bobo"}), 401

    datos = request.get_json()
    # si esta vacio o el formato no es correcto
    if not datos:
        return jsonify({"error": "No enviaste nada o no enviaste en formato json"}), 400

    # en el caso de que mas de un log sea enviado como una lista de diccionarios
    # hay que considerar que siempre envia una lista y cuando no, hacemos una lista
    if isinstance(datos, dict):
        lista_logs = [datos]
    elif isinstance(datos, list):
        lista_logs = datos

    cargar_db(lista_logs)
    return jsonify({"mensaje" : "Se realizo correctamente la carga del log"}), 201


@app.route('/logs', methods=['GET'])
def consulta():
    # extraemos el elemento value del key Authorization del header
    # y realizamos la comprobacion
    auth = request.headers.get("Authorization")
    # si no corresponde le preguntamos quien sos y enviamos status code no autorizado
    if not validar_token(auth):
        return jsonify({"error": "quien sos bro?"}), 401

    # Extraer los datos que fueron colocados como parametros
    timestamp_start = request.args.get("timestamp_start")
    timestamp_end = request.args.get("timestamp_end")
    received_at_start = request.args.get("received_at_start")
    received_at_end = request.args.get("received_at_end")
    service = request.args.get("service")
    severity = request.args.get("severity")
    limit = request.args.get("limit")

    # tener la consulta basica si no nos pasa ningun parametro, enviar toda la db
    query = "SELECT * FROM logs WHERE 1=1"
    # lista vacia para agregar los parametros utilizados, se utilizara
    # posteriormente para brindar los datos parametrizados en la consutlta
    parametros = []

    if timestamp_start:
        query += " AND timestamp >= ?"
        parametros.append(timestamp_start)

    if timestamp_end:
        query += " AND timestamp <= ?"
        parametros.append(timestamp_end)

    if received_at_start:
        query += " AND received_at >= ?"
        parametros.append(received_at_start)

    if received_at_end:
        query += " AND received_at <= ?"
        parametros.append(received_at_end)

    if service:
        query += " AND service == ?"
        parametros.append(service)

    if severity:
        query += " AND severity == ?"
        parametros.append(severity)

    # para que sea mas ordenado mandamos por id ya que seria el orden
    # de carga ya que es autoincremental
    query += " ORDER BY id DESC"

    # una vez finalizados los parametros hacemos el limit
    query += " LIMIT ?"
    if limit:
        parametros.append(limit)
    # por defecto para que no sea tanto texto mandamos 100
    else:
        parametros.append(100)


    #conectamos a db
    conn = conectar_db()
    cursor = conn.cursor()
    # realizamos la consulta de forma parametrizada
    cursor.execute(query, parametros)
    logs = cursor.fetchall()
    # cerramos conexion
    conn.close

    # logs es una lista de tuplas que nos trae la db, pasar a json
    # tenemos que hacer que cada tupla sea un diccionario
    # como la tupla de valores, representan los values, para acceder a los keys
    # o nombres de columna, debemos configurar db con sqlite3.row
    # haciendo que el fetchall traiga una lista de objetos sqlite3.Row que
    # contienen las claves y valores, y dict convierte el objeto a diccionario
    logs_procesados = []
    for log in logs:
        logs_procesados.append(dict(log))

    return jsonify({ "logs": logs_procesados })



if __name__ == '__main__':
    inicializar_db()
    app.run(debug=True)

