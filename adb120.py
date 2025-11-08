import serial
import sys
import struct
from commands import *
import time


def compileMessage(inputText):
    message = preamble()
    message += sendStartText()
    message += sendCommand("A")
    message += sendTextFileLable()
    message += slowMode()
    message += sendText(inputText)
    message += sendEndTransmission()
    return message

def priorityMessage(inputText):
    message = preamble()
    message += sendStartText()
    message += sendCommand("A")
    message += writePriorityText()
    message += sendMode()
    message += sendLinePosition()
    message += sendFlashMode()
    message += slowMode()
    message += sendText(inputText)
    message += sendEndTransmission()
    return message

def deletePriorityMessage():
    message = preamble()
    message += sendStartText()
    message += sendCommand("A")
    message += writePriorityText()
    message += sendEndTransmission()
    return message
def writeMessage2(inputText):
    message = preamble()
    message += sendStartText()
    message += sendCommand("A")
    message += sendFileLable("B")
    message += sendText(inputText)
    message += sendEndTransmission()
    return message

def allocateMemory():
    message = preamble()
    message += sendStartText()
    message += writeSpecialFunctions()
    message += setMemoryConfig()
    message += sendFileLable("A")
    message += sendFileType("A")
    message += unlockFile()
    message += sendFileSizeInHex("0400")
    message += sendStartTime()
    message += sendEndTime()
    message += sendFileLable("1")
    message += sendFileType("B")
    message += lockFile()
    message += sendFileSizeInHex("0020")
    message += padding()
    message += sendEndTransmission()
    return message


def writeTextToCallString(inputText):
    message = preamble()
    message += sendStartText()
    message += sendWriteText()
    message += sendFileLable("A")
    message += slowMode()
    message += sendMode()
    message += sendLinePosition()
    #message += sendFlashMode()
    message += sendHoldMode()
    message += sendText(inputText + " ")
    message += b'\x13'
    message += b'\x0D'
    message += sendText("T: ")                    
    message += callString()
    message += sendFileLable("1")
    message += sendEndTransmission()

    return message

def clearMemory():
    message = preamble()
    message += sendStartText()
    message += writeSpecialFunctions()
    message += "$".encode('utf-8')
    message += sendEndTransmission()
    return message

def updateString(inputText):
    message = preamble()
    message += sendStartText()
    message += writeStringFile()
    message += sendFileLable("1")
    message += sendText(inputText)
    message += sendEndTransmission()
    return message

def readMemory():
    message = preamble()
    message += sendStartText()
    message += readSpecialFunctions()
    message += "$".encode('utf-8')
    message += sendEndTransmission()
    return message

def readRunTimeTable():
    message = preamble()
    message += sendStartText()
    message += readSpecialFunctions()
    message += ")".encode('utf-8')
    message += sendEndTransmission()
    return message

def readTime():
    message = preamble()
    message += sendStartText()
    message += readSpecialFunctions()
    message += b'\x20'
    message += sendEndTransmission()
    return message

def readRunSequence():
    message = preamble()
    message += sendStartText()
    message += readSpecialFunctions()
    message += ".".encode('utf-8')
    message += sendEndTransmission()
    return message

def createUpdatableMessage(ser, inputText):
    message = allocateMemory()
    print(message)
    ser.write(message)
    time.sleep(1)

    message = writeTextToCallString(inputText)
    print(message)
    ser.write(message)
    time.sleep(1)

    message = updateString("0")
    print(message)
    ser.write(message)

def updateMessage(ser, inputText):
    message = updateString()
    ser.write(message)

def createMessae(ser, inputText):
    message = compileMessage(inputText)
    print(message)
    ser.write(message)


def setTime(time = "0000"):
    message = preamble()
    message += sendStartText()
    message += b'\x45'
    message += b'\x20'
    message += time.encode('utf-8')
    message += sendEndTransmission()
    return message

if __name__ == "__main__":
    isPriority = False
    deletePriority = False
    #set up the serial line with 8 n 1
    ser = serial.Serial('COM4', baudrate=9600, timeout=1, parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE, bytesize=serial.EIGHTBITS)
    #raw encode time for testing 
    # updatetime = "000000000001Z0002AAHELLO04".encode('utf-8')
    
    #get command line arguments
    inputText = ""
    if len(sys.argv) > 2:
        for arg in sys.argv[1:]:
            switch (arg):
                case "+p":
                    isPriority = True
                    break
                case "-p":
                    deletePriority = True
                    break
                inputText += "_" + arg
        print(inputText)
    else:
        ser.close()
        exit()

    #standard message
    #createMessae(ser, inputText)

    #updatable message
    if isPriority:
        message = priorityMessage(inputText)
        ser.write(message)
    elif deletePriority:
        message = deletePriorityMessage()
        ser.write(message)
    else:
        createUpdatableMessage(ser, inputText)

    #clear memory
    #ser.write(clearMemory())

    #read time
    #ser.write(readTime())

    #set time
    #ser.write(setTime())

    #read memory
    #ser.write(readMemory())

    #read run time table
    #ser.write(readRunTimeTable())

    #read run sequence
    #ser.write(readRunSequence())

    time.sleep(2)
    reply = ser.read(ser.inWaiting())
    print(reply)

    #priority message
    #message = priorityMessage("**Meeting/Reunion**")
    #message = deletePriorityMessage()
    #ser.write(message)

    ser.close()