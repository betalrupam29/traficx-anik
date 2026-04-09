import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)

STEER_PIN = 18
MOTOR_PIN = 19

GPIO.setup(STEER_PIN, GPIO.OUT)
GPIO.setup(MOTOR_PIN, GPIO.OUT)

steer_pwm = GPIO.PWM(STEER_PIN, 50)
motor_pwm = GPIO.PWM(MOTOR_PIN, 50)

steer_pwm.start(0)
motor_pwm.start(0)

def control(steering, speed):
    steer_duty = 7.5 + (steering / 100) * 5
    speed_duty = speed / 10

    steer_pwm.ChangeDutyCycle(steer_duty)
    motor_pwm.ChangeDutyCycle(speed_duty)