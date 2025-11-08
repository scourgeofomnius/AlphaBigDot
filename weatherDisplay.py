import requests
import serial
import time
from adb120 import *


def CelsiusToFahrenheit(celsius):
    return celsius * 9 / 5 + 32

URL = "https://api.open-meteo.com/v1/forecast?latitude=45.5971&longitude=-122.9934&current_weather=true"

def get_temperature():
    temp = 0
    try:
        response = requests.get(URL)
        data = response.json()
        temp = data["current_weather"]["temperature"]
        try:
            temp = float(temp)
            temp = CelsiusToFahrenheit(temp)
            print(f"Current temperature: {temp}°F")
        except:
            print(f"Current temperature: {temp}°C")
    except Exception as e:
        print(f"Error: {e}")
    return temp

while True:
    ser = serial.Serial('COM4', baudrate=9600, timeout=1, parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE, bytesize=serial.EIGHTBITS)
    tf = round(get_temperature(),2)
    message = updateString(str(tf))
    print(message)
    ser.write(message)
    #get time in format HhMm
    currentTime = time.strftime("%H%M", time.localtime())
    message = setTime(currentTime)
    print(message)
    ser.write(message)
    ser.close()
    time.sleep(300)  # Wait for 5 minutes



abd120.ser.close()
