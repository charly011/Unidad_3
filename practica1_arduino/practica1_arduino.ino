#include "BluetoothSerial.h"

BluetoothSerial Conexion;
float dist;

void setup() {
  Serial.begin(115200);

  // Iniciar Bluetooth
  Conexion.begin("ESP32-Test"); // Nombre del ESP32 en Bluetooth

  Serial.println("ESP32 listo");
}

void loop() {
  dist = random(1, 100);
  dist = dist / 58;

  Serial.println(dist);
  Conexion.println(dist); // Enviar la distancia por Bluetooth

  delay(1000);
}
