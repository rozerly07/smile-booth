import cv2 as cv
import numpy as np
import time

from smile.bolum1_haar_cascade import yuz_ve_gulumseme_bul
from smile.bolum2_filtreler import filtreler, filtre_uygula
from smile.bolum3_ekran_yazilari import YAZI, SARI, YESIL, MAVI, ortaya_yaz, yardim_ciz
from smile.bolum4_fotograf_kaydetme import fotograf_kaydet
from smile.bolum0_ayarlar import (GERI_SAYIM_SURESI, GULUMSEME_KARE_SAYISI, BEKLEME_SURESI,
                            FLAS_SURESI, MESAJ_SURESI)


def main():
    kamera = cv.VideoCapture(0)
    if not kamera.isOpened():
        print("Kamera açılamadı!")
        return

    filtre_adi, filtre = "Normal", None
    otomatik = True
    yardim_acik = True

    gulumseme_sayaci = 0
    sayim_baslangic = None
    son_cekim = 0
    son_mesaj = ""
    cekilen_sayisi = 0

    while True:
        ret, kare = kamera.read()
        if not ret:
            print("Kameradan görüntü alınamadı.")
            break

        kare = cv.flip(kare, 1)
        gri = cv.cvtColor(kare, cv.COLOR_BGR2GRAY)
        simdi = time.time()

        ekran = filtre_uygula(kare, filtre)
        yuzler = yuz_ve_gulumseme_bul(gri)

        biri_gulumsuyor = False
        for (x, y, w, h, gulumseme) in yuzler:
            cv.rectangle(ekran, (x, y), (x + w, y + h), MAVI, 2)
            if gulumseme is not None:
                biri_gulumsuyor = True
                sx, sy, sw, sh = gulumseme
                cv.rectangle(ekran, (sx, sy), (sx + sw, sy + sh), YESIL, 2)
                cv.putText(ekran, "Smile", (x, y - 10), YAZI, 1, YESIL, 2)

        if biri_gulumsuyor:
            gulumseme_sayaci += 1
        else:
            gulumseme_sayaci = 0

        beklemede = simdi - son_cekim < BEKLEME_SURESI
        if (otomatik and sayim_baslangic is None and not beklemede
                and gulumseme_sayaci >= GULUMSEME_KARE_SAYISI):
            sayim_baslangic = simdi

        if sayim_baslangic is not None:
            kalan = GERI_SAYIM_SURESI - (simdi - sayim_baslangic)
            if kalan > 0:
                ortaya_yaz(ekran, str(int(kalan) + 1), 5, SARI, 10)
            else:
                son_mesaj = fotograf_kaydet(kare, filtre, filtre_adi)
                cekilen_sayisi += 1
                son_cekim = simdi
                sayim_baslangic = None
                gulumseme_sayaci = 0

        gecen = simdi - son_cekim
        if gecen < FLAS_SURESI:
            beyaz = np.full_like(ekran, 255)
            ekran = cv.addWeighted(ekran, 0.3, beyaz, 0.7, 0)
        if son_mesaj and gecen < MESAJ_SURESI:
            ortaya_yaz(ekran, "Kaydedildi!", 1.5, YESIL, 3)

        cv.rectangle(ekran, (0, 0), (ekran.shape[1], 35), (0, 0, 0), -1)
        durum = "OTO: ACIK" if otomatik else "OTO: KAPALI"
        cv.putText(ekran, f"Filtre: {filtre_adi} | {durum} | Foto: {cekilen_sayisi}",
                   (10, 24), YAZI, 0.65, SARI, 2)
        if yardim_acik:
            yardim_ciz(ekran)

        cv.imshow("Smile Booth", ekran)

        tus = cv.waitKey(1) & 0xFF
        if tus == ord("q"):
            break
        elif tus == ord(" "):
            sayim_baslangic = simdi
        elif tus == ord("a"):
            otomatik = not otomatik
            sayim_baslangic = None
        elif tus == ord("h"):
            yardim_acik = not yardim_acik
        elif tus in filtreler:
            filtre_adi, filtre = filtreler[tus]

    kamera.release()
    cv.destroyAllWindows()
