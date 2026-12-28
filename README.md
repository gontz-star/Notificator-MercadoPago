# Notificator Mercado Pago

Proyecto desarrollado en Python para consultar la API de Mercado Pago, obtener información de pagos aprobados y almacenarlos localmente para evitar registrar transacciones duplicadas.

## Tecnologías utilizadas

- Python
- Requests
- Python-dotenv
- Mercado Pago API

## Funcionalidades

- Conexión con la API de Mercado Pago mediante autenticación Bearer Token.
- Consulta de transacciones.
- Filtrado de pagos aprobados.
- Extracción de fecha, hora, importe y descripción.
- Organización de los resultados en una lista de diccionarios.
- Almacenamiento de transacciones en un archivo de texto (`transacciones_registradas.txt`).
- Comprobación de registros existentes para evitar duplicados.

## Requisitos

- Python 3.
- Una cuenta de Mercado Pago con acceso a sus credenciales de API.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/gontz-star/Notificator-MercadoPago.git
```

Ingresar al directorio:

```bash
cd Notificator-MercadoPago
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Configuración

Crear un archivo `.env` en la raíz del proyecto y agregar el Access Token:

```env
MP_ACCESS_TOKEN=TU_ACCESS_TOKEN
```

El archivo `.env` está excluido mediante `.gitignore` para evitar publicar credenciales.

## Ejecución

Ejecutar el programa:

```bash
python project.py
```

Las transacciones aprobadas se muestran en la consola y se almacenan en `transacciones_registradas.txt`. El programa comprueba los registros existentes antes de agregar nuevas líneas.

## Estado del proyecto

Proyecto personal de aprendizaje, desarrollado para practicar consumo de APIs REST, procesamiento de respuestas JSON, manejo de variables de entorno, operaciones con archivos y persistencia de datos.






