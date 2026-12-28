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
    
print(verificar_api())



