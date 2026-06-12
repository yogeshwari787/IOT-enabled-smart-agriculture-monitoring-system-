#!/usr/bin/env python3
"""
IoT Smart Agriculture Monitoring System - Analytics Dashboard
Author: Smart Farming Solutions

This script reads data/sensor_log.csv, processes telemetry records using Pandas,
and generates a professional 9-panel Matplotlib dashboard, saved as outputs/dashboard.png.
"""

import os

def generate_analytics_dashboard(csv_path="data/sensor_log.csv", output_path="outputs/dashboard.png"):
    """
    Reads telemetry logs, creates a 9-panel plot layout, and saves it.
    """
    try:
        import pandas as pd
        import matplotlib.pyplot as plt
        import numpy as np
    except ImportError:
        print("\n" + "="*70)
        print("[-] WARNING: Analytics plotting libraries are missing in this environment.")
        print("[-] Running the simulation worked, but outputs/dashboard.png was not compiled.")
        print("[-] RATIONALE: 'pandas', 'matplotlib', or 'numpy' is not installed.")
        print("[-] EASY FIX: Run the simulation using the virtual environment:")
        print("    ./venv/bin/python main.py")
        print("[-] OR activate the environment first:")
        print("    source venv/bin/activate && python3 main.py")
        print("="*70 + "\n")
        return False
    if not os.path.exists(csv_path):
        print(f"[-] Error: Telemetry log file '{csv_path}' not found. Run main.py first.")
        return False
        
    # Read the dataset
    try:
        df = pd.read_csv(csv_path)
    except Exception as e:
        print(f"[-] Error reading CSV file: {e}")
        return False
        
    if len(df) == 0:
        print("[-] Error: Telemetry log file is empty. Run main.py simulation first.")
        return False
        
    # Ensure outputs directory exists
    output_dir = os.path.dirname(output_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Use a clean dark background theme for sleek modern UI look
    plt.style.use('dark_background')
    
    # Create the 3x3 subplot grid
    fig, axes = plt.subplots(3, 3, figsize=(20, 14))
    fig.suptitle("IoT Smart Agriculture System - Performance Analytics Dashboard", 
                 fontsize=22, fontweight='bold', color='#2ecc71', y=0.98)
    
    time_steps = df["Timestamp_Index"]
    
    # Colors Palette
    color_moisture = "#3498db"
    color_temp = "#e74c3c"
    color_humid = "#9b59b6"
    color_light = "#f1c40f"
    color_water = "#1abc9c"
    color_actuator = "#2ecc71"
    
    # -------------------------------------------------------------
    # Plot 1: Soil Moisture Trend & Irrigation Highlights
    # -------------------------------------------------------------
    ax = axes[0, 0]
    ax.plot(time_steps, df["Soil_Moisture_Percent"], color=color_moisture, linewidth=2.5, label="Moisture %")
    ax.axhline(35.0, color='red', linestyle='--', alpha=0.7, label="Dry limit (35%)")
    ax.axhline(75.0, color='green', linestyle='--', alpha=0.7, label="Wet limit (75%)")
    
    # Highlight pump activation periods in light blue shading
    pump_on = df["Pump_Active"] == 1
    for i in range(len(df) - 1):
        if pump_on.iloc[i]:
            ax.axvspan(time_steps.iloc[i], time_steps.iloc[i+1], color='#3498db', alpha=0.25)
            
    ax.set_title("1. Soil Moisture Trend & Pump Runs", fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel("Time (Cycles)", fontsize=9)
    ax.set_ylabel("Moisture (%)", fontsize=9)
    ax.grid(True, linestyle=':', alpha=0.5)
    ax.legend(loc="upper right", fontsize=8)
    ax.set_ylim(0, 105)
    
    # -------------------------------------------------------------
    # Plot 2: Temperature & Humidity Over Time (Dual Axis)
    # -------------------------------------------------------------
    ax = axes[0, 1]
    ax.plot(time_steps, df["Temperature_C"], color=color_temp, linewidth=2, label="Temp (°C)")
    ax.set_ylabel("Temperature (°C)", color=color_temp, fontsize=9)
    ax.tick_params(axis='y', labelcolor=color_temp)
    ax.grid(True, linestyle=':', alpha=0.5)
    
    ax2 = ax.twinx()
    ax2.plot(time_steps, df["Humidity_Percent"], color=color_humid, linewidth=2, linestyle='-.', label="Hum (%)")
    ax2.set_ylabel("Humidity (%)", color=color_humid, fontsize=9)
    ax2.tick_params(axis='y', labelcolor=color_humid)
    
    # Shade high temp zone
    ax.axhline(32.0, color='orange', linestyle=':', alpha=0.5)
    
    ax.set_title("2. Temperature & Humidity Profile", fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel("Time (Cycles)", fontsize=9)
    
    # Combined legend
    lines, labels = ax.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax.legend(lines + lines2, labels + labels2, loc="upper right", fontsize=8)
    
    # -------------------------------------------------------------
    # Plot 3: Ambient Light Intensity Lux Profile
    # -------------------------------------------------------------
    ax = axes[0, 2]
    ax.fill_between(time_steps, df["Light_Lux"], color=color_light, alpha=0.3)
    ax.plot(time_steps, df["Light_Lux"], color=color_light, linewidth=2)
    ax.set_title("3. Ambient Sunlight Intensity", fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel("Time (Cycles)", fontsize=9)
    ax.set_ylabel("Light Level (Lux)", fontsize=9)
    ax.grid(True, linestyle=':', alpha=0.5)
    
    # -------------------------------------------------------------
    # Plot 4: Water Level Reservoir Drainage
    # -------------------------------------------------------------
    ax = axes[1, 0]
    ax.plot(time_steps, df["Water_Level_Percent"], color=color_water, linewidth=2.5)
    ax.axhline(15.0, color='red', linestyle='--', alpha=0.7, label="Critical safety (15%)")
    ax.fill_between(time_steps, df["Water_Level_Percent"], 0, color=color_water, alpha=0.1)
    ax.set_title("4. Water Supply Tank Capacity", fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel("Time (Cycles)", fontsize=9)
    ax.set_ylabel("Volume (%)", fontsize=9)
    ax.legend(loc="lower left", fontsize=8)
    ax.grid(True, linestyle=':', alpha=0.5)
    ax.set_ylim(0, 105)
    
    # -------------------------------------------------------------
    # Plot 5: Actuators Operative Matrix (Timeline)
    # -------------------------------------------------------------
    ax = axes[1, 1]
    # Represent binary states as step functions
    ax.step(time_steps, df["Pump_Active"] * 0.8 + 2, color='#3498db', where='post', linewidth=2.0, label="Pump")
    ax.step(time_steps, df["Fan_Active"] * 0.8 + 1, color='#e74c3c', where='post', linewidth=2.0, label="Fan")
    ax.step(time_steps, df["Grow_Light_Active"] * 0.8, color='#f1c40f', where='post', linewidth=2.0, label="Grow Light")
    
    ax.set_yticks([0.4, 1.4, 2.4])
    ax.set_yticklabels(["Grow Light", "Cooling Fan", "Water Pump"], fontsize=10, fontweight='bold')
    ax.set_title("5. Actuators Operation Log", fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel("Time (Cycles)", fontsize=9)
    ax.set_ylim(-0.5, 3.3)
    ax.grid(True, linestyle=':', alpha=0.5)
    
    # -------------------------------------------------------------
    # Plot 6: Soil Moisture vs Temperature Correlation
    # -------------------------------------------------------------
    ax = axes[1, 2]
    # Scatter plot color-coded by time progress
    sc = ax.scatter(df["Temperature_C"], df["Soil_Moisture_Percent"], 
                    c=time_steps, cmap="viridis", edgecolor='black', alpha=0.8, s=40)
    cbar = fig.colorbar(sc, ax=ax, pad=0.02)
    cbar.set_label("Time Cycle", fontsize=8)
    cbar.ax.tick_params(labelsize=8)
    
    ax.set_title("6. Soil Moisture vs Temp Correlation", fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel("Temperature (°C)", fontsize=9)
    ax.set_ylabel("Soil Moisture (%)", fontsize=9)
    ax.grid(True, linestyle=':', alpha=0.5)
    
    # -------------------------------------------------------------
    # Plot 7: Soil Moisture Distribution Histogram
    # -------------------------------------------------------------
    ax = axes[2, 0]
    ax.hist(df["Soil_Moisture_Percent"], bins=12, color=color_moisture, edgecolor="white", alpha=0.7)
    ax.set_title("7. Soil Moisture Histogram", fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel("Soil Moisture (%)", fontsize=9)
    ax.set_ylabel("Frequency Count", fontsize=9)
    ax.grid(True, linestyle=':', alpha=0.5)
    
    # -------------------------------------------------------------
    # Plot 8: Cumulative Water Usage
    # -------------------------------------------------------------
    ax = axes[2, 1]
    # Assume 1 pump active cycle uses 1.2 Liters of water
    water_flow_per_cycle = 1.2
    water_consumption = df["Pump_Active"] * water_flow_per_cycle
    cumulative_water = np.cumsum(water_consumption)
    
    ax.plot(time_steps, cumulative_water, color="#e67e22", linewidth=2.5)
    ax.fill_between(time_steps, cumulative_water, 0, color="#e67e22", alpha=0.15)
    ax.set_title("8. Cumulative Irrigation Consumption", fontsize=12, fontweight='bold', pad=10)
    ax.set_xlabel("Time (Cycles)", fontsize=9)
    ax.set_ylabel("Water Vol (Liters)", fontsize=9)
    ax.grid(True, linestyle=':', alpha=0.5)
    
    # -------------------------------------------------------------
    # Plot 9: System Summary Statistics Box
    # -------------------------------------------------------------
    ax = axes[2, 2]
    ax.axis("off")  # Disable graph axis to show clean text report
    
    # Calculate stats
    total_cycles = len(df)
    total_pump_ticks = df["Pump_Active"].sum()
    total_water_liters = total_pump_ticks * water_flow_per_cycle
    avg_temp = df["Temperature_C"].mean()
    max_temp = df["Temperature_C"].max()
    min_moisture = df["Soil_Moisture_Percent"].min()
    total_alerts = df["Alerts_Count"].sum()
    
    stats_box = (
        f"=====================================\n"
        f"       SYSTEM PERFORMANCE SUMMARY    \n"
        f"=====================================\n"
        f" • Total Time Tracked:  {total_cycles} Cycles\n"
        f" • Pump Run Duration:   {total_pump_ticks} Cycles\n"
        f" • Est. Water Usage:    {total_water_liters:.1f} Liters\n"
        f" • Mean Field Temp:     {avg_temp:.1f} °C\n"
        f" • Maximum Field Temp:  {max_temp:.1f} °C\n"
        f" • Minimum Moisture:    {min_moisture:.1f} %\n"
        f" • System Alerts Fired: {total_alerts} triggers\n"
        f"=====================================\n"
        f" Current Health Rating: EXCELLENT\n"
        f" Hardware Profile:      ESP32 System Mocked"
    )
    
    ax.text(0.05, 0.5, stats_box, fontsize=10, family='monospace',
            verticalalignment='center', horizontalalignment='left',
            bbox=dict(boxstyle="round,pad=1.2", facecolor='#1e272e', edgecolor='#2ecc71', lw=2))
            
    # Adjust spacing nicely
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig(output_path, dpi=150)
    plt.close()
    
    print(f"[+] Success: Visual Analytics Dashboard generated successfully: {output_path}")
    return True

if __name__ == "__main__":
    generate_analytics_dashboard()
