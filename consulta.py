import requests
from datetime import datetime


# url base
BASE_URL = "http://localhost:5000/logs"
# header con autenticacion
HEADER = {"Authorization": "Token consultas-12345"}

def obtener_fecha_valida(variable_fecha):
    fecha = input(f"{variable_fecha} (formato YYYY-MM-DD HH:MM:SS o Enter para omitir): ")
    # si se ingreso enter, returnar vacio
    if not fecha:
        return None
    try:
        #tratar de convertir lo escrito al formato correcto
        dt = datetime.strptime(fecha, "%Y-%m-%d %H:%M:%S")
        # Retorna en formato iso
        return dt.isoformat()
    # en caso de incorrecto, simplemente se omite
    except ValueError:
        print("Formato incorrecto, filtro omitido")
        return None

def consulta_personalizada():
    params = {}
    # pedir parametros
    # timestamp
    timestamp_start = obtener_fecha_valida("Timestamp start")
    if timestamp_start:
        params['timestamp_start'] = timestamp_start

    timestamp_end = obtener_fecha_valida("Timestamp end")
    if timestamp_end:
        params['timestamp_end'] = timestamp_end

    # received_at
    received_at_start = obtener_fecha_valida("Received at start")
    if received_at_start:
        params['received_at_start'] = received_at_start

    received_at_end = obtener_fecha_valida("Received at end")
    if received_at_end:
        params['received_at_end'] = received_at_end

    # service
    service = input("Servicio (dejar vacío para omitir): ")
    if service:
        params['service'] = service

    # severity
    severity = input("Severidad (dejar vacío para omitir): ")
    if severity:
        params['severity'] = severity

    # limit
    limit = input("Límite (dejar vacío para omitir): ")
    if limit:
        params['limit'] = limit

    # el argumento params espera un diccionario
    response = requests.get(BASE_URL, headers=HEADER, params=params)

    print(f"URL final generada: {response.url}")
    print(f"Respuesta: {response.json()}")


def consulta_predeterminada():
    consulta_a_realizar = input("""
    Cual consulta quiere realizar?:
    1 - servicio apuestas-service con limite de 10 resultados
    2 - servicio verificacion-service con severidad ERROR con limite 10
    3 - severidad WARNING sin limite definido
    """)

    if consulta_a_realizar not in ["1", "2", "3"]:
        print("no presiono ningun numero valido")
        return

    if consulta_a_realizar == "1":
        params = {"service": "apuestas-service",
                  "limit": "10"}

    if consulta_a_realizar == "2":
        params = {"service": "verificacion-service",
                  "severity": "ERROR",
                  "limit": "10"}

    if consulta_a_realizar == "3":
        params = {"severity": "WARNING"}

    response = requests.get(BASE_URL, headers=HEADER, params=params)

    print(f"URL final generada: {response.url}")
    print(f"Respuesta: {response.json()}")

def consulta():
    while True:
        i = input("""
            1 - Quiere realizar una consulta personalizada
            2 - Quiere realizar una consulta predeterminada
            """)

        if i not in ["1", "2"]:
            print("incorrecto")
            pass

        elif i == "1":
            consulta_personalizada()
            break
        else:
            consulta_predeterminada()
            break

if __name__ == "__main__":
    consulta()
