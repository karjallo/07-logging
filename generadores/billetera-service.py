import random
import datetime
import requests
import time
import sys

# servicio que envia logs con severidad INFO o ERROR en un 25% de los casos, los
# logs corresponden a las cargas o extraccion de dinero realizadas a sus cuentas

TOKEN_VALIDO = "billetera-12345"
URL_BASE = "http://localhost:5000/logs"

def generar_log_billetera():
    cliente_id = random.randint(1000, 9999)
    tipo = random.choice(["carga", "retiro"])
    monto = random.choice([500, 1000, 2500, 5000, 10000, 20000])

    if tipo == "carga":
        mensajes_ok = [
            f"Cliente ID:{cliente_id} cargo ${monto} a su cuenta",
            f"Deposito de ${monto} confirmado para cliente ID:{cliente_id}",
        ]
        severity = "INFO"
        message = random.choice(mensajes_ok)
    else:
        exito = random.random() > 0.25  # 25% de chance de fallar
        if exito:
            severity = "INFO"
            message = f"Cliente ID:{cliente_id} retiro ${monto} de su cuenta"
        else:
            severity = "ERROR"
            message = f"Retiro fallido: cliente ID:{cliente_id} no tiene saldo suficiente para retirar ${monto}"

    return {
        "timestamp": datetime.datetime.now().isoformat(),
        "service": "billetera-service",
        "severity": severity,
        "message": message
    }

def enviar_log(cantidad):
    i = 0
    while i < cantidad:
        log = generar_log_billetera()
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
