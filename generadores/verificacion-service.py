import random
import datetime
import requests
import time
import sys

# Servicio de verificacion de datos de la creacion de cuenta de un cliente, los
# severity pueden ser INFO en caso de que la verificacion sea correcta,
# WARNING si no coiuncide foto o ci vencido
# ERROR si no completo todos los datos

TOKEN_VALIDO = "verificacion-12345"
URL_BASE = "http://localhost:5000/logs"

def generar_log_verificacion():
    cliente_id = random.randint(1000, 9999)
    # elegir de forma aleatoria el resultado de su verificacion
    resultado = random.choices(
        ["ok", "foto_no_coincide", "ci_vencido", "datos_incompletos"])

    if resultado == "ok":
        severity = "INFO"
        message = f"Cliente ID:{cliente_id} verificado correctamente"
    elif resultado == "foto_no_coincide":
        severity = "WARNING"
        message = f"No coincide foto del cliente ID:{cliente_id} con su CI"
    elif resultado == "ci_vencido":
        severity = "WARNING"
        message = f"CI del cliente ID:{cliente_id} se encuentra vencido"
    else:
        severity = "ERROR"
        message = f"Datos incompletos en la verificación del cliente ID:{cliente_id}"

    return {
        "timestamp": datetime.datetime.now().isoformat(),
        "service": "verification-service",
        "severity": severity,
        "message": message
    }

def enviar_log(cantidad):
    i = 0
    while i < cantidad:
        log = generar_log_verificacion()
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
