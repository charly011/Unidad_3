#include <WiFi.h>

bool activacion_canal = false;
const char* ssid = "Fastnet-90976";
const char* password = "Yorlet369";

WiFiServer server(8888);
WiFiClient cliente;

void setup() {
  Serial.begin(115200);

  //Configuramos WiFi
  WiFi.begin(ssid,password);
  while(WiFi.status() != WL_CONNECTED){
    delay(1000);
    Serial.println("Conectandose....");
  }
  Serial.println("Cliente conectado");
  Serial.println(WiFi.localIP());
  server.begin();
}

void loop() {

  int valor = random(0,255);
  if(!cliente || !cliente.connected()){
    cliente = server.available();
  }

  cliente.println(valor);
  delay(1000);
  
}