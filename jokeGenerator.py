from adb120 import *
import serial
import requests
import random
import json
import random
import re
import time

port = "COM0"
startIndex = 0

with open('config', 'r') as f:
    lines = f.readlines()
    port = lines[0].strip()
        
        
print(port)


def getSerial():
    ser = None
    try:
        ser = serial.Serial(port, baudrate=9600, timeout=1, parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE, bytesize=serial.EIGHTBITS)
    except:
        pass
    return ser

def CelsiusToFahrenheit(celsius):
    return celsius * 9 / 5 + 32

quotes = []
def getQuotes():
    with open('quotes2db.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        for line in lines:
            temp = line.replace('"', '').replace('(', '').replace(')', '').replace('-', '')
            quotes.append(temp)
    return quotes
        


keywords = ["engineer", "engineering", "science","war"]

url =  "https://icanhazdadjoke.com/"
dirtyjokeUrl = "http://dirty.jokeybot.com/api/joke"
humorUrl = "https://api.humorapi.com/jokes/search"
apikey="your api key here"


UserAgent = "User-Agent: adb120Updater your github username here "
def updateJoke():
    global startIndex
    ser = getSerial()
    if ser:
        origin = random.choice([1,2])
        origin =2 #disable humorapi for now
        if origin == 1:
            response = requests.get(humorUrl + apikey + "keywords="+ ",".join(keywords) + "max-length=60", headers={"Accept": "application/json"})
            print(response)
            data = response.json()
            print(data)
            joke = data['joke']
            print(data['joke'])

            #get current date
            currentDate = time.strftime("%m%d%y", time.localtime())
            #set Date
            ser.write(setDate(currentDate))

            currentTime = time.strftime("%H%M", time.localtime())

            #set 18:34
            ser.write(setTime(currentTime))
    
            # get random quote from quotedb
            createUpdatableMessage(ser, joke)
            ser.close()

        elif origin == 2:
            quotes = getQuotes()
            if len(quotes) == 0:
                print("No quotes found")
                ser.close()
                return
            numberOfQuotes = len(quotes)-1
            #quote = random.choice(quotes)
            if startIndex > numberOfQuotes:
                startIndex = 0
            quote = quotes[startIndex] 
            startIndex += 1
            quote = quote.replace('\u2013', '-')
            print(quote)

            #get current date
            currentDate = time.strftime("%m%d%y", time.localtime())
            #set Date
            ser.write(setDate(currentDate))

            currentTime = time.strftime("%H%M", time.localtime())

            #set 18:34
            ser.write(setTime(currentTime))
    
            # get random quote from quotedb
            createUpdatableMessage(ser, quote)
            ser.close()
        else:
            print("failed to get serial")


def updateTemp():
    ser = getSerial()
    if ser:
        URL = "https://api.open-meteo.com/v1/forecast?latitude=45.5971&longitude=-122.9934&current_weather=true"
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
    
        tf = round(temp,2)
        message = updateString(str(tf))
        print(message)
        ser.write(message)
        ser.close()
    else:
        print("failed to get serial")

updateJokeTimer = time.time()
updateTempTimer = time.time()
testTimerSpeed = time.time()

updateJoke()
updateTemp()

while True:
    try:
        elapsedTime = time.time()
        if elapsedTime - updateJokeTimer > 1800:
            updateJoke()
            updateTemp()
            updateJokeTimer = time.time()

        if elapsedTime - updateTempTimer > 300:
            updateTemp()
            updateTempTimer = time.time()
    except Exception as e:
        print(e)
        time.sleep(10)