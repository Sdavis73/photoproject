# \# photoproject

# 

# This project demonstrates a complete sensor-actuator-host workflow using an ESP32 microcontroller, a photoresistor (LDR), and a PC-based Python logger. It monitors ambient light levels and controls an LED based on a threshold, while logging data to a CSV file for analysis.

# 

# ---

# 

# \## 📦 Folder Structure

photoproject/ │── firmware/ │   ├── main.py       # MicroPython code for ESP32 │   └── pc/ │       └── host.py   # Python script for PC logging │── docs/             # Circuit diagrams, notes │── logs/             # CSV logs from host.py │── README.md │── .gitignore

---



\## 🔧 ESP32 Firmware (`firmware/main.py`)



\- Reads analog light levels from an LDR via ADC pin 34.

\- Controls an LED on pin 2 based on a brightness threshold.

\- Prints light level and LED state over serial in CSV format.



```python

print(f"{light\_value},{led.value()}")



&nbsp;PC Host Script ()

• 	Connects to ESP32 via serial (, 115200 baud).

• 	Reads and parses CSV-formatted data from ESP32.

• 	Logs timestamped entries to .

• 	Displays real-time light and LED status in terminal.

