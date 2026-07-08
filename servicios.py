import requests

class Mensaje:
    pass

class Servicio:
    def __init__(self, token, nombre, mensajes : Mensaje):
        self.token = token
        self.nombre = nombre
        self.mensaje = mensajes

    def enviar_log(self):
        pass




