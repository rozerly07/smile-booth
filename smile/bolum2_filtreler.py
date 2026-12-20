import cv2 as cv
import numpy as np


def gri_yap(kare):
    gri = cv.cvtColor(kare, cv.COLOR_BGR2GRAY)
    return cv.cvtColor(gri, cv.COLOR_GRAY2BGR)


def bulaniklastir(kare):
    return cv.GaussianBlur(kare, (21, 21), 0)


def gurultu_ekle(kare):
    gurultulu = kare.copy()
    rastgele = np.random.rand(kare.shape[0], kare.shape[1])
    gurultulu[rastgele < 0.03] = 0
    gurultulu[rastgele > 0.97] = 255
    return gurultulu


def gurultu_temizle(kare):
    return cv.medianBlur(gurultu_ekle(kare), 5)


def kenar_bul(kare):
    gri = cv.cvtColor(kare, cv.COLOR_BGR2GRAY)
    kenarlar = cv.Canny(gri, 100, 200)
    return cv.cvtColor(kenarlar, cv.COLOR_GRAY2BGR)


def esikle(kare):
    gri = cv.cvtColor(kare, cv.COLOR_BGR2GRAY)
    _, esikli = cv.threshold(gri, 127, 255, cv.THRESH_BINARY)
    return cv.cvtColor(esikli, cv.COLOR_GRAY2BGR)


def keskinlestir(kare):
    kernel = np.array([[0, -1, 0],
                       [-1, 5, -1],
                       [0, -1, 0]])
    return cv.filter2D(kare, -1, kernel)


filtreler = {
    ord("0"): ("Normal", None),
    ord("1"): ("Gri", gri_yap),
    ord("2"): ("Bulanik", bulaniklastir),
    ord("3"): ("Gurultu", gurultu_ekle),
    ord("4"): ("Gurultu temizleme", gurultu_temizle),
    ord("5"): ("Kenar", kenar_bul),
    ord("6"): ("Esikleme", esikle),
    ord("7"): ("Keskin", keskinlestir),
}


def filtre_uygula(kare, filtre):
    if filtre is None:
        return kare.copy()
    return filtre(kare)
