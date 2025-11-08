import serial
import sys
from commands import *
import time

#set up the serial line with 8 n 1
ser = serial.Serial('COM6', baudrate=9600, timeout=1, parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE, bytesize=serial.EIGHTBITS)
test = "000000000001Z0002AAHELLO04".encode('utf-8')

def compileMessage(inputText):
    message = preamble()
    message += sendStartText()
    message += "E".encode('utf-8')
    message += "+".encode('utf-8')
    message += "+".encode('utf-8')
    message += b'\x31\x34'
    message += b'\x30\x32'
    message += "Hello World".encode('utf-8')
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
    message = preamble() #addresses all signs
    message += sendStartText() # start of text
    message += writeSpecialFunctions() #E special functions command
    message += setMemoryConfig() #$ memory config
    message += sendFileLable("A") #file label
    message += sendFileType("A") #file type
    message += unlockFile() #unlock file
    message += sendFileSizeInHex("0400") #file size
    message += sendStartTime() #start time
    message += sendEndTime() #end time
    message += sendCommand("m") #file label
    message += sendCommand("D") #dots picture
    message += sendCommand("U") #unlocked
    message += sendCommand("18") #rows 9 rows
    message += sendCommand("50") #60 columns
    message += sendCommand("2000") #monochrome
    message += sendFileLable("1") #file label
    message += sendFileType("B") #file type
    message += lockFile() #lock file
    message += sendFileSizeInHex("0020") #file size
    message += padding() #padding
    message += sendEndTransmission()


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
    message += sendText(inputText + " Temp : ")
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

def readRunSequence():
    message = preamble()
    message += sendStartText()
    message += readSpecialFunctions()
    message += ".".encode('utf-8')
    message += sendEndTransmission()
    return message

def readTextFile():
    message = preamble()
    message += sendStartText()
    message += "B".encode('utf-8')
    message += "A".encode('utf-8')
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
    message = updateString(inputText)
    ser.write(message)

def createMessae(ser, inputText):
    message = compileMessage(inputText)
    print(message)
    ser.write(message)

def cR():
    return b'\x0D'

def readPicture(filename):
    data = "".encode('utf-8')
    with open(filename, "r")as file:
        lines = file.readlines()
        for line in lines:
            data += line.replace(" ", "").encode('utf-8')
            data += cR()

    return data

def writeDots():
    message = preamble()
    message += sendStartText()
    message += b'\x49'
    message += sendFileLable("m")
    message += "1850".encode('utf-8')
    message += readPicture("output.txt")
    message += sendEndTransmission()
    return message

def callDots(inputText):
    message = preamble()
    message += sendStartText()
    message += sendWriteText()
    message += sendFileLable("A")
    message += sendText(inputText)
    message += cR()
    message += b'\x13'
    message += cR()
    message += callDotsFile()
    message += sendFileLable("m")
    message += sendEndTransmission()

    return message

def setTime(time="0000"):
    message = preamble()
    message += sendStartText()
    message += b'\x45'
    message += b'\x20'
    message += time.encode('utf-8')
    message += sendEndTransmission()
    return message

if __name__ == "__main__":
    #get command line arguments
    inputText = ""
    if len(sys.argv) > 2:
        for arg in sys.argv[1:]:
            try: 
                int(arg)
                for i in range(int(arg)):
                    inputText += " "
            except:
                inputText += " " + arg
        print(inputText)
        currentTime = time.strftime("%H%M", time.localtime())
        message = setTime(currentTime)
        print(message)
        ser.write(message)
    else:
        ser.close()
        exit()

    #standard message
    #createMessae(ser, inputText)

    #updatable message
    #createUpdatableMessage(ser, inputText)

    #clear memory
    #ser.write(clearMemory())

#    message = allocateMemory()
#    print(message)
#    ser.write(message)
#
#    time.sleep(1)
#
#    message = writeDots()
#    print(message)
#    ser.write(message)
#    time.sleep(1)
#
    ser.write(callDots(inputText))
    #ser.write(readTextFile())
    #time.sleep(2)
    
#
#    time.sleep(1)

#    #read memory
#    ser.write(readMemory())
#
#    #read run time table
#    #ser.write(readRunTimeTable())
#
#    #read run sequence
#    #ser.write(readRunSequence())
#
#    time.sleep(1)
    #reply = ser.read(ser.inWaiting())
    #print(reply)
#

    #ser.write(setTime())
    #priority message
    #message = priorityMessage("**Meeting/Reunion**")
    #message = deletePriorityMessage()

    #message = writeDots()

    #message = callDots("Hello World")


    #allocate dots




    ser.close()