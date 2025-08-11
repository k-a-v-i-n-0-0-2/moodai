from deepface import DeepFace
import cv2

class EmotionDetector:
    def __init__(self):
        # Models auto-download to ~/.deepface/weights on first run
        pass

    def detect_emotion(self, frame):
        try:
            result = DeepFace.analyze(
                img_path=frame,
                actions=['emotion'],
                enforce_detection=False,
                detector_backend='opencv',
                silent=True
            )
            return result[0]['dominant_emotion']
        except Exception as e:
            print(f"Emotion detection error: {e}")
            return None