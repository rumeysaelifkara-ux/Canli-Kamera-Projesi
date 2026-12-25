
from __future__ import annotations

import numpy as np


def popart(kare: np.ndarray, t: float) -> np.ndarray:
    """Pop-art efekti."""
    k = kare[::2, ::2]
    ust = np.hstack([k, 255 - k])
    alt = np.hstack([
        k[:, :, [1, 2, 0]],
        k[:, :, [2, 0, 1]]
    ])
    sonuc = np.vstack([ust, alt])

    return sonuc


def negatif(kare: np.ndarray, t: float) -> np.ndarray:
    """Zamanla değişen negatif renk efekti."""
    sonuc = 255 - kare.copy()
    return sonuc.astype(np.uint8)


EFEKTLER = {
    "Pop-art": popart,
    "Negatif": negatif
}

