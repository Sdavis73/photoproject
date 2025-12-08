import serial
import time
from datetime import datetime

ser = serial.Serial('COM11', 115200, timeout=1)
log_file = open("light_log.csv", "a")

while True:
    line = ser.readline().decode().strip()
    if line:
        light, led = line.split(",")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_file.write(f"{timestamp},{light},{led}\n")
        print(f"{timestamp} | Light: {light} | LED: {led}")


