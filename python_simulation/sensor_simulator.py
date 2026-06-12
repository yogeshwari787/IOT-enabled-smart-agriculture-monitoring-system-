#!/usr/bin/env python3
"""
IoT Smart Agriculture Monitoring System - Sensor Simulator
Author: Smart Farming Solutions

This file simulates physical sensors in an agricultural field.
It models realistic environments including:
1. Diurnal (day/night) temperature and humidity fluctuations.
2. Sunlight variations (Lux) based on time of day.
3. Soil Moisture depletion due to heat/drainage, and restoration when the pump is ON.
4. Water tank level depletion when irrigation is running.
"""

import math
import random

class AgricultureSensorSimulator:
    def __init__(self, start_moisture=55.0, start_water_level=100.0):
        """
        Initializes the sensor simulator state.
        
        Args:
            start_moisture (float): Starting soil moisture percentage (0 - 100%).
            start_water_level (float): Starting water tank level percentage (0 - 100%).
        """
        # Internal states of simulated physical variables
        self.soil_moisture = start_moisture
        self.water_level = start_water_level
        self.cycle_count = 0
        
        # Base settings
        self.temp_min = 18.0   # Coldest temperature (early morning) in °C
        self.temp_max = 36.0   # Warmest temperature (mid-day) in °C
        
    def read_sensors(self, pump_active=False, grow_light_active=False, fan_active=False):
        """
        Reads simulated values for all sensors, calculating progression and noise.
        
        Args:
            pump_active (bool): If True, indicates the water pump is actively irrigating.
            grow_light_active (bool): If True, grow lights are supplementing sun levels.
            fan_active (bool): If True, ventilation fans are cooling the environment.
            
        Returns:
            dict: Simulated sensor values (temperature, humidity, moisture, light, water level)
        """
        self.cycle_count += 1
        
        # 1. Simulate Time of Day (24 cycles represent a full 24-hour day)
        # Using a sine wave offset to simulate natural sun cycles
        hour = (self.cycle_count % 24)
        time_radian = (hour / 24.0) * 2.0 * math.pi
        
        # 2. Temperature simulation (°C): Peak around hour 14 (2 PM), low around hour 5 (5 AM)
        # Temperature sinusoidal curve with minor random noise
        temp_diurnal = (self.temp_min + self.temp_max) / 2.0 + \
                       ((self.temp_max - self.temp_min) / 2.0) * math.sin(time_radian - math.pi / 2)
        
        # Cooling effect if ventilation fan is running
        fan_cooling = 3.5 if fan_active else 0.0
        
        temperature = round(temp_diurnal - fan_cooling + random.uniform(-0.5, 0.5), 1)
        
        # 3. Humidity simulation (%): Inversely proportional to temperature
        # Cooler air has higher relative humidity; hot noon air has lower humidity
        base_humidity = 85.0 - (temperature - self.temp_min) * 2.2
        humidity = round(max(10.0, min(95.0, base_humidity + random.uniform(-2.0, 2.0))), 1)
        
        # 4. Sunlight / Light Intensity simulation (Lux)
        # Peak at mid-day (hour 12), 0 at night (hours 20 to 6)
        if 6 <= hour <= 18:
            # Sinusoidal shape during day-lit hours
            day_fraction = (hour - 6) / 12.0
            light_sin = math.sin(day_fraction * math.pi)
            light_intensity = round(light_sin * 8000.0 + random.uniform(-100, 100), 0)
            light_intensity = max(0.0, light_intensity)
        else:
            # Night time ambient lux (moonlight/ambient stars)
            light_intensity = round(random.uniform(5.0, 15.0), 0)
            
        # Grow light supplementary effect
        if grow_light_active:
            light_intensity += 1200.0  # Artificial lighting adds 1200 Lux
            
        # 5. Soil Moisture simulation (%)
        # Drops over time due to heat (temperature evaporation) and soil absorption
        moisture_drainage = 0.5 + (temperature / 15.0) * 0.4
        
        if pump_active and self.water_level > 0:
            # Water pump is running, moisture goes up
            moisture_increase = 8.5
            self.soil_moisture += moisture_increase - moisture_drainage
        else:
            # Standard dry out period
            self.soil_moisture -= moisture_drainage
            
        # Keep soil moisture bounds between 0% and 100%
        self.soil_moisture = round(max(0.0, min(100.0, self.soil_moisture)), 1)
        
        # 6. Water Tank Level simulation (%)
        # Drops when the pump runs. If pump is off, level remains stable.
        if pump_active and self.water_level > 0:
            self.water_level -= 4.0  # Consumes 4% of tank volume per cycle
            if self.water_level < 0:
                self.water_level = 0.0
        else:
            # Simulated slow refill (like rain or rain harvesting) with 5% chance
            if random.random() < 0.05:
                self.water_level = min(100.0, self.water_level + 15.0)
                
        self.water_level = round(self.water_level, 1)
        
        return {
            "timestamp_index": self.cycle_count,
            "hour_of_day": hour,
            "temperature": temperature,
            "humidity": humidity,
            "light_lux": light_intensity,
            "soil_moisture": self.soil_moisture,
            "water_level": self.water_level
        }
