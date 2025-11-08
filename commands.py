def hex2bin(hex):
    return bin(int(hex, 16))[2:]

def preamble(address = "00"):
    temp = sendNull()
    temp += sendStart()
    temp += sendListen()
    temp += sendAddres(address)
    return temp

def sendNull():
    temp = b''
    for i in range(5):
        temp += b'\x00'
    return temp

def sendStart():
    return b'\x01'

def sendListen():
    return b'\x5A'

def sendMode():
    return b'\x1B'

def sendAddres(address = "00"):
    return address.encode('utf-8')

def sendStartText():
    return b'\x02'

def sendCommand(command = "A"):
    return command.encode('utf-8')

def sendTextFileLable():
    return b'\x41'

def sendText(text):
    return text.encode('utf-8')

def sendEndTransmission():
    return b'\x04'

def writeSpecialFunctions():
    return "E".encode('utf-8')

def setMemoryConfig():
    return "$".encode('utf-8')

def sendFileLable(label):
    return label.encode('utf-8')

def sendFileType(type):
    return type.encode('utf-8')

def unlockFile():
    return "U".encode('utf-8')

def sendFileSizeInHex(hex):
    return hex.encode('utf-8')

def sendStartTime():
    return "FF".encode('utf-8')

def sendEndTime():
    return "00".encode('utf-8')

def lockFile():
    return "L".encode('utf-8')

def padding():
    return "0000".encode('utf-8')

def sendWriteText():
    return "A".encode('utf-8')

def sendLinePosition():
    return b'\x22'

def sendHoldMode():
    return "b".encode('utf-8')

def callString():
    return b'\x10'

def callDotsFile():
    return b'\x14'

def writeStringFile():
    return "G".encode('utf-8')

def sendFlashMode():
    return 'c'.encode('utf-8')

def readSpecialFunctions():
    return "F".encode('utf-8')

def slowMode():
    return b'\x15'

def noHoldSpeed():
    return b'\x09'

def writePriorityText():
    return b'\x30'
