#!/usr/bin/env python3
"""
IoT Smart Agriculture Monitoring System - Alert Manager
Author: Smart Farming Solutions

This module monitors sensor values to raise system alerts (INFO, WARNING, CRITICAL).
These are parsed to generate push alerts for users in real-world scenarios.
"""

class AlertManager:
    def __init__(self):
        """
        Initializes the alert database.
        """
        self.active_alerts = []
        
    def check_alerts(self, sensor_readings):
        """
        Checks sensor readings for extreme conditions and populates the alerts list.
        
        Args:
            sensor_readings (dict): Sensor readings dict.
            
        Returns:
            list: List of active alert dictionaries containing message and severity.
        """
        self.active_alerts = []
        
        # Extract variables
        moisture = sensor_readings["soil_moisture"]
        temp = sensor_readings["temperature"]
        humidity = sensor_readings["humidity"]
        water_level = sensor_readings["water_level"]
        
        # 1. Soil Moisture Checks
        if moisture < 15.0:
            self.active_alerts.append({
                "category": "SOIL",
                "severity": "CRITICAL",
                "message": f"Drought Danger! Soil Moisture is critically low ({moisture}%). Root damage risk!"
            })
        elif moisture < 30.0:
            self.active_alerts.append({
                "category": "SOIL",
                "severity": "WARNING",
                "message": f"Dry Soil Alert. Soil moisture is low ({moisture}%). Watering required."
            })
            
        # 2. Water Tank Level Checks
        if water_level < 10.0:
            self.active_alerts.append({
                "category": "WATER",
                "severity": "CRITICAL",
                "message": f"Tank Empty! Water level is critically low ({water_level}%). Refill immediately!"
            })
        elif water_level < 20.0:
            self.active_alerts.append({
                "category": "WATER",
                "severity": "WARNING",
                "message": f"Low Water Reserve. Tank is at {water_level}%. Schedule replenishment."
            })
            
        # 3. Temperature Checks
        if temp > 35.0:
            self.active_alerts.append({
                "category": "TEMP",
                "severity": "WARNING",
                "message": f"Heat Stress Warning. Temperature is high ({temp}°C). Activating full cooling."
            })
        elif temp < 10.0:
            self.active_alerts.append({
                "category": "TEMP",
                "severity": "WARNING",
                "message": f"Frost Risk Warning. Temperature is low ({temp}°C). Protect sensitive crops."
            })
            
        # 4. Humidity Checks
        if humidity < 25.0:
            self.active_alerts.append({
                "category": "HUMIDITY",
                "severity": "WARNING",
                "message": f"Arid Air Warning. Ambient humidity is extremely low ({humidity}%)."
            })
        elif humidity > 92.0:
            self.active_alerts.append({
                "category": "HUMIDITY",
                "severity": "WARNING",
                "message": f"Excess Moisture Warning. High humidity ({humidity}%) increases fungal risks."
            })
            
        return self.active_alerts
