#!/usr/bin/env python3
"""
IoT Smart Agriculture Monitoring System - Console Dashboard
Author: Smart Farming Solutions

This module displays sensor readings, actuator statuses, and alerts as a
highly visual, color-coded ASCII dashboard in the terminal.
"""

try:
    from colorama import init, Fore, Back, Style
    # Initialize colorama for cross-platform ANSI support
    init(autoreset=True)
except ImportError:
    # Dynamic fallback: If colorama is missing, return empty strings for colors
    class DummyColorama:
        def __getattr__(self, name):
            return ""
    Fore = DummyColorama()
    Back = DummyColorama()
    Style = DummyColorama()

class ConsoleDashboard:
    def __init__(self):
        pass
        
    def _generate_bar(self, value, min_val, max_val, length=20, color=Fore.GREEN):
        """
        Helper method to generate an ASCII progress bar.
        """
        # Constrain value
        constrained = max(min_val, min(max_val, value))
        fraction = (constrained - min_val) / (max_val - min_val) if max_val != min_val else 0
        filled_length = int(round(length * fraction))
        bar = "█" * filled_length + "░" * (length - filled_length)
        return f"{color}[{bar}]{Style.RESET_ALL}"

    def render(self, sensor_readings, decisions, alerts):
        """
        Renders a comprehensive telemetry table in the terminal.
        
        Args:
            sensor_readings (dict): Simulated sensor metrics.
            decisions (dict): Engine actuator decisions.
            alerts (list): AlertManager notifications list.
        """
        moisture = sensor_readings["soil_moisture"]
        temp = sensor_readings["temperature"]
        hum = sensor_readings["humidity"]
        light = sensor_readings["light_lux"]
        water = sensor_readings["water_level"]
        cycle = sensor_readings["timestamp_index"]
        hour = sensor_readings["hour_of_day"]
        
        # Determine color states for sensors
        moisture_color = Fore.GREEN
        if moisture < 15.0:
            moisture_color = Fore.RED + Style.BRIGHT
        elif moisture < 35.0:
            moisture_color = Fore.YELLOW
            
        water_color = Fore.GREEN
        if water < 15.0:
            water_color = Fore.RED + Style.BRIGHT
        elif water < 30.0:
            water_color = Fore.YELLOW
            
        temp_color = Fore.GREEN
        if temp > 35.0 or temp < 10.0:
            temp_color = Fore.RED + Style.BRIGHT
        elif temp > 32.0 or temp < 15.0:
            temp_color = Fore.YELLOW
            
        # Draw Dashboard Frame
        print(f"\n{Fore.CYAN}{'='*60}")
        print(f"{Fore.CYAN}  SMART FARMING IoT DASHBOARD | CYCLE: {cycle:03d} | TIME: {hour:02d}:00")
        print(f"{Fore.CYAN}{'='*60}")
        
        # Sensor Readings with Progress Bars
        print(f" {Fore.WHITE}{Style.BRIGHT}SENSOR METRICS:")
        print(f"  Soil Moisture: {self._generate_bar(moisture, 0, 100, 20, moisture_color)} {moisture_color}{moisture:5.1f}%")
        print(f"  Temperature:   {self._generate_bar(temp, 10, 45, 20, temp_color)} {temp_color}{temp:5.1f}°C")
        print(f"  Humidity:      {self._generate_bar(hum, 0, 100, 20, Fore.BLUE)} {Fore.BLUE}{hum:5.1f}%")
        print(f"  Light Lux:     {self._generate_bar(light, 0, 10000, 20, Fore.YELLOW)} {Fore.YELLOW}{light:5.0f} Lux")
        print(f"  Water Level:   {self._generate_bar(water, 0, 100, 20, water_color)} {water_color}{water:5.1f}%")
        
        # Divider
        print(f" {Fore.CYAN}{'-'*58}")
        
        # Actuators Statuses
        print(f" {Fore.WHITE}{Style.BRIGHT}ACTUATOR STATUSES:")
        
        pump_lbl = f"{Back.GREEN}{Fore.BLACK} RUNNING {Style.RESET_ALL}" if decisions["pump_active"] else f"{Back.WHITE}{Fore.BLACK}  IDLE   {Style.RESET_ALL}"
        fan_lbl = f"{Back.GREEN}{Fore.BLACK} RUNNING {Style.RESET_ALL}" if decisions["fan_active"] else f"{Back.WHITE}{Fore.BLACK}  IDLE   {Style.RESET_ALL}"
        light_lbl = f"{Back.GREEN}{Fore.BLACK} ACTIVE  {Style.RESET_ALL}" if decisions["grow_light_active"] else f"{Back.WHITE}{Fore.BLACK} DEACTIVE{Style.RESET_ALL}"
        
        print(f"  Water Irrigation Pump:   {pump_lbl} -> {Fore.LIGHTBLACK_EX}{decisions['reasons']['pump']}")
        print(f"  Ventilation Cooling Fan: {fan_lbl} -> {Fore.LIGHTBLACK_EX}{decisions['reasons']['fan']}")
        print(f"  Supplemental Grow Light: {light_lbl} -> {Fore.LIGHTBLACK_EX}{decisions['reasons']['light']}")
        
        # Divider
        print(f" {Fore.CYAN}{'-'*58}")
        
        # Alerts Display
        print(f" {Fore.WHITE}{Style.BRIGHT}SYSTEM ALERTS:")
        if not alerts:
            print(f"  {Fore.GREEN}✓ System Healthy: All variables operating in nominal margins.")
        else:
            for alert in alerts:
                sev = alert["severity"]
                if sev == "CRITICAL":
                    prefix = f"{Back.RED}{Fore.WHITE} CRITICAL {Style.RESET_ALL}"
                    msg_color = Fore.RED
                else:
                    prefix = f"{Back.YELLOW}{Fore.BLACK} WARNING  {Style.RESET_ALL}"
                    msg_color = Fore.YELLOW
                print(f"  {prefix} {msg_color}{alert['message']}")
                
        print(f"{Fore.CYAN}{'='*60}\n")
