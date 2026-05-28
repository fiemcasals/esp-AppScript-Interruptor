import machine
import time
import urequests
import gc

# LED integrado en GPIO 2 (NodeMCU D4) - Funciona con lógica inversa (0 = ON, 1 = OFF)
led = machine.Pin(2, machine.Pin.OUT)
led.value(1) # Apagado inicial

# OBLIGATORIO: Tu URL original de la Aplicación Web de Google Apps Script
APPS_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbzqYLxC3uVOyqI5DLslxAmNPd5r8hR3VTgLtY5udxBuRksvT_ZGOtQyFJxbrS6N47rZ/exec?read=true"

# Usamos un proxy de HTTP plano público y gratuito (allorigins.win) para evitar el TLS overflow de Google
# El ESP8266 realiza una conexión HTTP plana, súper liviana, estable y 100% autónoma
API_URL = "http://api.allorigins.win/raw?url=" + APPS_SCRIPT_URL

# Cabecera de navegador estándar para burlar la detección de bots y bloqueos de Cloudflare
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

print("Iniciando monitoreo autónomo directo desde Google Apps Script (vía HTTP plano)...")

while True:
    gc.collect() # Liberar RAM
    try:
        # Petición GET en HTTP plano con cabeceras de navegador simuladas
        response = urequests.get(API_URL, headers=HEADERS)
        estado = response.text.strip()
        response.close()
        
        print("Estado en planilla:", estado)
        
        if estado == "1":
            led.value(0) # Enciende el LED (LOW / 0)
            print("LED ENCENDIDO")
        elif estado == "0":
            led.value(1) # Apaga el LED (HIGH / 1)
            print("LED APAGADO")
        else:
            print("Esperando dato válido (0 o 1). Recibido:", estado)
            
    except Exception as e:
        print("Error en petición HTTP a la nube:", e)
        
    time.sleep(2.5) # Espera de 2.5 segundos para no saturar





