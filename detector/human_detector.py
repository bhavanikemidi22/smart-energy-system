import cv2

def detect_person():
    cap = cv2.VideoCapture(0)  # 0 for default webcam
    person_detected = False
    person_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    ret, frame = cap.read()
    if ret:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        persons = person_cascade.detectMultiScale(gray, 1.1, 4)
        if len(persons) > 0:
            person_detected = True
    cap.release()
    return person_detected
