import cv2
import time
from collections import deque

# Kamera için 0, video dosyası ile test için "video.mp4" yazabilirsin
cam = cv2.VideoCapture(0)

face_casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Son 60 merkez koordinatını tutan otomatik kayan liste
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
        # Birden fazla yüz/nesne algılanırsa en büyük olanı (ana yüzü) seç
        (x, y, w, h) = max(faces, key=lambda f: f[2] * f[3])

        # Bounding box çizimi
        cv2.rectangle(cap, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Merkez koordinat hesabı ve merkez noktası çizimi
        cx = x + w // 2
        cy = y + h // 2
        cv2.circle(cap, (cx, cy), 4, (0, 0, 255), -1)

        # Merkezi son 60 nokta listesine ekle
        noktalar.append((cx, cy))

        # Yüz ilk tespit edildiyse sayacı başlat
        if baslangic_zamani is None:
            baslangic_zamani = time.time()

        gecen_sure = time.time() - baslangic_zamani
        merkez_yazisi = f"Merkez: ({cx}, {cy})"
    else:
        # Yüz kaybolduğunda sayacı ve hareket izini sıfırla
        baslangic_zamani = None
        gecen_sure = 0.0
        noktalar.clear()
        merkez_yazisi = "Merkez: Tespit Yok"

    # Son 60 merkez noktasını çizgilerle birleştirerek hareketi görselleştir
    for i in range(1, len(noktalar)):
        cv2.line(cap, noktalar[i - 1], noktalar[i], (255, 0, 0), 2)

    # Sol üst köşeye merkez koordinatlarını yazdır
    cv2.putText(cap, merkez_yazisi, (15, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2)

    # Sağ üst köşeye geçen süreyi yazdır
    sure_yazisi = f"Sure: {gecen_sure:.1f} sn"
    cv2.putText(cap, sure_yazisi, (genislik - 210, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 255), 2)

    cv2.imshow("Yuz Takip Uygulamasi", cap)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()