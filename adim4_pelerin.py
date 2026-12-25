# ADIM 4 — Görünmezlik pelerini.
# 1) Kumaşı ortadaki kareye tut, r'ye bas   2) Kadrajdan çık, b'ye bas   3) Kumaşla gel, kaybol!
from src.core import efektler as E
from src.gui.kaynak import goster, kareler

KAYNAK = 0                     # kameran yoksa: "ornek/oda.mp4"

ton = 60                       # 60 = yeşil
arka_plan = None
for kare in kareler(KAYNAK):
    if arka_plan is None:
        y, x = kare.shape[0] // 2, kare.shape[1] // 2
        ekran = E.cerceve_ciz(kare, (x - 20, y - 20, x + 20, y + 20))
        ekran = E.yaz(ekran, f"r: renk seç (ton {ton})   b: arka plan al")
    else:
        maske = E.temizle(E.renk_maskesi(kare, ton))
        ekran = E.pelerin(kare, arka_plan, maske)
    tus = goster("Pelerin", ekran)
    if tus == "b":
        arka_plan = kare.copy() if arka_plan is None else None
    elif tus == "r":
        ton = E.ton_sec(kare)
    elif tus == "q":
        break
