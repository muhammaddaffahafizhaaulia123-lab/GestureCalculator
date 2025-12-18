# finger_counter.py

class FingerCounter:
    def __init__(self):
        self.finger_tips = [4, 8, 12, 16, 20]  # landmark ujung jari

    def count_fingers(self, hand_landmarks):
        """
        Mengembalikan jumlah jari yang terangkat (0–5).
        hand_landmarks = 21 titik MediaPipe.
        """
        fingers = []

        # Jempol
        if hand_landmarks[self.finger_tips[0]].x < hand_landmarks[self.finger_tips[0] - 1].x:
            fingers.append(1)
        else:
            fingers.append(0)

        # Jari telunjuk–kelingking
        for tip in self.finger_tips[1:]:
            if hand_landmarks[tip].y < hand_landmarks[tip - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        return sum(fingers)
