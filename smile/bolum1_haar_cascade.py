import cv2 as cv

if not hasattr(cv, "CascadeClassifier"):
    print("HATA: Bu OpenCV sürümünde CascadeClassifier yok.")
    print('Terminalde şunu çalıştır:  pip install "opencv-python<5"')
    exit()

yuz_cascade = cv.CascadeClassifier(cv.data.haarcascades + "haarcascade_frontalface_default.xml")
gulumseme_cascade = cv.CascadeClassifier(cv.data.haarcascades + "haarcascade_smile.xml")


def yuz_ve_gulumseme_bul(gri):
    sonuc = []
    yuzler = yuz_cascade.detectMultiScale(gri, scaleFactor=1.3, minNeighbors=5)
    for (x, y, w, h) in yuzler:
        alt_yari = gri[y + h // 2:y + h, x:x + w]
        gulumsemeler = gulumseme_cascade.detectMultiScale(alt_yari, scaleFactor=1.7, minNeighbors=22)
        gulumseme = None
        if len(gulumsemeler) > 0:
            sx, sy, sw, sh = gulumsemeler[0]
            gulumseme = (x + sx, y + h // 2 + sy, sw, sh)
        sonuc.append((x, y, w, h, gulumseme))
    return sonuc
