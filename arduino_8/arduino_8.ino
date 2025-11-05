//Instalar la Libreria ArduinoJson de Benoit
#include<ArduinoJson.h>
#define pot 32

void setup() {
  Serial.begin(115200);
}

void loop() {
  StaticJsonDocument<100> doc;
  int a = map(analogRead(pot),100,1000,10,100);
  doc["Labels"] = "Sensor";
  doc["Values"] = a;
  
  serializeJson(doc,Serial);
  Serial.println();
  delay(1000);
}