import cv2
import time
from collections import deque


cam = cv2.VideoCapture(0)

face_casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


noktalar = deque(maxlen=60)
baslangic_zamani = None

cv2.namedWindow("Yuz Takip Uygulamasi", cv2.WINDOW_NORMAL)
cv2.setWindowProperty("Yuz Takip Uygulamasi", cv2.WND_PROP_TOPMOST, 1)

while True:
    ret, cap = cam.read()
    if not ret:
        break

    yukseklik, genislik, _ = cap.shape
    gray = cv2.cvtColor(cap, cv2.COLOR_BGR2GRAY)

    faces = face_casc.detectMultiScale(gray, 1.1, 4)

    if len(faces) > 0:
       
        (x, y, w, h) = max(faces, key=lambda f: f[2] * f[3])

    
        cv2.rectangle(cap, (x, y), (x + w, y + h), (0, 255, 0), 2)

      
        cx = x + w // 2
        cy = y + h // 2
        cv2.circle(cap, (cx, cy), 4, (0, 0, 255), -1)

     
        noktalar.append((cx, cy))

       
        if baslangic_zamani is None:
            baslangic_zamani = time.time()

        gecen_sure = time.time() - baslangic_zamani
        merkez_yazisi = f"Merkez: ({cx}, {cy})"
    else:
      
        baslangic_zamani = None
        gecen_sure = 0.0
        noktalar.clear()
        merkez_yazisi = "Merkez: Tespit Yok"

   
    for i in range(1, len(noktalar)):
        cv2.line(cap, noktalar[i - 1], noktalar[i], (255, 0, 0), 2)

   
    cv2.putText(cap, merkez_yazisi, (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2)

    
    sure_yazisi = f"Sure: {gecen_sure:.1f} sn"
    cv2.putText(cap, sure_yazisi, (genislik - 210, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 255), 2)

    cv2.imshow("Yuz Takip Uygulamasi", cap)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()
