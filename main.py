import os
import time
import requests

TOKEN = "8769589462:AAELSw_jbhUNRCGZvCA687XhnShevvHkytE"
USER_ID = "5956595207"

def send_signal(text):
    try:
        url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        requests.post(url, data={"chat_id": USER_ID, "text": text, "parse_mode": "Markdown"})
    except:
        pass

def run_logic():
    send_signal("🟡 *NEXUS GOLD SIGNALS*\nModo: Oro (XAUUSD)\nEstado: Activo")
    
    while True:
        try:
            time.sleep(300) 
        except:
            time.sleep(10)

if __name__ == "__main__":
    run_logic()
