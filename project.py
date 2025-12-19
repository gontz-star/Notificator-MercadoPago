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

    for t in transacciones:
        if t["status"] == "approved" and t["description"] == "Bank Transfer":
            fecha_hora = t["date_created"].split("T")
            fecha = fecha_hora[0]
            hora = fecha_hora[1][:8]
            print ( fecha ,hora , "precio $", t["transaction_amount"], "titulo", t["description"])
            
            
""""
    if response.status_code == 200:
        return 200
   else:
        return response.status_code 
"""  

codigo = verificar_api()
