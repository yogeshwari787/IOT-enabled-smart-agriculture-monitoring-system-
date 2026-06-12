#!/usr/bin/env python3
"""
IoT Smart Agriculture Monitoring System - Data Logger
Author: Smart Farming Solutions

This module writes telemetry measurements, active actuator flags, and alert counts
to a CSV file for long-term analytics and modeling.
"""

import os
import csv

class TelemetryDataLogger:
    def __init__(self, filepath="data/sensor_log.csv"):
        """
        Initializes the data logger and creates headers if the file does not exist.
        """
        self.filepath = filepath
        
        # Ensure target directory exists
        directory = os.path.dirname(self.filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
            
        # Write headers if file is brand new or empty
        if not os.path.exists(self.filepath) or os.path.getsize(self.filepath) == 0:
            self.write_headers()
            
    def write_headers(self):
        """
        Writes the CSV columns.
        """
        headers = [
            "Timestamp_Index",
            "Hour_of_Day",
            "Temperature_C",
            "Humidity_Percent",
            "Light_Lux",
            "Soil_Moisture_Percent",
            "Water_Level_Percent",
            "Pump_Active",
            "Fan_Active",
            "Grow_Light_Active",
            "Alerts_Count"
        ]
        with open(self.filepath, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            
    def log_record(self, sensor_readings, decisions, alert_list):
        """
        Appends a telemetry record to the CSV file.
        
        Args:
            sensor_readings (dict): Current sensor telemetry.
            decisions (dict): Actuator control decisions.
            alert_list (list): Active system alerts.
        """
        row = [
            sensor_readings["timestamp_index"],
            sensor_readings["hour_of_day"],
            sensor_readings["temperature"],
            sensor_readings["humidity"],
            sensor_readings["light_lux"],
            sensor_readings["soil_moisture"],
            sensor_readings["water_level"],
            1 if decisions["pump_active"] else 0,
            1 if decisions["fan_active"] else 0,
            1 if decisions["grow_light_active"] else 0,
            len(alert_list)
        ]
        
        with open(self.filepath, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(row)
            
    def clear_logs(self):
        """
        Resets and wipes the CSV logs. Useful before starting a fresh simulation.
        """
        self.write_headers()
