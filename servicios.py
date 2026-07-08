import requests
import datetime

URL_BASE = "http://localhost:5000/logs"
# prototipo de mensaje
mensaje = {
        "timestamp": "test",
        "service": "servicio-test",
        "severity": "WARNING",
        "message": "probando"
        }

headers = {
        "name": "servicio-test",
        "token": "testtoken"
        }

respuesta = requests.post(URL_BASE, json=mensaje, headers=headers)
print(respuesta.status_code)
