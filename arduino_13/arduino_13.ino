#include "BluetoothSerial.h"

#if !defined(CONFIG_BT_ENABLED) || !defined(CONFIG_BLUEDROID_ENABLED)
#error Bluetooth no esta habilitado
#endif

BluetoothSerial puerto;


void setup() {
  puerto.begin("ESP32_MIO");
  Serial.begin(115200);
}

void loop() {
  int valor = random(1,100);
  puerto.println(valor);
  delay(1000);
}