# 📸 Smile Booth – Gülümse, Çeksin!

OpenCV ile yapılmış bir **fotoğraf kabini** uygulaması. Kamera yüzünü bulur, gülümsediğini görünce **3-2-1 geri sayım** başlatır ve otomatik olarak fotoğraf çeker. Çekilen fotoğrafa seçtiğin **filtre** uygulanır ve tarihli bir isimle kaydedilir.

> Sistem Analizi dersi final projesi olarak geliştirildi.

<!-- Demo GIF'ini buraya ekle: ![demo](demo.gif) -->

## Özellikler
- **Yüz algılama**: Haar Cascade (`haarcascade_frontalface_default.xml`)
- **Gülümseme algılama**: Haar Cascade (`haarcascade_smile.xml`), sadece yüzün alt yarısında aranır
- **Otomatik çekim**: Gülümseme 5 kare üst üste görülünce geri sayım başlar (yanlış algılamaya karşı)
- **Flaş efekti** ve "Kaydedildi!" bildirimi
- **7 canlı filtre**: gri, bulanıklaştırma, tuz-biber gürültüsü, gürültü temizleme, Canny kenar, eşikleme, keskinleştirme
- Fotoğraflar kutular ve yazılar olmadan, **temiz** şekilde `fotograflar/` klasörüne kaydedilir
  (ör. `smile_20261220_201718_gri.jpg`)

## Kurulum
```bash
pip install -r requirements.txt
```
> **Not:** OpenCV 5.x sürümünde Haar Cascade ana paketten çıkarıldığı için `opencv-python<5` kullanılır.
> Haar cascade XML dosyaları paketle birlikte gelir, ayrıca model indirmeye gerek yoktur.

## Çalıştırma
```bash
python smile_booth.py
```

## Kontroller
| Tuş | İşlev |
|---|---|
| `0` | Normal (filtresiz) |
| `1` | Gri |
| `2` | Bulanıklaştırma (Gaussian Blur) |
| `3` | Tuz-biber gürültüsü |
| `4` | Gürültü temizleme (Median Blur) |
| `5` | Kenar bulma (Canny) |
| `6` | Eşikleme (Threshold) |
| `7` | Keskinleştirme (filter2D) |
| `SPACE` | Elle fotoğraf çek |
| `a` | Otomatik çekimi aç / kapat |
| `h` | Yardımı göster / gizle |
| `q` | Çıkış |

## Nasıl çalışıyor?
1. Kameradan gelen her kare aynalanır ve griye çevrilir.
2. `detectMultiScale` ile yüzler bulunur; her yüzün alt yarısında gülümseme aranır.
3. Gülümseme birkaç kare üst üste görülürse geri sayım başlar.
4. Sayım bitince orijinal kareye seçili filtre uygulanır ve `cv.imwrite` ile kaydedilir.
5. Algılama her zaman **orijinal** görüntüde yapılır; filtre sadece ekrana ve fotoğrafa uygulanır. Böylece kenar veya eşikleme filtresi açıkken bile yüz bulunabilir.

## Kullanılan teknolojiler
- Python 3
- OpenCV (`opencv-python` 4.x)
- NumPy

## Proje yapısı
```
smile-booth/
├── smile_booth.py               # başlatma dosyası (bunu çalıştır)
├── bolum0_ayarlar.py            # ayarlar: geri sayım, bekleme süreleri vb.
├── bolum1_haar_cascade.py       # 1. bölüm: yüz ve gülümseme algılama
├── bolum2_filtreler.py          # 2. bölüm: filtre fonksiyonları
├── bolum3_ekran_yazilari.py     # 3. bölüm: ekrana yazı yazma yardımcıları
├── bolum4_fotograf_kaydetme.py  # 4. bölüm: fotoğraf kaydetme
├── bolum5_ana_dongu.py          # 5. bölüm: kamera ve ana döngü
├── requirements.txt             # gerekli paketler
├── README.md
├── .gitignore
└── fotograflar/        # çekilen fotoğraflar buraya kaydedilir
```

## Geliştirme fikirleri
- Birden fazla fotoğrafı yan yana birleştirip "fotoğraf şeridi" yapmak
- Fotoğrafa tarih / çerçeve eklemek
- Haar Cascade yerine DNN tabanlı yüz algılayıcı ile karşılaştırma
