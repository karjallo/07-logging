import random
import datetime
import requests
import time
import sys

# Servicio que solo envia logs con severidad INFO, de las apuestas realizadas
# por los clientes

TOKEN_VALIDO = "apuestas-12345"
URL_BASE = "http://localhost:5000/logs"
# Lista de paises a elegir de forma random
PAISES_MUNDIAL = [
    "Argelia", "Argentina", "Australia", "Austria", "Bélgica",
    "Bosnia y Herzegovina", "Brasil", "Canadá", "Cabo Verde",
    "Colombia", "Croacia", "Curazao", "Chequia", "República Democrática del Congo",
    "Ecuador", "Egipto", "Inglaterra", "Francia", "Alemania",
    "Ghana", "Haití", "Iran", "Irak", "Costa de Marfil", "Japón",
    "Jordania", "México", "Marruecos", "Países Bajos", "Nueva Zelanda", "Noruega",
    "Panamá", "Paraguay", "Portugal", "Catar", "Arabia Saudita", "Escocia",
    "Senegal", "Sudáfrica", "Corea del Sur", "España", "Suecia", "Suiza",
    "Túnez", "Turquía", "Estados Unidos", "Uruguay", "Uzbekistán",
]

def generar_partido_random():
    # elegir dos paises al azar
    equipo_local, equipo_visitante = random.sample(PAISES_MUNDIAL, 2)
    # generar una apuesta con resultados del partido
    goles_local = random.randint(0, 4)
    goles_visitante = random.randint(0, 4)
    return equipo_local, equipo_visitante, goles_local, goles_visitante

def generar_log_apuesta():
    lista_apuestas = []
    cliente_id = random.randint(1000, 9999)

    # para enviar mas de una apuesta, de forma aleatoria
    for i in range(random.randint(1, 3)):
        monto = random.choice([100, 200, 500, 1000, 2000])
        local, visitante, goles_local, goles_visitante = generar_partido_random()

        # se elije aleatoriamente un tipo de apuesta
        tipo_apuesta = random.choice(["resultado_exacto", "ganador", "empate"])

        # formatear de acuerdo a cada tipo de apuesta
        if tipo_apuesta == "resultado_exacto":
            mensaje = (f"Cliente ID:{cliente_id} apostó ${monto} a un resultado "
                       f"{goles_local}-{goles_visitante} en {local} vs {visitante}")
        elif tipo_apuesta == "ganador":
            ganador_apostado = random.choice([local, visitante])
            mensaje = (f"Cliente ID:{cliente_id} apostó ${monto} a que gana {ganador_apostado} "
                       f"en {local} vs {visitante}")
        else:
            mensaje = (f"Cliente ID:{cliente_id} apostó ${monto} a un empate "
                       f"en {local} vs {visitante}")

        apuesta = {
            "timestamp": datetime.datetime.now().isoformat(),
            "service": "apuestas-service",
            "severity": "INFO",
            "message": mensaje
        }

        # como existe la posibilidad de enviar mas de un log, hacemos append
        lista_apuestas.append(apuesta)

    return lista_apuestas

def enviar_log(cantidad):
    i = 0
    while i < cantidad:
        log = generar_log_apuesta()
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
