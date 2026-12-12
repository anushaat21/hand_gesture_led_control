"""Hand gesture controlled LEDs.

The camera sees your hand, MediaPipe finds the fingers, and this script sends a
5-character message (for example 01100) to an Arduino over USB serial.
1 = finger up, 0 = finger down. Order: thumb, index, middle, ring, pinky.

Usage:
    python gesture.py --port COM10 --cam 0
"""
import argparse
import time

import cv2
import mediapipe as mp
import serial

parser = argparse.ArgumentParser(description="Hand gesture control of 5 LEDs through an Arduino")
parser.add_argument("--port", default="COM10", help="Arduino serial port (COM10, /dev/ttyACM0, ...)")
parser.add_argument("--cam", type=int, default=0, help="camera number (0 = laptop, 2 = DroidCam phone)")
args = parser.parse_args()

PORT = args.port
CAM = args.cam

ser = serial.Serial(PORT, 9600, timeout=1)
time.sleep(2)  # the Arduino resets when the port opens

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1,
                       min_detection_confidence=0.7,
                       min_tracking_confidence=0.6)

TIPS = [8, 12, 16, 20]  # index, middle, ring, pinky fingertip landmarks
NAMES = ["THU", "IND", "MID", "RNG", "PIN"]
WORDS = ["ZERO", "ONE", "TWO", "THREE", "FOUR", "FIVE"]
last, sent, prev = "", 0, time.time()

cap = cv2.VideoCapture(CAM, cv2.CAP_DSHOW)
while True:
    ok, frame = cap.read()
    if not ok:
        print("Camera not found")
        break
    frame = cv2.flip(frame, 1)
    res = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

    state = [0, 0, 0, 0, 0]
    hand_name = "NO HAND"
    if res.multi_hand_landmarks:
        lm = res.multi_hand_landmarks[0].landmark
        label = res.multi_handedness[0].classification[0].label
        hand_name = label.upper() + " HAND"

        # Thumb: compare sideways (x). Swap < and > if your thumb is reversed.
        if label == "Right":
            state[0] = int(lm[4].x < lm[3].x)
        else:
            state[0] = int(lm[4].x > lm[3].x)
        # Other fingers: tip higher on screen than the middle joint
        for i, tip in enumerate(TIPS):
            state[i + 1] = int(lm[tip].y < lm[tip - 2].y)

        mp_draw.draw_landmarks(frame, res.multi_hand_landmarks[0],
                               mp_hands.HAND_CONNECTIONS)

    msg = "".join(map(str, state))
    if msg != last:  # only send when the pattern changes
        ser.write((msg + "\n").encode())
        last = msg
        sent += 1

    now = time.time()
    fps = 1 / max(now - prev, 1e-6)
    prev = now

    h, w = frame.shape[:2]
    cv2.putText(frame, f"FPS {fps:.1f}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.putText(frame, hand_name, (w // 2 - 80, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    cv2.putText(frame, f"SENT {sent}", (w - 140, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.putText(frame, WORDS[sum(state)], (10, h - 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
    for i, n in enumerate(NAMES):
        color = (0, 255, 0) if state[i] else (100, 100, 100)
        cv2.putText(frame, n, (10 + i * 70, h - 15),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)

    cv2.imshow("Gesture Control (q to quit)", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

ser.write(b"00000\n")  # all LEDs off
cap.release()
ser.close()
cv2.destroyAllWindows()
