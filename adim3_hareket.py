# ADIM 3 — Hareket dedektörü: iki kareyi karşılaştır, fark büyükse alarm ver.
import time
from pathlib import Path

from src.core import efektler as E
from src.core import islemler as F
from src.gui.kaynak import goster, kareler

KAYNAK = 0                     # kameran yoksa: "ornek/oda.mp4"
KLASOR = Path("cekilenler")
KLASOR.mkdir(exist_ok=True)

alarm = E.Alarm(esik_orani=1.0, bekleme=2.0)
once = None
sayi = 0
for kare in kareler(KAYNAK):
    simdi = E.hazirla(kare)
    if once is not None:
        maske = E.hareket_maskesi(once, simdi)
        oran = E.hareket_orani(maske)
        if alarm.guncelle(oran, time.perf_counter()):
            sayi += 1
            F.kaydet(kare, str(KLASOR / f"alarm_{sayi:03d}.png"))
        kare = E.cerceve_ciz(kare, E.hareket_kutusu(maske))
        kare = E.yaz(kare, f"Hareket %{oran:.1f}   alarm: {sayi}")
    once = simdi
    if goster("Hareket", kare) == "q":
        break
