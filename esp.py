import serial
from time import strftime

ser = serial.Serial('COM4', 9600)

def temp_humid():
    values = ser.readline().decode().split(" ")
    temp = float(values[0])
    humid = float(values[1])
    return temp, humid

## one lcd to tell clock
def clock():
    clock_val = strftime("%I: %M: %S %p")
    mssg = "  Morocco Clock\n"+clock_val
    return mssg

while True:
    ser.write(clock().encode())