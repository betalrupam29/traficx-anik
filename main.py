import cv2
import time

from pid import PID
import vision
import cnn_model
import motor
import config

prev_steering = 0
lost_frames = 0

pid = PID(config.KP, config.KI, config.KD)

cap = cv2.VideoCapture(0)

while True:
    start = time.time()

    ret, frame = cap.read()

    if not ret:
        motor.control(0, 0)
        break

    frame = cv2.resize(frame, (config.FRAME_WIDTH, config.FRAME_HEIGHT))

    edges = vision.preprocess(frame)
    r = vision.roi(edges)

    lc, conf = vision.lane_center(r)
    fc = r.shape[1] // 2

    turn = cnn_model.predict_turn(frame)

    if lc is None:
        lost_frames += 1
        steering = prev_steering
        speed = 20

        if lost_frames > config.MAX_LOST_FRAMES:
            motor.control(0, 0)
            break
    else:
        lost_frames = 0
        error = fc - lc
        steering = pid.compute(error)

    if turn == -1:
        steering -= 20
    elif turn == 1:
        steering += 20

    if abs(steering) > 80:
        speed = 25
    else:
        speed = config.BASE_SPEED

    if vision.detect_obstacle(frame):
        speed = 15
        steering += 20

    steering = 0.7 * prev_steering + 0.3 * steering
    prev_steering = steering

    steering = max(min(steering, 100), -100)
    speed = max(min(speed, 100), 0)

    motor.control(steering, speed)

    fps = 1 / (time.time() - start)
    print("FPS:", fps)