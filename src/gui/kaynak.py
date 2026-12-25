# Görüntü kaynağı — kameradan ya da video dosyasından kareleri sırayla verir.
# Dışarıya hep RGB kare çıkar; OpenCV'nin BGR sırası bu dosyanın dışına sızmaz.
from __future__ import annotations

import time
from collections.abc import Iterator

import cv2
import numpy as np


def kareler(kaynak: int | str = 0, gercek_hiz: bool = True) -> Iterator[np.ndarray]:
    """kaynak=0 -> bilgisayarın kamerası, "ornek/oda.mp4" -> video dosyası.
    Video bitince başa sarar. Döngüden çıkılınca kamera mutlaka kapanır."""
    kamera = cv2.VideoCapture(kaynak)
    if not kamera.isOpened():
        raise RuntimeError(f"Kaynak açılamadı: {kaynak!r}")
    video = isinstance(kaynak, str)
    aralik = 1 / (kamera.get(cv2.CAP_PROP_FPS) or 30)
    siradaki = time.perf_counter()
    okunan = 0
    try:
        while True:
            tamam, bgr = kamera.read()
            if tamam:
                okunan += 1
                if video and gercek_hiz:                    # kamera zaten kendi hızında gelir
                    time.sleep(max(0, siradaki - time.perf_counter()))
                    siradaki = max(siradaki, time.perf_counter() - aralik) + aralik
                yield cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
            elif video and okunan:
                kamera.set(cv2.CAP_PROP_POS_FRAMES, 0)      # video bitti: başa sar
                okunan = 0
            else:
                break
    finally:
        kamera.release()


def goster(baslik: str, kare: np.ndarray) -> str:
    """RGB kareyi pencerede göster, basılan tuşu döndür (basılmadıysa "")."""
    cv2.imshow(baslik, cv2.cvtColor(kare, cv2.COLOR_RGB2BGR))
    kod = cv2.waitKey(1) & 0xFF
    if cv2.getWindowProperty(baslik, cv2.WND_PROP_VISIBLE) < 1:
        return "q"                                          # pencere X ile kapatıldı
    return "" if kod == 255 else chr(kod)
