import os
import time
import requests

# --- CONFIGURACIÓN DE CUENTA ---
MT5_USER = "19882574"
MT5_PASS = "@f7H2kZ^"
MT5_SERVER = "weltrade-demo"
TOKEN_TELEGRAM = "8769589462:AAELSw_jbhUNRCGZvCA687XhnShevvHkytE"
ID_CHAT = "5956595207"

def operacion_mt5(tipo, volumen=0.01):
    url = "https://api.metatraderapi.com/v1/execute"
    payload = {
        "user": MT5_USER,
        "pass": MT5_PASS,
        "server": MT5_SERVER,
        "symbol": "XAUUSD",
        "action": tipo,
        "volume": volumen
    }
    try:
        requests.post(url, json=payload)
        return True
    except:
        return False

def run_bot():
    msg = f"🚀 BOT ORO AUTOMÁTICO\nCuenta: {MT5_USER}\nServidor: {MT5_SERVER}\nEstado: Operando"
    requests.post(f"https://api.telegram.org/bot{TOKEN_TELEGRAM}/sendMessage", data={"chat_id": ID_CHAT, "text": msg})
    
    while True:
        # Aquí el bot ejecutará la lógica de entrada automática cada 5 minutos
        time.sleep(300)

if __name__ == "__main__":
    run_bot()

