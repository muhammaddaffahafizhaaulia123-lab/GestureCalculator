class GestureRecognizer:
    """
    Mendeteksi angka (1–5), operator, "=" dan reset.
    """
    def __init__(self):
        pass

    def finger_state(self, lm):
        """Return state jari: (thumb, index, middle, ring, pinky)"""

        thumb_open  = lm[4].x > lm[3].x      # asumsi tangan kanan
        index_open  = lm[8].y < lm[6].y
        middle_open = lm[12].y < lm[10].y
        ring_open   = lm[16].y < lm[14].y
        pinky_open  = lm[20].y < lm[18].y

        return thumb_open, index_open, middle_open, ring_open, pinky_open

    def detect(self, lm):

        thumb, index, middle, ring, pinky = self.finger_state(lm)
        total_open = sum([thumb, index, middle, ring, pinky])

        # ==========================================
        #  "="  → Kepalan tangan (semua jari tutup)
        # ==========================================
        if total_open == 0:
            return {"type": "equal"}

        # ==========================================
        # RESET → Jempol saja terbuka
        # ==========================================
        if thumb and not index and not middle and not ring and not pinky:
            return {"type": "reset"}

        # -----------------------
        #     ANGKA
        # -----------------------
        if index and not middle and not ring and not pinky:
            return {"type": "number", "value": 1}

        if index and middle and not ring and not pinky:
            return {"type": "number", "value": 2}

        if index and middle and ring and not pinky:
            return {"type": "number", "value": 3}

        if index and middle and ring and pinky and not thumb:
            return {"type": "number", "value": 4}

        if thumb and index and middle and ring and pinky:
            return {"type": "number", "value": 5}

        # -----------------------
        #     OPERATOR
        # -----------------------

        # PLUS : jempol + telunjuk + kelingking
        if thumb and index and not middle and not ring and pinky:
            return {"type": "operator", "value": "+"}

        # MINUS : telunjuk + kelingking
        if not thumb and index and not middle and not ring and pinky:
            return {"type": "operator", "value": "-"}

        # MULTIPLY : jempol + telunjuk
        if thumb and index and not middle and not ring and not pinky:
            return {"type": "operator", "value": "*"}

        # DIVIDE : jempol + telunjuk + tengah
        if thumb and index and middle and not ring and not pinky:
            return {"type": "operator", "value": "/"}

        return None
