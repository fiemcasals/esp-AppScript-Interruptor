import network
import time
import gc

def conectar_wifi():
    sta_if = network.WLAN(network.STA_IF)
    if not sta_if.isconnected():
        print('Conectando a la red WiFi...')
        sta_if.active(True)
        # REEMPLAZA con el nombre (SSID) y la contraseña de tu red WiFi doméstica
        sta_if.connect('NOMBRE_DE_TU_WIFI', 'CONTRASEÑA_DE_TU_WIFI')
        
        # Esperar hasta que se conecte (30 intentos = 15 segundos)
        intentos = 0
        while not sta_if.isconnected() and intentos < 30:
            time.sleep(0.5)
            intentos += 1
            
    if sta_if.isconnected():
        print('Conexión establecida con éxito!')
        print('Configuración de red:', sta_if.ifconfig())
    else:
        print('Error: No se pudo conectar a la red WiFi.')

conectar_wifi()
gc.collect()
