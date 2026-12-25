# İş kasabası tasarımı

Köyün doğusuna beş bina: maden, usta atölyesi, restoran, iş bürosu, göl pansiyonu. Kullanıcı bu beş fikri önerilenler arasından seçti; amaç, 10. seviyeden sonra her gün uğranacak yeni işler ve biriken altına harcanacak yer.

## Parçalar
- **Maden (10. seviye, 4.000):** 5×10 karelik katlar, kat sınırı yok. Açılan karenin komşusu kazılır, merdiven bulununca inilir. İçerik kat ve sıradan hesaplanır, kayda yazılmaz; iki telefonda aynıdır. Enerji oyuncuya özel: 30, dört dakikada bir dolar, günde üç azık.
- **Usta atölyesi (12, 8.000):** sekiz alet, üçer kademe (2.500, 9.000, 28.000 altın ve cevher). Dört takı örs oyunuyla dövülür.
- **Restoran (14, 15.000):** 25 dakikada bir yeni misafir, menüden ister. Servis ve dekor yıldız kazandırır (3-8 masa). Üç yıldızdan sonra günde bir ünlü.
- **İş bürosu (16, 12.000):** çiftçi, bakıcı, madenci sepet doldurur; aşçı süreyi, garson bahşişi iyileştirir. Çalışılan güne göre çırak, kalfa, usta.
- **Pansiyon (18, 25.000):** altı oda, üç kademe, beş saatte bir misafir.

## Kayıt ve ortak çiftlik
Hepsi `S.ks` altında (`kasaba.js`: `ksBos`, `ksTemiz`, `ksBirlestir`). `ORTAK_SURUM` 5. İki telefon aynı şeyi alırsa parası bir kez geri gelir.

## Denge
`node test/benzetim.js`: kasabanın geliri çiftlik gelirinin 10. seviyede %2'si, 20'de %17'si, 28'den sonra yaklaşık %22'si. Harcanacak toplam yaklaşık 620.000 altın. `test/denge.test.js` payı %1-30 arasında tutar.
