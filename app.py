from flask import Flask,render_template
import sensor
import time
import smbus2
from adafruit_servokit import ServoKit

app = Flask(__name__)

bus = smbus2.SMBus(1)
LCD_ADDR = 0*27
kit = ServoKit(channels=16)  

def update_lcd(message):
    print("LCD Message:", message)

@app.route('/')
def index():
    bin_height = 22 # cm 
    # distance = sensor.get_distance()
    distance = 90
    fill_level = max(0, min(100, int((1 - distance / bin_height) * 100)))

    status = f"Bin: {fill_level}% full"
    update_lcd(status)


    if fill_level >= 90:
        kit[0].angle = 90 #open lid
    else:
        kit[0].angle = 0 #close lid

    return render_template("index.html",level=fill_level)
    