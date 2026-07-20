import cv2
import time

camera = cv2.VideoCapture(0)
faceCascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

faceMissingSince = None

while camera.isOpened():
    flag, frame = camera.read()
    if flag == False:
        break

    grayFrame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = faceCascade.detectMultiScale(grayFrame, scaleFactor=1.1, minNeighbors=5)
    frame = cv2.flip(frame,1)
    cv2.imshow("Camera", frame)
    cv2.waitKey(10)
    if len(faces) > 0:
        faceMissingSince = None
        #if len(faces)>1:
           # print("More than 1 person detected")
    else:
        if faceMissingSince == None:
            faceMissingSince = time.time()
        else:
            if time.time() - faceMissingSince >= 3:
                print("FACE MISSING - FLAGGED")
                faceMissingSince = None

camera.release()
cv2.destroyAllWindows()