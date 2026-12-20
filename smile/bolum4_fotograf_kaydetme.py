import cv2 as cv
import os
from datetime import datetime

from smile.bolum2_filtreler import filtre_uygula

klasor = os.path.dirname(os.path.abspath(__file__))
foto_klasoru = os.path.join(klasor, "fotograflar")
os.makedirs(foto_klasoru, exist_ok=True)


def fotograf_kaydet(kare, filtre, filtre_adi):
    foto = filtre_uygula(kare, filtre)
    tarih = datetime.now().strftime("%Y%m%d_%H%M%S")
    dosya_adi = f"smile_{tarih}_{filtre_adi.replace(' ', '-').lower()}.jpg"
    yol = os.path.join(foto_klasoru, dosya_adi)
    cv.imwrite(yol, foto)
    print("Kaydedildi:", yol)
    return dosya_adi
