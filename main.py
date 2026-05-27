import machine
import time
import urequests

# LED integrado en GPIO 2 (NodeMCU D4) - Funciona con lógica inversa (0 = ON, 1 = OFF)
led = machine.Pin(2, machine.Pin.OUT)
led.value(1) # Apagado inicial

# URL de tu Aplicación Web de Google Apps Script
# OBLIGATORIO: Mantener el parámetro '?read=true' al final para recibir solo el texto plano ("0" o "1")
API_URL = "TU_URL_DE_APPS_SCRIPT_AQUI?read=true"

print("Iniciando monitoreo de LED desde Google Sheets...")

while True:
    try:
        # Petición GET a la API de Apps Script
        # Manejador seguro de redirecciones (302) necesario para MicroPython en ESP8266
        response = urequests.get(API_URL)
        
        if response.status_code in (302, 307):
            new_url = response.headers.get('Location')
            response.close()
            response = urequests.get(new_url)
            
        estado = response.text.strip()
        response.close()
        
        print("Estado en planilla:", estado)
        
        if estado == "1":
            led.value(0) # Enciende el LED (LOW / 0)
            print("LED ENCENDIDO")
        elif estado == "0":
            led.value(1) # Apaga el LED (HIGH / 1)
            print("LED APAGADO")
            
    except Exception as e:
        print("Error en petición HTTP:", e)
        
    time.sleep(2.5) # Espera de 2.5 segundos para no saturar el servidor
