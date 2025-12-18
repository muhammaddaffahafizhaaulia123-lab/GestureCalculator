# hand_detector.py

import mediapipe as mp

class HandDetector:
    def __init__(self, max_hands=1, detection_conf=0.7, tracking_conf=0.7):
        self.max_hands = max_hands
        
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            max_num_hands=max_hands,
            min_detection_confidence=detection_conf,
            min_tracking_confidence=tracking_conf
        )
        self.mp_draw = mp.solutions.drawing_utils

    def detect(self, frame):
        """Return hand landmarks dari frame BGR OpenCV."""
        rgb = frame[:, :, ::-1]
        results = self.hands.process(rgb)
        return results

    def draw_landmarks(self, frame, results):
        """Gambar titik tangan pada frame."""
        if results.multi_hand_landmarks:
            for hand_landmark in results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(
                    frame, hand_landmark, self.mp_hands.HAND_CONNECTIONS
                )
        return frame
