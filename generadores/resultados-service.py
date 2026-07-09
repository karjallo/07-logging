import random
import datetime
import requests
import time
import sys

# servicio que envia solo severity INFO que corresponde los resultados de sus
# apuestas, ya sea gano o perdio x monto

TOKEN_VALIDO = "resultados-12345"
URL_BASE = "http://localhost:5000/logs"

def generar_log_resultados():
    cliente_id = random.randint(1000, 9999)
    gano = random.random() > 0.55  # el casino siempre tiene ventaja
    monto = random.choice([100, 200, 500, 1000, 2000])

    if gano:
        ganancia = int(monto * random.choice([1.5, 2, 3, 5]))
        severity = "INFO"
        message = f"Cliente ID:{cliente_id} ganó ${ganancia} en su apuesta"
    else:
        severity = "INFO"
        message = f"Cliente ID:{cliente_id} perdió ${monto} en su apuesta"

    return {
        "timestamp": datetime.datetime.now().isoformat(),
        "service": "resultados-service",
        "severity": severity,
        "message": message
    }

def enviar_log(cantidad):
    i = 0
    while i < cantidad:
        log = generar_log_resultados()
        # en un 90% de las veces envia con token correcto
        es_token_correcto = random.random() > 0.1
        if es_token_correcto:
            header = {"Authorization" : f"Token {TOKEN_VALIDO}"}
        else:
            header = {"Authorization" : f"Token tok-asdasd"}

        respuesta = requests.post(URL_BASE, headers=header, json=log)
        if respuesta.status_code not in [200, 201]:
            print(f"Error {respuesta.status_code}: {respuesta.text}")
        else:
            print("LOG enviado")

        i += 1
        # hacemos que el proceso espere aleatoriamente de 0,1 a 1 segundo con
        # intervalo 0,1
        # time.sleep(random.randint(1, 10)/ 10)

def iniciar():
    cantidad = 500
    if len(sys.argv) > 2:
        try:
            cantidad = int(sys.argv[1])
        except:
            cantidad = 500

    enviar_log(cantidad)

if __name__ == "__main__":
    iniciar()
