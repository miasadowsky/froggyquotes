#include <WiFi.h>
#include <HTTPClient.h>

const char* ssid = "MikroTik-AF2E92";
const char* password = "";
const int analogPin = 34; // Pinbelegung, Analoger Ausgang des Moduls an G34 angeschlossen

void setup() {
  // put your setup code here, to run once:
  //WiFi.begin(ssid, password);
  //Serial.begin(9600); // Serielle Kommunikation starten

  Serial.begin(9600);

  WiFi.begin(ssid, password);

  Serial.print("Verbinde mit WLAN");

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println();
  Serial.println("Verbunden!");
  Serial.print("IP-Adresse: ");
  Serial.println(WiFi.localIP());
}

void loop() {
  // put your main code here, to run repeatedly:
  if (WiFi.status() == WL_CONNECTED) {
    HTTPClient http;

    http.begin("http://192.168.88.43:8100/humidity");
    http.addHeader("Content-Type", "application/json");

    int humidity = analogRead(34); // sensor pin

    // Analogwert lesen (Feuchtigkeitslevel)
    int soilMoistureValue = analogRead(analogPin);

    // Analogwert ausgeben
    Serial.print("Analog Soil Moisture Value: ");
    Serial.println(soilMoistureValue);

    // Kurz warten
    delay(1000); // 1 Sekunde Pause

    String json = "{\"value\": " + String(humidity) + "}";

    Serial.print("Sending: ");
    Serial.println(json);

    int responseCode = http.POST(json);

    Serial.print("HTTP Response: ");
    Serial.println(responseCode);

    if (responseCode > 0) {
      String response = http.getString();
      Serial.println(response);
    }

    http.end();
  }

  delay(5000); // every 5 seconds
}

// serial monitor to view analog soil moisture