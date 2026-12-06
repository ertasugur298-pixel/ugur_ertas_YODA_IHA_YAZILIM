import cv2
import time
from collections import deque

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

cap = cv2.VideoCapture(0)

merkez_noktalari = deque(maxlen=60)

tespit_baslangic_zamani = None

while True:
    success, img = cap.read()
    if not success:
        break

    yukseklik, genislik, _ = img.shape

    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(img_gray, scaleFactor=1.1, minNeighbors=5)

    if len(faces) > 0:
        if tespit_baslangic_zamani is None:
            tespit_baslangic_zamani = time.time()

        gecen_sure = time.time() - tespit_baslangic_zamani

        (x, y, w, h) = faces[0]

        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

        merkez_x = x + (w // 2)
        merkez_y = y + (h // 2)

        cv2.circle(img, (merkez_x, merkez_y), 4, (0, 0, 255), cv2.FILLED)
        merkez_noktalari.append((merkez_x, merkez_y))

        for i in range(1, len(merkez_noktalari)):
            cv2.line(img, merkez_noktalari[i - 1], merkez_noktalari[i], (255, 0, 0), 2)

        koord_metni = f"Merkez: ({merkez_x}, {merkez_y})"
        cv2.putText(img, koord_metni, (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        sure_metni = f"Sure: {gecen_sure:.1f} sn"
        cv2.putText(img, sure_metni, (genislik - 190, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    else:
        tespit_baslangic_zamani = None
        merkez_noktalari.clear()

        cv2.putText(img, "Merkez: (-, -)", (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        cv2.putText(img, "Sure: 0.0 sn", (genislik - 190, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

    cv2.imshow("Odev 4 - Yuz Tespiti ve Hareket Takibi", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()