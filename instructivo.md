# Guía: Control de LED IoT desde Google Sheets (Sin GitHub Pages)

Esta guía te guiará para configurar un sistema de Internet de las Cosas (IoT) extremadamente sencillo y didáctico para tus alumnos. 

El sistema consta de dos elementos integrados en Google Apps Script que eliminan los problemas de CORS y servidores externos:
1. **Frontend Web + Backend (Google Apps Script):** Una página de control web premium (alojada en la nube de Google) que escribe en la **celda A1** de tu planilla y que también actúa como una API que devuelve texto plano (`0` o `1`).
2. **Cliente IoT (ESP8266 con MicroPython):** Tu placa ESP se conecta a la red WiFi local de tu hogar, consulta periódicamente el valor de la celda de la planilla mediante solicitudes HTTP directas y enciende o apaga su LED integrado en consecuencia.

---

## 📌 Arquitectura del Sistema

```
+-----------------------------------------------------------------------------------+
|                               GOOGLE APPS SCRIPT                                  |
|                                                                                   |
|  +---------------------------+   Cambia Estado    +----------------------------+  |
|  |     PÁGINA CONTROL WEB    | ================>  |   LOGICA BACKEND (A1)      |  |
|  |      ('index.html')       | (google.script.run)|  Guarda valor en celda     |  |
|  |    Botones ON/OFF y LED   | <================  |   0 = Apagado, 1 = Encend. |  |
|  +---------------------------+     Actualiza UI   +-------------+--------------+  |
+-----------------------------------------------------------------|-----------------+
                                                                  |
                                                Peticiones HTTP   | Retorna texto plano:
                                                GET (?read=true)  | "0" o "1" (con CORS libre)
                                                                  v
                                                    +-------------+-------------+
                                                    |    CLIENTE IOT: ESP8266   |
                                                    | (MicroPython: boot/main)  |
                                                    | Lee "0"/"1" -> Pin 2 LED   |
                                                    +---------------------------+
```

---

## 🛠️ 1. Configurar Google Sheets y Google Apps Script

1. Abre una hoja de cálculo en **Google Sheets**.
2. Ve a **Extensiones > Apps Script**.
3. **Crea el archivo del servidor:**
   - Haz clic en el botón `+` al lado de *Archivos* en el menú izquierdo y selecciona **Script**. Nómbralo como `Código` (creará `Código.gs`).
   - Pega el código de [codigo.gs](file:///home/mauri/uni/UTN/prograRobotica/githubPlusAppSCript/codigo.gs).
4. **Crea la interfaz de usuario (Frontend):**
   - Haz clic en el botón `+` al lado de *Archivos* y selecciona **HTML**. Nómbralo como `index` (creará `index.html`).
   - Pega el código de [index.html](file:///home/mauri/uni/UTN/prograRobotica/githubPlusAppSCript/index.html).
5. Guarda el proyecto presionando el ícono de **disquete**.

---

## 🚀 2. Despliegue de la Aplicación Web (API)

Para que tu ESP8266 y tu navegador puedan comunicarse con el script de Google Sheets:

1. En la esquina superior derecha del editor de Apps Script, haz clic en **Implementar > Nueva implementación** (*Deploy > New deployment*).
2. Haz clic en el engranaje de configuración y selecciona **Aplicación web** (*Web app*).
3. Configura las opciones obligatorias:
   - **Ejecutar como (Execute as):** **Yo (tu_cuenta@gmail.com)**.
   - **Quién tiene acceso (Who has access):** **Cualquier persona** (*Anyone*).
4. Presiona **Implementar**.
5. Otorga los permisos a tu cuenta de Google pulsando en **Autorizar acceso**, seleccionando tu cuenta, pulsando en **Configuración Avanzada (Advanced)** y luego en **Ir a... (no seguro)**.
6. Copia la **URL de la aplicación web** generada (debe terminar en `/exec`).

---

## 📶 3. Código para tu ESP8266 (MicroPython)

Guarda estos dos archivos en el sistema de archivos de tu ESP8266. Puedes verlos y copiarlos directamente desde aquí o desde tu carpeta local:

### 1. `boot.py` ([boot.py](file:///home/mauri/uni/UTN/prograRobotica/githubPlusAppSCript/boot.py))
*Maneja la conexión a tu red WiFi local de forma segura en modo cliente (STA).*
- Reemplaza `'NOMBRE_DE_TU_WIFI'` y `'CONTRASEÑA_DE_TU_WIFI'` con las credenciales de tu casa.

### 2. `main.py` ([main.py](file:///home/mauri/uni/UTN/prograRobotica/githubPlusAppSCript/main.py))
*Consulta periódicamente la API de Google de forma asíncrona y controla el LED integrado (Pin 2).*
- Reemplaza `"TU_URL_DE_APPS_SCRIPT_AQUI"` por la URL de despliegue de Google Apps Script que copiaste en el paso anterior.
- **Importante:** Deja el parámetro `?read=true` al final para que la API de Google responda únicamente con el texto `"0"` o `"1"`, facilitando el procesamiento en tu controlador sin saturar su memoria.
