#include <ArduinoJson.h>

#define pot2 33  // Pin del segundo potenciómetro
#define foto 34 // Pin de la fotocelda
#define TRIGGER_PIN 2  // Pin de trigger del sensor ultrasónico
#define ECHO_PIN 4    // Pin de echo del sensor ultrasónico

void setup() {
  Serial.begin(115200);
  // Inicializar el pin de trigger como salida
  pinMode(TRIGGER_PIN, OUTPUT);
  // Inicializar el pin de echo como entrada
  pinMode(ECHO_PIN, INPUT);
}

void loop() {
  // Crear un documento JSON con capacidad para más datos
  StaticJsonDocument<300> doc;
  
  // Crear un array para almacenar las lecturas
  JsonArray readings = doc.createNestedArray("readings");
  
  // Lectura del segundo potenciómetro
  int b = map(analogRead(pot2), 100, 4095, 10, 100);
  JsonObject reading1 = readings.createNestedObject();
  reading1["label"] = "Potenciómetro 2";
  reading1["value"] = b;
  
  // Lectura de la fotocelda
  int c = map(analogRead(foto), 0, 1023, 0, 100);
  JsonObject reading2 = readings.createNestedObject();
  reading2["label"] = "Fotocelda";
  reading2["value"] = c;
  
  // Lectura del sensor ultrasónico
  long distancia = medirDistancia();
  JsonObject reading3 = readings.createNestedObject();
  reading3["label"] = "Sensor Ultrasónico";
  reading3["value"] = distancia;
  
  // Serializar y enviar el JSON
  serializeJson(doc, Serial);
  Serial.println();
  
  delay(1000);
}

// Función para medir la distancia con el sensor ultrasónico
long medirDistancia() {
  // Limpiar el trigger
  digitalWrite(TRIGGER_PIN, LOW);
  delayMicroseconds(2);
  
  // Generar el pulso de trigger
  digitalWrite(TRIGGER_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIGGER_PIN, LOW);
  
  // Medir el tiempo del eco
  long duration = pulseIn(ECHO_PIN, HIGH);
  
  // Calcular la distancia en centímetros
  return duration * 0.034 / 2;
}