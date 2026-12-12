"""Checks hand detection without the Arduino. Press q to quit."""
import cv2
import mediapipe as mp

CAM = 0  # 0 = laptop camera, 2 = phone (DroidCam)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1,
                       min_detection_confidence=0.7,
                       min_tracking_confidence=0.6)

cap = cv2.VideoCapture(CAM, cv2.CAP_DSHOW)
while True:
    ok, frame = cap.read()
    if not ok:
        print("Cannot open camera")
        break
    frame = cv2.flip(frame, 1)
    res = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    if res.multi_hand_landmarks:
        for h in res.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, h, mp_hands.HAND_CONNECTIONS)
    cv2.imshow("Hand test (q to quit)", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
