//instalar libreria ArduinoJson
#include<ArduinoJson.h>

void setup() {
  Serial.begin(115200);
}

void loop() {
  StaticJsonDocument</*200*/50> doc;

  doc["labels"] = "Sensor";
  doc["values"] = random(10,200);

///////////////////////////////////////////////////////////
  serializeJson(doc, Serial);
  Serial.println();

  delay(1000);
  
}



  /*JsonArray labels = doc.createNestedArray("labels");
    labels.add("A");
    JsonArray values = doc.createNestedArray("values");
    values.add(random(20,100));*/

