#!/usr/bin/env python3
"""
IoT Smart Agriculture Monitoring System - Main Orchestrator
Author: Smart Farming Solutions

This is the main orchestrator program. It coordinates:
1. Sensor simulator updating.
2. Control logic threshold comparisons.
3. Alert notifications evaluations.
4. CSV logging storage.
5. ASCII real-time visualization.
6. Automatic Matplotlib dashboard compiling.
"""

import time
import argparse
import sys
from python_simulation.sensor_simulator import AgricultureSensorSimulator
from python_simulation.threshold_engine import ThresholdControlEngine
from python_simulation.alert_manager import AlertManager
from python_simulation.data_logger import TelemetryDataLogger
from dashboard.console_dashboard import ConsoleDashboard
from dashboard.plot_dashboard import generate_analytics_dashboard

def main():
    # Setup CLI command-line parameters
    parser = argparse.ArgumentParser(description="IoT Smart Agriculture Simulation Pipeline")
    parser.add_argument(
        "--cycles", 
        type=int, 
        default=50, 
        help="Number of iterations to run the simulation loop (default: 50)"
    )
    parser.add_argument(
        "--delay", 
        type=float, 
        default=0.1, 
        help="Delay in seconds between simulation steps (default: 0.1s)"
    )
    parser.add_argument(
        "--reset-logs", 
        action="store_true", 
        help="Wipes the previous sensor CSV log file before running"
    )
    args = parser.parse_args()

    print("[+] Starting Smart Agriculture IoT Simulation Pipeline...")
    
    # Initialize Core Components
    simulator = AgricultureSensorSimulator()
    engine = ThresholdControlEngine()
    alert_mgr = AlertManager()
    logger = TelemetryDataLogger()
    dashboard = ConsoleDashboard()
    
    if args.reset_logs:
        print("[+] Resetting previous sensor CSV records...")
        logger.clear_logs()

    # Seed initial actuator states for the first cycle
    pump_state = False
    fan_state = False
    light_state = False

    try:
        for step in range(1, args.cycles + 1):
            # 1. Read virtual telemetry representing the field
            sensor_data = simulator.read_sensors(
                pump_active=pump_state, 
                grow_light_active=light_state, 
                fan_active=fan_state
            )
            
            # 2. Evaluate warnings/critical limits
            alerts = alert_mgr.check_alerts(sensor_data)
            
            # 3. Formulate decisions for actuators
            decisions = engine.evaluate_decisions(sensor_data)
            
            # 4. Output ASCII display frame in the terminal
            dashboard.render(sensor_data, decisions, alerts)
            
            # 5. Log data to the CSV dataset
            logger.log_record(sensor_data, decisions, alerts)
            
            # Update actuator states for the next loop cycle
            pump_state = decisions["pump_active"]
            fan_state = decisions["fan_active"]
            light_state = decisions["grow_light_active"]
            
            # Throttle loop to allow readability
            time.sleep(args.delay)
            
    except KeyboardInterrupt:
        print("\n[-] Simulation interrupted by user.")
        
    print("\n[+] Simulation run finished.")
    print("[+] Compiling visual analytics dashboard...")
    
    # Render Matplotlib dashboard figure
    dashboard_created = generate_analytics_dashboard()
    
    if dashboard_created:
        print("[+] System update successfully completed! Repository datasets ready.")
        print("[+] Check: data/sensor_log.csv for raw tabular records.")
        print("[+] Check: outputs/dashboard.png for your visual analytics report.")
    else:
        print("[-] Warning: Failed to automatically build output plots.")

if __name__ == "__main__":
    main()
