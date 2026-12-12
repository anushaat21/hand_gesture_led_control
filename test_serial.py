"""Lights the LEDs one by one to check the USB link to the Arduino."""
import time

import serial

PORT = "COM10"  # change to your Arduino port

ser = serial.Serial(PORT, 9600, timeout=1)
time.sleep(2)
for msg in ["10000", "01000", "00100", "00010", "00001", "11111", "00000"]:
    print("sending", msg)
    ser.write((msg + "\n").encode())
    time.sleep(0.7)
ser.close()
