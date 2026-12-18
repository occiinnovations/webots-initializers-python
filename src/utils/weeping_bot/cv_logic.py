import cv2
import main as mpy


def start_camera():
    print("first")
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    cap = cv2.VideoCapture(0)
    print("second")
    while True:
        _, frame = cap.read()
        if not _:
            continue
        print("third")
        faces = face_cascade.detectMultiScale(frame, 1.3, 5)

        if len(faces) < 1:
            print("fourth fourth fourth fourth")
            mpy.weeping_run.set()

        else:
            print("FIFTH NOT WORKING")
            mpy.weeping_run.clear()
