"""Lists the cameras OpenCV can open and shows the one you choose. Press q to quit."""
import cv2

for i in range(4):
    cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
    ok, frame = cap.read()
    print("Camera", i, "works" if ok else "not available")
    cap.release()

cam = int(input("Which camera number to open? "))
cap = cv2.VideoCapture(cam, cv2.CAP_DSHOW)
while True:
    ok, frame = cap.read()
    if not ok:
        print("Cannot open camera")
        break
    cv2.imshow("Camera test (q to quit)", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
