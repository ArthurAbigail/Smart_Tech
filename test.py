from gpiozero import DistanceSensor
from time import sleep

sensor = DistanceSensor(echo=18, trigger=17)
sensor2 = DistanceSensor(echo=23, trigger=22)
while True:
    print('Distance 1: ', sensor.distance * 100)
    print('Distance 2: ', sensor2.distance * 100)
    sleep(1)
