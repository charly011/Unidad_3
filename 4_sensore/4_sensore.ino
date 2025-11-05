#include <ArduinoJson.h>

#define pot2 33  
#define foto 34 
#define humedad 32 
#define TRIGGER_PIN 2  
#define ECHO_PIN 4    


void setup() {
  Serial.begin(115200);
  pinMode(TRIGGER_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
}

void loop() {
  //se le aumento mas, por la cantidad de sensores
  StaticJsonDocument<400> doc;
  JsonArray readings = doc.createNestedArray("readings");
  
  //datos del potenciómetro
  int b = map(analogRead(pot2), 100, 4095, 10, 100);
  JsonObject reading1 = readings.createNestedObject();
  reading1["label"] = "Potenciómetro 2";
  reading1["value"] = b;
  
  //datos de la fotocelda
  int c = map(analogRead(foto), 0, 1023, 0, 100);
  JsonObject reading2 = readings.createNestedObject();
  reading2["label"] = "Fotocelda";
  reading2["value"] = c;
  
  //datos del sensor ultrasónico
  long distancia = medirDistancia();
  JsonObject reading3 = readings.createNestedObject();
  reading3["label"] = "Sensor Ultrasónico";
  reading3["value"] = distancia;
  
  //datos del sensor de humedad
  int d = map(analogRead(humedad), 0, 1023, 100, 0);
  JsonObject reading4 = readings.createNestedObject();
  reading4["label"] = "Humedad Suelo";
  reading4["value"] = d;
  
  //envio de datos
  serializeJson(doc, Serial);
  Serial.println();
  
  delay(1000);
}

//medicion de la distancia
long medirDistancia() {
  digitalWrite(TRIGGER_PIN, LOW);
  delayMicroseconds(2);
  
  digitalWrite(TRIGGER_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIGGER_PIN, LOW);
  
  //tiempo de respusta del echo
  long duration = pulseIn(ECHO_PIN, HIGH);
  
  //calcula la distancia
  return duration * 0.034 / 2;
}