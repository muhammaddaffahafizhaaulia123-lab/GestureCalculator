# draw_utils.py

import cv2

def draw_text_box(frame, text, pos=(50, 50), box_color=(0, 0, 0), text_color=(255, 255, 255)):
    """
    Menggambar kotak display kalkulator di layar.
    frame: frame OpenCV.
    text: tulisan yang ditampilkan (angka / operator).
    """
    x, y = pos
    padding_x = 20
    padding_y = 10

    # Hitung ukuran teks
    (text_width, text_height), baseline = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 1, 2)

    # Buat background box
    cv2.rectangle(
        frame,
        (x - padding_x, y - text_height - padding_y),
        (x + text_width + padding_x, y + baseline + padding_y),
        box_color,
        cv2.FILLED
    )

    # Gambar teks
    cv2.putText(
        frame,
        text,
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        text_color,
        2
    )

    return frame
