import sys
sys.path.append('~/Dexter/GrovePi/Software/Python')
import time
import grovepi
from grove_rgb_lcd import *

# Grove Ultrasonic Ranger connectd to digital port 2
ultrasonic_ranger = 2
# potentiometer connected to analog port A0 as input
potentiometer = 0
grovepi.pinMode(potentiometer,"INPUT")

# clear lcd screen before starting main loop
setText("")

while True:
  try:
    # TODO:read distance value from Ultrasonic Ranger and print distance on LCD
    dist = grovepi.ultrasonicRead(ultrasonic_ranger)

    # TODO: read threshold from potentiometer
    thresh = grovepi.analogRead(potentiometer)
    
    # TODO: format LCD text according to threshhold
    status = ""
    if dist < thresh:
        status = " OBJ PRES"
    
    # Line 1: Threshold and status (must be max 16 chars)
    line1 = (str(thresh) + status).ljust(16)
    # Line 2: Raw distance
    line2 = str(dist).ljust(16)
    
    # Update LCD using the no-refresh function to prevent flickering
    setText_norefresh(line1 + "\n" + line2)
    
    # 200ms sleep as requested in the lab
    time.sleep(0.2)
    
  except IOError:
    print("Error")
  except KeyboardInterrupt:
    setText("")
    break