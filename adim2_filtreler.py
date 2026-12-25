# ADIM 2 — Geçen haftanın filtreleri canlı görüntüde. 0-5 filtre seçer, q çıkar.
import time

from src.core import islemler as F
from src.core.efektler import FpsSayaci, yaz
from src.gui.kaynak import goster, kareler

KAYNAK = 0                     # kameran yoksa: "ornek/oda.mp4"

# YAZ: FILTRELER sözlüğü   "tuş": ("Ad", fonksiyon)
# YAZ: for kare in kareler(KAYNAK): seçili filtreyi uygula, göster, tuşa bak
