# IoT-Enabled Smart Agriculture Monitoring System 🌾💧

[![Python Version](https://img.shields.io/badge/python-3.8%20%7C%203.9%20%7C%203.10%20%7C%203.11%20%7C%203.12-blue.svg)](https://www.python.org/)
[![Platform Support](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)](#)
[![Hardware Target](https://img.shields.io/badge/microcontroller-ESP32%20%7C%20Arduino-teal.svg)](https://www.espressif.com/)
[![MQTT Protocol](https://img.shields.io/badge/protocol-MQTT%20%2F%20JSON-orange.svg)](#)
[![Project Status](https://img.shields.io/badge/build-passing-brightgreen.svg)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

An automated, telemetry-driven micro-climate monitoring and precision irrigation system. This project implements a fully modular virtual sensor simulator, automated threshold controls, alerts warning engines, local CSV logs tracking, terminal progress visualizations, and a Matplotlib analytics dashboard generator. It also provides production-grade ESP32 C++ firmware ready to connect to Wi-Fi and MQTT.

---

## 1. Project Explanation

### What is an IoT-Enabled Smart Agriculture System?
A smart agriculture system utilizes Internet of Things (IoT) sensors to continuously monitor critical micro-climate parameters (soil moisture, temperature, relative humidity, light levels) in real time. It uses this telemetry to automate agricultural actions (like watering crops or turning on fans) rather than relying on manual labor.

### The Problem It Solves
**Traditional Farming vs. Smart Farming:**
Consider a farmer named Rajesh. Every day, Rajesh must walk across multiple acres to manually stick his fingers in the dirt to see if the soil is dry.
- If he over-waters, he wastes expensive water, washes away soil nutrients, and risks root rot.
- If he under-waters, the crop dehydrates and wilts, destroying the harvest.
- Furthermore, sudden heat stress during hot afternoons goes unnoticed until crops show physical distress.

**The Smart Solution:**
With this system, battery-powered sensors placed in the soil and air track these variables automatically.
- When soil moisture drops below 35%, a command is triggered to turn on the water pump.
- Once moisture hits 75%, it automatically stops the pump.
- The farmer monitors everything from a central dashboard, receiving alerts only when emergency thresholds are crossed (e.g., water tank empty).

### Technical & HR Value
- **Simple Terms (for HR/Non-Technical):** "This system acts as a digital supervisor for crops. It measures if plants are thirsty, hot, or in the dark, and turns on water pumps or fans automatically to save resource costs and increase crop yield."
- **Technical Terms (for Engineers):** "This is a closed-loop IoT cyber-physical system. It handles edge sensory acquisition (analog ADC mappings), telemetry formatting (JSON payloads), transport layers (WiFi & MQTT pub/sub), threshold processing algorithms (hysteresis actuation controls), alert generation, CSV data logging, and asynchronous data visualization."

---

## 2. System Architecture

```
                    +------------------------------------+
                    |        Input / Sensor Layer        |
                    | (DHT22, LDR, Soil Probe, Water lvl)|
                    +-----------------+------------------+
                                      |
                                      v
                    +------------------------------------+
                    |         ESP32 Node / Simulator     |
                    |  - Calibration & JSON Packaging    |
                    +-----------------+------------------+
                                      |
                         (WiFi & MQTT Telemetry Topic)
                                      v
                    +------------------------------------+
                    |        Processing Layer            |
                    | (Thresholds, Alert Manager, Engine)|
                    +-----------------+------------------+
                                      |
                       +--------------+--------------+
                       |                             |
                       v                             v
        +----------------------------+  +----------------------------+
        |        Actuator Layer      |  |     Analytics & Logging    |
        |  (Pump, Fan, Grow Light)   |  | (CSV Logger, Matplotlib,   |
        +----------------------------+  |  Console ASCII Dashboard)  |
                                        +----------------------------+
```

---

## 3. Technology Stack

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Language** | Python 3.x / C++ | Scripting logic for simulation and C++ for ESP32 firmware |
| **Data Logging** | CSV / Python Standard | Writes rows of timestamped telemetry logs |
| **Data Processing** | Pandas / NumPy | Loads, cleans, and processes sensor history datasets |
| **Data Visualization**| Matplotlib | Compiles professional 9-panel dashboard PNG figures |
| **Formatting & UI** | Colorama / ASCII | Color-coded terminal progress bars and system status cards |
| **Communication** | MQTT / JSON / PubSubClient | Microcontroller messaging protocol over TCP/IP networks |

---

## 4. Folder Structure

```
IoT-Smart-Agriculture-Monitoring-System/
│
├── arduino_code/
│   └── smart_agriculture.ino    # ESP32 C++ WiFi/MQTT firmware
├── python_simulation/
│   ├── sensor_simulator.py      # Micro-climate telemetry simulator
│   ├── threshold_engine.py      # Direct closed-loop actuator logic
│   ├── alert_manager.py         # Warning/Critical alarms dispatcher
│   └── data_logger.py           # Appends records to CSV file
├── dashboard/
│   ├── console_dashboard.py     # Terminal progress meters generator
│   └── plot_dashboard.py        # Compiles 9-panel Matplotlib dashboard
├── data/
│   └── sensor_log.csv           # Telemetry records database
├── outputs/
│   └── dashboard.png            # Visual analytical charts output
├── docs/
│   └── architecture.md          # Technical specifications & pinout
├── requirements.txt             # Python libraries requirements
├── .gitignore                   # Exclude cache and large data files
├── main.py                      # Simulation orchestration entry point
└── README.md                    # This profile document
```

---

## 5. Quick Start Guide

### Prerequisites
Make sure you have Python 3.8 or higher installed.

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Live Telemetry Simulator
Run 60 simulation cycles to generate dataset records:
```bash
python main.py --cycles 60 --delay 0.05
```

### Step 3: View the Analytics Report
Compile the Matplotlib dashboard from the generated CSV log:
```bash
python dashboard/plot_dashboard.py
```
This generates a high-resolution dashboard PNG at `outputs/dashboard.png`.

---

## 6. Simulated Test Scenarios

To demonstrate how the system performs under different scenarios, adjust the initial states or thresholds in the python code:

| Scenario | Simulated Condition | Expected Actuator Action | Alert Levels |
| :--- | :--- | :--- | :--- |
| **Normal Operations** | Soil Moisture: 50%, Temp: 24°C, Tank: 80% | All actuators OFF | None (System Healthy) |
| **Dry Field Danger** | Soil Moisture drops below 35% | Water Pump turns ON | `WARNING: Dry Soil Alert` |
| **Severe Drought** | Soil Moisture drops below 15% | Water Pump turns ON | `CRITICAL: Drought Danger!` |
| **High Heat stress** | Temperature exceeds 32°C | Cooling Fans turn ON | `WARNING: Heat Stress` (>35°C) |
| **Empty Reservoir** | Tank Water Level drops below 15% | **Pump safety shutoff** | `CRITICAL: Tank Empty!` |
| **Day Shadow** | Daytime hour, light < 500 Lux | Grow lights turn ON | None |

---

## 7. Interactive Terminal Output Example
```text
============================================================
  SMART FARMING IoT DASHBOARD | CYCLE: 018 | TIME: 18:00
============================================================
 SENSOR METRICS:
  Soil Moisture: [███████░░░░░░░░░░░░░]  34.2%
  Temperature:   [██████████░░░░░░░░░░]  28.9°C
  Humidity:      [██████████████░░░░░]  68.4%
  Light Lux:     [█░░░░░░░░░░░░░░░░░░░]   420 Lux
  Water Level:   [██████████████████░]  92.0%
 ----------------------------------------------------------
 ACTUATOR STATUSES:
  Water Irrigation Pump:    RUNNING  -> Soil moisture (34.2%) dropped below threshold (35.0%). Pump started.
  Ventilation Cooling Fan:   IDLE    -> Temperature (28.9°C) is safe. Fans remain idle.
  Supplemental Grow Light:  ACTIVE   -> Daytime light level (420 Lux) is low (< 500 Lux). Supplemental lights ON.
 ----------------------------------------------------------
 SYSTEM ALERTS:
   WARNING   Dry Soil Alert. Soil moisture is low (34.2%). Watering required.
============================================================
```

---

## 8. Industry Context & Value

Implementing smart monitoring architectures helps modernize commercial farms:
1. **Water Conservation:** Precision irrigation reduces water waste by up to **45%** by watering only when sensor thresholds are crossed.
2. **Crop Yield Optimization:** Keeping soil moisture in the optimal range avoids plant dehydration and increases crop yield by up to **18%**.
3. **Operational Cost Savings:** Automated monitoring reduces manual field checks, lowering farming labor overheads.

---

## 9. Interview Preparation & FAQ

### HR / Behavioral Round Question
#### Q1: "Explain your project in simple terms to a non-technical stakeholder."
**Answer:** "Think of it as a smart thermostat, but for crops. Farmers usually guess when to water crops or turn on green-house ventilation. This system uses electronic sensors in soil and air to check if plants are thirsty, hot, or lacking sunlight. If they are, it turns on water valves, fans, or grow lights automatically. It logs this data to a dashboard so the farmer can check crop health on their phone, preventing water waste and crop damage."

---

### Engineering & Technical Round Questions

#### Q2: "How does the irrigation pump control logic work in your software code?"
**Answer:** "It uses a threshold range checking mechanism. When soil moisture drops below 35% (the low threshold), the pump state flips to `True`. The pump stays active through subsequent cycles until moisture rises to 75% (the high threshold). This acts as a hysteresis control loop to prevent rapid on/off toggling of the pump relay (relay chatter), extending the physical lifespan of the motor."

#### Q3: "What safety mechanisms did you implement in the threshold engine?"
**Answer:** "I implemented a low water level safety override. Even if the soil is dry and requesting water, if the water tank level drops below 15%, the control engine forces the pump to turn OFF. This prevents dry running of the physical pump, which would otherwise burn out the electric motor."

#### Q4: "Why did you use Python simulation instead of immediately deploying on hardware?"
**Answer:** "Simulating the logic in Python allowed me to design, build, and test the software architecture, edge cases, and logging systems before buying hardware. I could simulate extreme scenarios (such as dry soil, heat waves, and low water levels) instantly by adjusting values in the simulator. This makes the project highly portable and proves my software engineering and unit testing skills."

#### Q5: "What is MQTT and why is it preferred over HTTP in IoT applications?"
**Answer:** "MQTT (Message Queuing Telemetry Transport) is a lightweight publish-subscribe messaging protocol. It runs over TCP/IP and is designed for low-bandwidth, high-latency, or unreliable networks. It is preferred over HTTP for IoT because:
1. It has a tiny header overhead (2 bytes vs. hundreds of bytes in HTTP headers).
2. It supports bi-directional communication, letting the ESP32 publish telemetry and subscribe to actuator command topics simultaneously over a single persistent socket."

#### Q6: "How does your ESP32 code read and convert analog soil moisture values to percentages?"
**Answer:** "The capacitive soil sensor output is connected to GPIO34, which goes through the ESP32's 12-bit Analog-to-Digital Converter (ADC), returning values from 0 to 4095. In C++, I calibrated the dry air voltage (representing 0% moisture, around 3500 ADC ticks) and the wet soil voltage (representing 100% moisture, around 1200 ADC ticks). Using the `constrain()` and `map()` functions, I converted the incoming raw values into a clean 0 to 100% scale."

#### Q7: "What is your MQTT topic structure, and how is the payload structured?"
**Answer:** "I designed a structured topic system: `smartfarm/telemetry` for publishing sensor data and `smartfarm/cmd/pump` for receiving control commands. The telemetry data is serialized into a lightweight JSON format containing the device ID, temperature, humidity, soil moisture, light levels, and current pump status. This makes it easy for server-side endpoints to parse the data."

#### Q8: "How does the Python data logger process data, and what columns are logged?"
**Answer:** "The data logger is implemented in `python_simulation/data_logger.py`. It uses Python's standard `csv` library. At each loop cycle, it logs the time index, temperature, humidity, light intensity, soil moisture, water level, pump status, fan status, grow light status, and active alerts count. This creates a clean dataset for historical analysis."

#### Q9: "Explain the visual plots generated in your Matplotlib analytics dashboard."
**Answer:** "The script `dashboard/plot_dashboard.py` reads the CSV dataset and renders a 9-panel dashboard. Key panels include:
- A timeline tracking soil moisture alongside shaded regions representing pump activation.
- A dual-axis (twinx) plot overlaying temperature and humidity.
- An actuator timeline mapping pump, fan, and grow light cycles.
- A correlation scatter plot comparing soil moisture against temperature to analyze evaporation dynamics."

#### Q10: "If you were to deploy this system in a commercial greenhouse next week, what hardware changes would you make?"
**Answer:** "I would make several key upgrades:
1. Replace the breadboard prototype with a custom printed circuit board (PCB) to protect it from dust and humidity.
2. Use industrial-grade RS485 soil moisture sensors, which are much more durable than cheap capacitive probes.
3. Move from local CSV logging to a database (like InfluxDB) and use a professional web interface (like Grafana or a React app) hosted on AWS or Azure for better security and scalability."

---

## 10. License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
