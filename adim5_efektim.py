# ADIM 5 — Kendi efektin. Fonksiyonunu src/core/benim_efektim.py içine yaz.
# Boşluk tuşu sıradaki efekte geçer, q çıkar.
import time

from src.core.benim_efektim import EFEKTLER
from src.core.efektler import yaz
from src.gui.kaynak import goster, kareler

KAYNAK = 0                     # kameran yoksa: "ornek/oda.mp4"

adlar = list(EFEKTLER)
no = 0
bas = time.perf_counter()
for kare in kareler(KAYNAK):
    ad = adlar[no]
    sonuc = EFEKTLER[ad](kare, time.perf_counter() - bas)
    tus = goster("Efektim", yaz(sonuc, ad))
    if tus == " ":
        no = (no + 1) % len(adlar)
    elif tus == "q":
        break
