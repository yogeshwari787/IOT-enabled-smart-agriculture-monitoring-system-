#!/usr/bin/env python3
"""
IoT Smart Agriculture Monitoring System - Threshold & Control Engine
Author: Smart Farming Solutions

This module parses current sensor readings against agricultural agronomy rules.
It makes decisions to turn actuators (Pump, Fan, Grow Light) ON or OFF and documents
the specific reason for each decision.
"""

class ThresholdControlEngine:
    def __init__(self, moisture_low=35.0, moisture_high=75.0, temp_high=32.0, temp_low=29.0, light_min=500.0, water_safety_min=15.0):
        """
        Initializes threshold settings.
        """
        self.moisture_low = moisture_low
        self.moisture_high = moisture_high
        self.temp_high = temp_high
        self.temp_low = temp_low
        self.light_min = light_min
        self.water_safety_min = water_safety_min
        
        # Keep track of active actuator states
        self.pump_active = False
        self.fan_active = False
        self.grow_light_active = False
        
    def evaluate_decisions(self, sensor_readings):
        """
        Evaluates the sensor readings and returns actuator states and rationale.
        
        Args:
            sensor_readings (dict): Sensor output values dictionary.
            
        Returns:
            dict: Decision results containing actuator status and text reasons.
        """
        # Fetch current sensor telemetry
        soil_moisture = sensor_readings["soil_moisture"]
        temp = sensor_readings["temperature"]
        light = sensor_readings["light_lux"]
        water_level = sensor_readings["water_level"]
        hour = sensor_readings["hour_of_day"]
        
        reasons = {
            "pump": "Maintaining current pump state.",
            "fan": "Maintaining current fan state.",
            "light": "Maintaining current grow light state."
        }
        
        # 1. Evaluate Pump State (Soil Moisture control with safety check)
        if water_level < self.water_safety_min:
            # SAFETY OVERRIDE: Low water in tank. Force Pump OFF.
            if self.pump_active:
                self.pump_active = False
                reasons["pump"] = f"CRITICAL SHUTDOWN: Tank water level ({water_level}%) < safety limit ({self.water_safety_min}%). Pump forced OFF to prevent dry-burn."
            else:
                reasons["pump"] = f"PUMP LOCKED: Cannot start irrigation. Tank water level ({water_level}%) is too low."
        else:
            if soil_moisture < self.moisture_low:
                # Moisture too dry, turn pump ON
                if not self.pump_active:
                    self.pump_active = True
                    reasons["pump"] = f"Soil moisture ({soil_moisture}%) dropped below threshold ({self.moisture_low}%). Pump started."
                else:
                    reasons["pump"] = f"Soil moisture ({soil_moisture}%) is dry. Pump running."
            elif soil_moisture >= self.moisture_high:
                # Soil saturated, turn pump OFF
                if self.pump_active:
                    self.pump_active = False
                    reasons["pump"] = f"Soil moisture ({soil_moisture}%) saturated (>= {self.moisture_high}%). Pump stopped."
                else:
                    reasons["pump"] = f"Soil moisture ({soil_moisture}%) is optimal. Pump idle."
            else:
                # In between thresholds - maintain state
                if self.pump_active:
                    reasons["pump"] = f"Soil moisture ({soil_moisture}%) is mid-range. Continuing irrigation."
                else:
                    reasons["pump"] = f"Soil moisture ({soil_moisture}%) is mid-range. Pump remains idle."

        # 2. Evaluate Fan State (Temperature control)
        if temp > self.temp_high:
            if not self.fan_active:
                self.fan_active = True
                reasons["fan"] = f"Temperature ({temp}°C) exceeded limit ({self.temp_high}°C). Fans started."
            else:
                reasons["fan"] = f"Temperature ({temp}°C) is high. Ventilation active."
        elif temp <= self.temp_low:
            if self.fan_active:
                self.fan_active = False
                reasons["fan"] = f"Temperature ({temp}°C) cooled down below limit ({self.temp_low}°C). Fans stopped."
            else:
                reasons["fan"] = f"Temperature ({temp}°C) is optimal. Fans idle."
        else:
            if self.fan_active:
                reasons["fan"] = f"Temperature ({temp}°C) is cooling. Continuing ventilation."
            else:
                reasons["fan"] = f"Temperature ({temp}°C) is safe. Fans remain idle."

        # 3. Evaluate Grow Light State (Light intensity control during day, sleep during night)
        is_daytime = (6 <= hour <= 18)
        if is_daytime and light < self.light_min:
            if not self.grow_light_active:
                self.grow_light_active = True
                reasons["light"] = f"Daytime light level ({light} Lux) is low (< {self.light_min} Lux). Supplemental lights ON."
            else:
                reasons["light"] = f"Daytime lighting low ({light} Lux). Supplemental lights active."
        elif not is_daytime or light >= self.light_min:
            if self.grow_light_active:
                self.grow_light_active = False
                if not is_daytime:
                    reasons["light"] = "Night cycle resting period. Grow lights OFF."
                else:
                    reasons["light"] = f"Adequate sunlight ({light} Lux) detected. Grow lights OFF."
            else:
                if not is_daytime:
                    reasons["light"] = "Night cycle. Grow lights remain OFF."
                else:
                    reasons["light"] = f"Sunlight ({light} Lux) is adequate. Grow lights idle."
                    
        return {
            "pump_active": self.pump_active,
            "fan_active": self.fan_active,
            "grow_light_active": self.grow_light_active,
            "reasons": reasons
        }
