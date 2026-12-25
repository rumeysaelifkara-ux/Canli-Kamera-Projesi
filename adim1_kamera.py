# ADIM 1 — Kamerayı aç, kareleri göster. Kapatmak için pencerede q'ya bas.
import cv2

KAYNAK = 0                     # kameran yoksa: "ornek/oda.mp4"

# YAZ: 1) kamera = cv2.VideoCapture(KAYNAK)
#      2) döngü: read -> imshow -> waitKey, q'ya basılınca çık
#      3) kamerayı bırak, pencereleri kapat
