from bluedot import BlueDot

dot = BlueDot()

print('Waiting for Bluetooth connection...')
print('Open Blue Dot app and connect to "raspberrypi"')

dot.wait_for_press()
print("Connected! Touch detected.")