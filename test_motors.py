from buildhat import Motor
from time import sleep

# Initialize motors
motor_left = Motor('A')
motor_right = Motor('B')

def stop():
    """Stop both motors"""
    motor_left.stop()
    motor_right.stop()

def forward():
    """Move forward"""
    motor_left.start(50)
    motor_right.start(-50)

def backward():
    """Move backward"""
    motor_left.start(-50)
    motor_right.start(50)

def left():
    """Turn left"""
    motor_left.start(50)
    motor_right.start(50)

def right():
    """Turn right"""
    motor_left.start(-50)
    motor_right.start(-50)

# Test sequence
print("Testing motors...")
print("Forward 1 second")
forward()
sleep(1)
stop()
sleep(0.5)

print("Backward 1 second")
backward()
sleep(1)
stop()
sleep(0.5)

print("Right turn 1 second")
right()
sleep(1)
stop()
sleep(0.5)

print("Left turn 1 second")
left()
sleep(1)
stop()

print("Test complete!")