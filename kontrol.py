# Kendini kontrol et:  python kontrol.py
# Her fonksiyon için TAMAM / HATA / BOŞ yazar. Kamera gerekmez.
import numpy as np

from src.core import benim_efektim as B
from src.core import efektler as E


def doldur(renk):
    return np.full((60, 80, 3), renk, np.uint8)


def k_maske():
    a, b = np.full((4, 4), 105, np.uint8), np.full((4, 4), 100, np.uint8)
    assert not np.any(E.hareket_maskesi(a, b)), "105 -> 100 küçük bir fark. uint8 taşıyor: önce astype(np.int16)"
    c = np.full((4, 4), 60, np.uint8)
    assert np.all(E.hareket_maskesi(a, c)), "105 -> 60 yakalanmalı. np.abs unutulmuş olabilir"
    assert np.all(E.hareket_maskesi(c, a)), "60 -> 105 yakalanmalı"
    assert E.hareket_maskesi(a, b).dtype == bool, "True/False dizisi döndür: fark > esik"


def k_oran():
    m = np.zeros((10, 10), bool)
    m[:5, :5] = True
    o = E.hareket_orani(m)
    assert abs(o - 0.25) > 1e-6, "Yüzde istiyoruz: 0.25 değil 25 (100 ile çarp)"
    assert abs(o - 25) < 1e-6, f"100 pikselin 25'i True: sonuç 25 olmalı, sen {o} buldun"


def k_kutu():
    m = np.zeros((50, 60), bool)
    assert E.hareket_kutusu(m) is None, "Hiç hareket yoksa None döndür"
    m[10:20, 30:45] = True
    s = E.hareket_kutusu(m)
    assert s != (10, 30, 19, 44), "Satır ile sütun yer değiştirmiş: sıra (sol, üst, sağ, alt)"
    assert s == (30, 10, 44, 19), f"Beklenen (30, 10, 44, 19), gelen {s}"
    m[40, 5] = True
    assert E.hareket_kutusu(m) == (30, 10, 44, 19), "Tek nokta kutuyu büyüttü: en_az koşulunu kullan"


def k_alarm():
    al = E.Alarm(esik_orani=1.0, bekleme=2.0)
    assert al.guncelle(0.4, 0.0) is False, "Oran eşiğin altında: False"
    assert al.guncelle(5.0, 0.0) is True, "İlk büyük harekette çalmalı (son is None durumuna bak)"
    assert al.guncelle(5.0, 1.0) is False, "Henüz 1 saniye geçti: susmalı"
    assert al.guncelle(5.0, 2.5) is True, "2.5 saniye geçti: yeniden çalmalı"
    assert al.guncelle(5.0, 3.0) is False, "Çalınca self.son = an yapmayı unutma"


def k_renk():
    assert E.renk_maskesi(doldur((30, 180, 70)), 68).all(), "Yeşil kare, ton 68: hepsi True olmalı"
    assert not E.renk_maskesi(doldur((40, 90, 200)), 68).any(), "Mavi kare seçilmemeli"
    assert E.renk_maskesi(doldur((255, 0, 10)), 0).all(), "Ton 179 ile 0 komşu: np.minimum(fark, 180 - fark)"
    assert not E.renk_maskesi(doldur((250, 250, 250)), 0).any(), "Beyaz seçilmemeli: s >= en_az_s"
    assert not E.renk_maskesi(doldur((0, 20, 0)), 60).any(), "Çok karanlık seçilmemeli: v >= en_az_v"


def k_pelerin():
    on, arka = doldur((10, 20, 30)), doldur((200, 210, 220))
    m = np.zeros((60, 80), bool)
    m[:, :40] = True
    s = E.pelerin(on, arka, m)
    assert not (s[:, 40:] == arka[:, 40:]).all(), "Ters olmuş: True yere arka_plan, False yere kare"
    assert (s[:, :40] == arka[:, :40]).all() and (s[:, 40:] == on[:, 40:]).all(), "Maskeli yer arka plan olmalı"


def k_efekt():
    if len(B.EFEKTLER) < 2:
        raise NotImplementedError
    kare = np.random.default_rng(1).integers(0, 256, (480, 640, 3), dtype=np.uint8)
    for ad, fn in B.EFEKTLER.items():
        asil = kare.copy()
        s = fn(kare, 1.5)
        assert isinstance(s, np.ndarray), f"{ad}: return unutulmuş"
        assert s.shape == kare.shape, f"{ad}: boyut değişmiş {s.shape}"
        assert s.dtype == np.uint8, f"{ad}: tür {s.dtype}. Sonuna .astype(np.uint8) ekle"
        assert (asil == kare).all(), f"{ad}: gelen kareyi değiştiriyor. Önce kare.copy()"


ISLER = {"hareket_maskesi": k_maske, "hareket_orani": k_oran, "hareket_kutusu": k_kutu, "Alarm.guncelle": k_alarm,
         "renk_maskesi": k_renk, "pelerin": k_pelerin, "kendi efektin": k_efekt}

if __name__ == "__main__":
    tamam = 0
    for ad, denetle in ISLER.items():
        try:
            denetle()
            tamam += 1
            print(f"  TAMAM  {ad}")
        except NotImplementedError:
            print(f"  BOŞ    {ad}")
        except AssertionError as h:
            print(f"  HATA   {ad}: {h}")
        except Exception as h:
            print(f"  HATA   {ad}: {type(h).__name__}: {h}")
    print(f"\n{tamam} / {len(ISLER)} tamam")
