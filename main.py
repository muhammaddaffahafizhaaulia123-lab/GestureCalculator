# main.py (di folder utils)
# HANYA untuk testing draw_utils, bukan project utama.

import cv2
from draw_utils import draw_text_box

def main():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = draw_text_box(frame, "Hello Utils!", pos=(50, 100))

        cv2.imshow("Utils Test", frame)
        
        if cv2.waitKey(1) & 0xFF == 27:  # ESC exit
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
