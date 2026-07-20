import cv2
import mediapipe as mp
import config

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(max_num_faces=1,refine_landmarks=True,min_tracking_confidence=0.5,
                                  min_detection_confidence=0.5)
LEFT_EYE_LEFT = 33
LEFT_EYE_RIGHT  = 133
LEFT_EYE_TOP = 159
LEFT_EYE_BOTTOM = 145
LEFT_IRIS = [468,469,470,471,472]

def get_ratios(face_landmarks):
    left_corner = face_landmarks.landmark[LEFT_EYE_LEFT]
    right_corner = face_landmarks.landmark[LEFT_EYE_RIGHT]
    top = face_landmarks.landmark[LEFT_EYE_TOP]
    bottom = face_landmarks.landmark[LEFT_EYE_BOTTOM]

    iris_x = sum(face_landmarks.landmark[i].x for i in LEFT_IRIS)/len(LEFT_IRIS)
    iris_y = sum(face_landmarks.landmark[i].y for i in LEFT_IRIS)/len(LEFT_IRIS)
    eye_width = right_corner.x-left_corner.x
    eye_height = bottom.y-top.y

    h_ratio = (iris_x-left_corner.x)/eye_width if eye_width !=0 else None
    v_ratio = (iris_y - top.y) / eye_height if eye_height != 0 else None
    return h_ratio,v_ratio

def is_looking_at_screen(h_ratio,v_ratio):
    if h_ratio is None or v_ratio is None:
        return False
    within_h = config.GAZE_MIN_H <= h_ratio <= config.GAZE_MAX_H
    within_v = config.GAZE_MIN_V <= v_ratio <= config.GAZE_MAX_V

    return within_v and within_h

if __name__ == "__main__":
    camera = cv2.VideoCapture(0)

    while True:
        ret, frame = camera.read()
        if not ret:
            break
        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = face_mesh.process(rgb)

        on_screen = False
        if results.multi_face_landmarks:
            h_ratio, v_ratio = get_ratios(results.multi_face_landmarks[0])
            on_screen = is_looking_at_screen(h_ratio, v_ratio)

        label = "ON SCREEN" if on_screen else "LOOKING AWAY"
        color = (0, 255, 0) if on_screen else (0, 0, 255)
        cv2.putText(frame, label, (30, 470), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
        cv2.imshow("Gaze Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()

