import requests
import os
from dotenv import load_dotenv

load_dotenv()
ACCESS_TOKEN = os.getenv("MP_ACCESS_TOKEN")

def verificar_api():
    url = "https://api.mercadopago.com/v1/payments/search"
    headers = {"Authorization": f"Bearer {ACCESS_TOKEN}"}
    response = requests.get(url, headers=headers)

    data = response.json()
    transacciones = data.get("results", [])
    transacciones_aprobadas = []
    
    for t in transacciones:
        if t["status"] == "approved" :
            fecha_hora = t["date_created"].split("T")
            fecha = fecha_hora[0]
            hora = fecha_hora[1][:8]
            
            datosTransacciones = {
                "fecha" : fecha,
                "hora" : hora,
                "precio" : t.get("transaction_amount"),
                "titulo" : t.get("description")
            }
            
            transacciones_aprobadas.append (datosTransacciones)
            
    return transacciones_aprobadas

def guardar_transacciones(transacciones, archivo="transacciones_registradas.txt"):
    # Leer las líneas que ya existen (si el archivo ya fue creado)
    existentes = set()
    if os.path.exists(archivo):
        with open(archivo, "r", encoding="utf-8") as f:
            existentes = set(linea.strip() for linea in f)

    with open(archivo, "a", encoding="utf-8") as f:
        for t in transacciones:
            linea = f"{t['fecha']} {t['hora']} | ${t['precio']} | {t['titulo']}"
            if linea not in existentes:
                f.write(linea + "\n")
                existentes.add(linea)

aprobadas = verificar_api()
guardar_transacciones(aprobadas)
print(aprobadas)



