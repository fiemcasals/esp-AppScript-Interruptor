/**
 * GOOGLE APPS SCRIPT - CONTROL DE LED DESDE PLANILLA
 * Este script lee y escribe en la celda A1 de la primera pestaña para prender/apagar un LED.
 */

// 1. Servir el Frontend HTML o responder como API de texto para el ESP
function doGet(e) {
  // Si la petición viene con el parámetro "?read=true", devolvemos directamente el valor de la celda A1 como Texto Plano (0 o 1)
  if (e && e.parameter && e.parameter.read === 'true') {
    const valor = getLedState();
    return ContentService.createTextOutput(valor)
        .setMimeType(ContentService.MimeType.TEXT);
  }
  
  // De lo contrario, cargamos la página de control web (Frontend SPA)
  return HtmlService.createTemplateFromFile('index')
      .evaluate()
      .setTitle('Control de LED IoT - UTN')
      .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

// 2. Obtener el estado actual de la celda A1 (0 o 1)
function getLedState() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  const celda = sheet.getRange("A1");
  let valor = celda.getValue().toString().trim();
  
  // Si la celda está vacía o tiene un valor inválido, la inicializamos en 0
  if (valor !== "1" && valor !== "0") {
    celda.setValue(0);
    valor = "0";
  }
  return valor;
}

// 3. Modificar el estado del LED (0 o 1) desde la web usando google.script.run
function setLedState(nuevoValor) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  const celda = sheet.getRange("A1");
  
  if (nuevoValor === 1 || nuevoValor === "1") {
    celda.setValue(1);
    return "1";
  } else {
    celda.setValue(0);
    return "0";
  }
}



