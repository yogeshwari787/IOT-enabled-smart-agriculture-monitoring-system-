# System Architecture & Technical Specifications

This document details the system design, hardware pinouts, and network communication schemas for the **IoT-Enabled Smart Agriculture Monitoring System**.

---

## 1. System Overview

The system operates across three tiers:
1. **Sensory Node (Microcontroller)**: An ESP32 readings physical environments (temperature, humidity, moisture, light) and handles pump actuation.
2. **Broker (MQTT Middleware)**: Message transmission network.
3. **Data Processor & Dashboard (Analytics Server)**: Logs metrics to CSV, provides terminal interface displays, and renders dashboard metrics graphs.

```
+--------------------+            +--------------------+            +--------------------+
|    ESP32 NODE      |            |    MQTT BROKER     |            |  PYTHON SIMULATOR  |
|  - DHT22 (GPIO4)   |            |   (HiveMQ Sand)    |            |   & ANALYTICS      |
|  - Soil (GPIO34)   | --[JSON]-->|   Topic:           | --[JSON]-->|  - CSV Logger      |
|  - LDR (GPIO35)    |            |   smartfarm/       |            |  - Matplotlib      |
|  - Relay (GPIO25)  |            |   telemetry        |            |  - CLI Dashboard   |
|                    |            +--------------------+            +--------------------+
|                    |                      |                                 |
|                    |                      v                                 v
|                    |            +--------------------+                      |
|                    |<--[Cmd]----|   Topic:           |<--[Trigger Control]--+
|                    |            |   smartfarm/       |
|                    |            |   cmd/pump         |
+--------------------+            +--------------------+
```

---

## 2. Hardware Bill of Materials (BOM)

| Component | Description | Rationale |
| :--- | :--- | :--- |
| **ESP32 Dev Module** | Dual-core Wi-Fi & Bluetooth microcontroller | Low cost, low power, onboard Wi-Fi. |
| **DHT22 Sensor** | High-accuracy temperature & relative humidity sensor | Better accuracy and range (-40 to 80°C) compared to DHT11. |
| **Capacitive Soil Moisture Probe (v1.2)** | Measures volumetric water content in soil | Capacitive probes resist corrosion over time compared to resistive ones. |
| **LDR Sensor (Light-Dependent Resistor)** | Measures solar irradiance intensity | Simple, reliable, and cheap analog output. |
| **5V Single-Channel Relay Module** | Isolates AC/DC high power circuits from MCU | Safe toggling of the pump. |
| **12V DC Water Pump / Solenoid** | Physical irrigation actuator | Pumps water when relay is energized. |

---

## 3. ESP32 Pin Mapping & Wiring Guide

| Sensor/Actuator | Pin Name | ESP32 GPIO | Electrical Connection |
| :--- | :--- | :--- | :--- |
| **DHT22** | VCC | 3.3V | Power (Red) |
| | GND | GND | Ground (Black) |
| | DATA | GPIO 4 | Pull-up to 3.3V with 10kΩ resistor |
| **Capacitive Soil Probe**| VCC | 3.3V | Power |
| | GND | GND | Ground |
| | AOUT (Analog) | GPIO 34 (ADC1_CH6)| Analog input |
| **LDR Photoresistor** | VCC | 3.3V | Connected to LDR pin 1 |
| | Signal | GPIO 35 (ADC1_CH7)| Resistor divider junction with 10kΩ to GND |
| **5V Relay Module** | VCC | 5V / VIN | Power |
| | GND | GND | Ground |
| | IN (Input Control) | GPIO 25 | Active HIGH command logic |

---

## 4. MQTT Topic & Message Architecture

### Broker Details
- **Default Broker Host**: `broker.hivemq.com`
- **Port**: `1883` (TCP/unencrypted)

### Topic Layout

| Topic | Flow Direction | Payload Schema | Description |
| :--- | :--- | :--- | :--- |
| `smartfarm/telemetry` | ESP32 Node -> Broker | JSON | Raw sensor telemetry packet |
| `smartfarm/cmd/pump` | Broker -> ESP32 Node | Plain text (`ON`/`OFF`) | Direct actuator toggle trigger |

### Payload JSON Example (Topic: `smartfarm/telemetry`):
```json
{
  "device_id": "ESP32_SmartFarm_Client_01",
  "temperature": 28.4,
  "humidity": 65.2,
  "soil_moisture": 42.1,
  "light_lux": 4500,
  "pump_active": false
}
```
