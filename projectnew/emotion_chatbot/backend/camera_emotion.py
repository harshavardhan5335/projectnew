import cv2
from deepface import DeepFace

def detect_face_emotion():

    cap = cv2.VideoCapture(0)

    detected_emotion = "neutral"

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        try:
            result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
            detected_emotion = result[0]['dominant_emotion']
        except:
            detected_emotion = "neutral"

        cv2.putText(frame,
                    f"Emotion: {detected_emotion}",
                    (20,50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,0),
                    2)

        cv2.imshow("Emotion Detection - Press Q to capture", frame)

        key = cv2.waitKey(1)

        if key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    return detected_emotion