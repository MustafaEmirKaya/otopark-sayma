# Otopark Doluluk ve Boş Yer Sayma (OpenCV)

Python ve OpenCV kullanarak sabit kamera görüntüsünden tanımlanan park alanlarındaki boş/dolu durumunu tespit eden ve anlık doluluk bilgisini ekranda gösteren uygulama.

## Proje Yapısı

* `tespit.py`: Referans kare (`first_frame.png`) üzerinden sol tık ile park yeri koordinatlarını eklemeyi, sağ tık ile silmeyi ve koordinatları `ParkPozisyonları` dosyasına kaydetmeyi sağlar.
* `sayma.py`: Kaydedilen koordinatlara göre video akışında her park bölgesini kırpar; gri tonlama, Gaussian blur, adaptive threshold, median blur ve dilation adımlarından sonra beyaz piksel yoğunluğuna göre boş/dolu ayrımı yapar.

## Kurulum

Gerekli kütüphaneleri kurmak için:

```bash
pip install opencv-python numpy
