/**
 * IoT Smart Agriculture Monitoring System - ESP32 Firmware
 * Author: Smart Farming Solutions
 * 
 * Hardware Target: ESP32 Dev Module
 * Sensors: DHT22 (Temp & Humidity), LDR (Light), Analog Soil Moisture Sensor
 * Actuators: 5V Relay (controls Water Pump / Solenoid Valve)
 * Protocol: MQTT over Wi-Fi
 * 
 * External Libraries Required:
 * - DHT sensor library by Adafruit
 * - Adafruit Unified Sensor
 * - PubSubClient by Nick O'Leary (MQTT connection)
 * - ArduinoJson by Benoit Blanchon (JSON encoding/decoding)
 */

#include <WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>
#include <ArduinoJson.h>

// ==========================================
// 1. PIN CONFIGURATIONS
// ==========================================
#define DHTPIN 4            // ESP32 GPIO4 connected to DHT22 data pin
#define DHTTYPE DHT22       // Using DHT22 sensor type
#define SOIL_PIN 34         // ESP32 GPIO34 (ADC1) connected to Soil Moisture sensor
#define LDR_PIN 35          // ESP32 GPIO35 (ADC1) connected to LDR sensor
#define PUMP_RELAY_PIN 25   // ESP32 GPIO25 connected to 5V relay IN pin

// ==========================================
// 2. NETWORK & MQTT CONFIGURATIONS
// ==========================================
const char* ssid = "YOUR_WIFI_SSID";          // Replace with local Wi-Fi SSID
const char* password = "YOUR_WIFI_PASSWORD";  // Replace with local Wi-Fi password
const char* mqtt_server = "broker.hivemq.com"; // Open HiveMQ Broker (free sandbox)
const int mqtt_port = 1883;

// MQTT Topic Design
const char* topic_telemetry = "smartfarm/telemetry";
const char* topic_command_pump = "smartfarm/cmd/pump";
const char* client_id = "ESP32_SmartFarm_Client_01";

// ==========================================
// 3. OBJECT INSTANTIATIONS & GLOBAL VARIABLES
// ==========================================
DHT dht(DHTPIN, DHTTYPE);
WiFiClient espClient;
PubSubClient mqttClient(espClient);

unsigned long lastMsgTime = 0;
const unsigned long publishInterval = 10000; // Publish telemetry every 10 seconds (10000ms)

// ==========================================
// 4. FUNCTION PROTOTYPES
// ==========================================
void setup_wifi();
void callback(char* topic, byte* payload, unsigned int length);
void reconnect();
float readSoilMoisturePercent();
float readLightLux();

// ==========================================
// 5. MAIN SETUP
// ==========================================
void setup() {
  Serial.begin(115200);
  delay(10);
  
  Serial.println("\n--- Starting Smart Agriculture ESP32 Client ---");
  
  // Set Pin Modes
  pinMode(PUMP_RELAY_PIN, OUTPUT);
  digitalWrite(PUMP_RELAY_PIN, LOW); // Initialize pump to OFF (Active HIGH relay model)
  
  // Initialize sensors
  dht.begin();
  
  // Initialize WiFi & MQTT
  setup_wifi();
  mqttClient.setServer(mqtt_server, mqtt_port);
  mqttClient.setCallback(callback);
}

// ==========================================
// 6. MAIN LOOP
// ==========================================
void loop() {
  // Ensure MQTT connection is maintained
  if (!mqttClient.connected()) {
    reconnect();
  }
  mqttClient.loop();

  // Non-blocking loop timer for telemetry transmission
  unsigned long now = millis();
  if (now - lastMsgTime > publishInterval) {
    lastMsgTime = now;
    
    // Read raw sensor values
    float temp = dht.readTemperature();
    float hum = dht.readHumidity();
    float soil_moisture = readSoilMoisturePercent();
    float light_lux = readLightLux();
    
    // Check read errors
    if (isnan(temp) || isnan(hum)) {
      Serial.println("[-] Error: Failed to read DHT22 temperature and humidity!");
      return;
    }
    
    // Check if pump is active (read physical relay pin state)
    bool pumpState = digitalRead(PUMP_RELAY_PIN) == HIGH;

    // Create JSON Document (capacity of 256 bytes is sufficient)
    StaticJsonDocument<256> doc;
    doc["device_id"] = client_id;
    doc["temperature"] = round(temp * 10.0) / 10.0;
    doc["humidity"] = round(hum * 10.0) / 10.0;
    doc["soil_moisture"] = round(soil_moisture * 10.0) / 10.0;
    doc["light_lux"] = round(light_lux);
    doc["pump_active"] = pumpState;

    // Serialize JSON into char array buffer
    char json_buffer[256];
    serializeJson(doc, json_buffer);
    
    // Publish telemetry over MQTT
    Serial.print("[+] Publishing telemetry JSON payload: ");
    Serial.println(json_buffer);
    mqttClient.publish(topic_telemetry, json_buffer);
  }
}

