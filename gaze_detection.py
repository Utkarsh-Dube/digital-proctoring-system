import cv2
import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

LEFT_EYE_LEFT = 33
LEFT_EYE_RIGHT = 133
LEFT_IRIS = [468, 469, 470, 471, 472]

camera = cv2.VideoCapture(0)
ratio = None
while True:

    ret, frame = camera.read()


    if not ret:
        break
    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_mesh.process(rgb)

    direction = "NO FACE"

    if results.multi_face_landmarks:

        face = results.multi_face_landmarks[0]

        left_corner = face.landmark[LEFT_EYE_LEFT]
        right_corner = face.landmark[LEFT_EYE_RIGHT]

        iris_x = 0

        for idx in LEFT_IRIS:
            iris_x += face.landmark[idx].x

        iris_x /= len(LEFT_IRIS)

        eye_width = right_corner.x - left_corner.x

        if eye_width != 0:

            ratio = (iris_x - left_corner.x) / eye_width

            if ratio < 0.35:
                direction = "LEFT"
            elif ratio > 0.65:
                direction = "RIGHT"
            else:
                direction = "CENTER"

            cv2.putText(
                frame,
                f"{direction} ({ratio:.2f})",
                (30, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )

    cv2.imshow("Gaze Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()