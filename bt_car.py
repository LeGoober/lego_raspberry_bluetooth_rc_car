from buildhat import Motor
from bluedot import BlueDot
from signal import pause

# Initialize motors
motor_left = Motor('A')
motor_right = Motor('B')

# Initialize Bluetooth controller
dot = BlueDot()

def stop():
    """Stop both motors"""
    motor_left.stop()
    motor_right.stop()

def forward():
    """Move car forward"""
    motor_left.start(-100)
    motor_right.start(100)

def backward():
    """Move car backward"""
    motor_left.start(100)
    motor_right.start(-100)

def right():
    """Turn car right"""
    motor_left.start(-100)
    motor_right.start(-100)

def left():
    """Turn car left"""
    motor_left.start(100)
    motor_right.start(100)

def move(pos):
    """Handle Blue Dot touch positions"""
    if pos.top:
        forward()
    elif pos.bottom:
        backward()
    elif pos.left:
        left()
    elif pos.right:
        right()

# Set up Blue Dot event handlers
dot.when_pressed = move
dot.when_released = stop
dot.when_moved = move

# Keep the program running
print("Bluetooth car controller ready!")
print("Connect with Blue Dot app to control the car")
pause()