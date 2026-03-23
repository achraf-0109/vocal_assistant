import pyfirmata
from pyfirmata import SERVO, STRING_DATA, util
from time import sleep, strftime

# set up port and board
port = 'COM3'
board = pyfirmata.Arduino(port)

# set up actuators
## two leds
led1 = board.get_pin("d:13:o")
led2 = board.get_pin("d:12:o")

## blink
def led(val):
    if val>=1:
        val = 1
    else:
        val = 0
    led1.write(val)

## one servo
servo1 = board.get_pin("d:10:o")
servo1.mode = SERVO

## move servo

def servo(angle):
    for i in range(angle):
        servo1.write(i)
        print(i)
        sleep(0.0001)

## read dht 11 temp
dht = board.get_pin("a:0:i")

def temp_humid():
    val = dht.read()
    print(val)
