#include "BluetoothSerial.h"

#if !define(CONFIG_BT_ENABLED) || !define(CONFING_BLUEDROID_ENABLED);
#error Bluethooth no esta habilitado
#endif

BluetoothSerial puerto;

void setup() {
  puerto.begin("ESP3_INFO7");
  Serial.begin(115200);

}

void loop() {
  int valor1 = random(1,100);
  puerto.println(valor);
  delay(1000);

}