// ==========================================
// 7. WI-FI & MQTT FUNCTIONS
// ==========================================
void setup_wifi() {
  delay(10);
  Serial.print("\n[+] Connecting to Wi-Fi SSID: ");
  Serial.println(ssid);

  WiFi.mode(WIFI_STA);
  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("\n[+] Wi-Fi connected successfully.");
  Serial.print("[+] IP Address: ");
  Serial.println(WiFi.localIP());
}

/**
 * MQTT Callback function: Handles incoming command packages.
 */
void callback(char* topic, byte* payload, unsigned int length) {
  Serial.print("[+] MQTT Callback - Command received on topic [");
  Serial.print(topic);
  Serial.print("]: ");
  
  // Buffer message content
  String msg = "";
  for (int i = 0; i < length; i++) {
    msg += (char)payload[i];
  }
  Serial.println(msg);

  // Command control action: Expecting "ON" or "OFF" text commands
  if (String(topic) == topic_command_pump) {
    if (msg == "ON") {
      digitalWrite(PUMP_RELAY_PIN, HIGH);
      Serial.println("[+] Relay Action: Pump turned ON.");
    } else if (msg == "OFF") {
      digitalWrite(PUMP_RELAY_PIN, LOW);
      Serial.println("[+] Relay Action: Pump turned OFF.");
    }
  }
}

void reconnect() {
  // Loop until client connects successfully
  while (!mqttClient.connected()) {
    Serial.print("[+] Attempting MQTT connection to server: ");
    Serial.print(mqtt_server);
    Serial.print("...");
    
    if (mqttClient.connect(client_id)) {
      Serial.println("\n[+] MQTT connected.");
      // Subscribe to control command topic
      mqttClient.subscribe(topic_command_pump);
      Serial.print("[+] Subscribed to topic: ");
      Serial.println(topic_command_pump);
    } else {
      Serial.print("[-] Connection failed, rc=");
      Serial.print(mqttClient.state());
      Serial.println(" - Retrying in 5 seconds.");
      delay(5000);
    }
  }
}

// ==========================================
// 8. SENSOR HELPER FUNCTIONS
// ==========================================
/**
 * Reads the analog Soil Moisture probe and maps raw ADC values (0 - 4095)
 * to a percentage scale (0 - 100%).
 * 
 * Note: Wet soil increases conductivity, reducing electrical resistance.
 * A dry sensor returns a high voltage value; a wet sensor returns a low voltage.
 */
float readSoilMoisturePercent() {
  int raw_val = analogRead(SOIL_PIN);
  
  // Calibration thresholds: Adjust based on your sensor dry/wet readings
  const int dry_value = 3500;  // Raw value in dry air
  const int wet_value = 1200;  // Raw value in wet water
  
  // Constrain reading inside calibrated bounds
  int constrained = constrain(raw_val, wet_value, dry_value);
  
  // Map values: dry_value -> 0% moisture, wet_value -> 100% moisture
  float moisture_pct = map(constrained, dry_value, wet_value, 0, 100);
  return moisture_pct;
}

/**
 * Reads the analog LDR pin and estimates ambient light in Lux.
 */
float readLightLux() {
  int raw_val = analogRead(LDR_PIN);
  // Simple mapping function: 0 ADC = dark (0 Lux), 4095 ADC = maximum sun (10000 Lux)
  float lux = ((float)raw_val / 4095.0) * 10000.0;
  return lux;
}
