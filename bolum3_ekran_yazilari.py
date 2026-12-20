import cv2 as cv

YAZI = cv.FONT_HERSHEY_SIMPLEX
SARI = (0, 255, 255)
YESIL = (0, 255, 0)
MAVI = (255, 0, 0)
BEYAZ = (255, 255, 255)


def ortaya_yaz(ekran, metin, boyut, renk, kalinlik):
    (gen, yuk), _ = cv.getTextSize(metin, YAZI, boyut, kalinlik)
    x = (ekran.shape[1] - gen) // 2
    y = (ekran.shape[0] + yuk) // 2
    cv.putText(ekran, metin, (x, y), YAZI, boyut, (0, 0, 0), kalinlik + 6)
    cv.putText(ekran, metin, (x, y), YAZI, boyut, renk, kalinlik)


def yardim_ciz(ekran):
    satirlar = [
        "0-7  : filtre sec",
        "SPACE: elle cek",
        "a    : otomatik cekim ac/kapat",
        "h    : yardimi gizle",
        "q    : cikis",
    ]
    y = 60
    for satir in satirlar:
        cv.putText(ekran, satir, (10, y), YAZI, 0.55, BEYAZ, 1)
        y += 22
