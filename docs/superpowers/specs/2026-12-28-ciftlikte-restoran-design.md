# Çiftlikte restoran ve düzen değişiklikleri

## İstek
- Köy inşaatında istenen malzemeye dokununca üretildiği yere gidilsin.
- Restoran ana çiftliğe gelsin, oyuncu yokken de çalışsın. Masa artsın, menüler hazırlansın, sürekli bir şey alınabilsin, müşteri hep gelsin, servis hızlı olsun.
- Tezgâhta adet ve fiyat için Min ve Max düğmesi.
- Kuyu saniyede yaklaşık bir su versin.
- Bütün ağaçlar gölün sağında dursun, toprak yollar birbirine bağlansın.

## Yaklaşımlar
1. **Eski restoranı büyütmek:** tur başına bir misafir sayan kural sürekli müşteriye uymuyordu.
2. **Canlı benzetimi kayda yazmak:** iki telefonda sürekli yazma ve çakışma üretirdi.
3. **Seçilen: stok ve saf hesap.** Kayıtta yalnız hazır porsiyonlar, geliştirmeler ve son hesap anı durur. Oyuncu yokken ne satıldığı bu ikisinden hesaplanır. Salondaki misafirler yalnız çizimdir, servis edilince stoktan düşer.

## Restoran
- 12 sofra çiftlik ürünlerinden onar porsiyon hazırlanır; atölye yemekleri de menüye konur. En çok 8 çeşit durur.
- Altı geliştirme: masa (4-16), dolap, ekip, çalışma saati, tabela, koltuk. Yedi tür dekor.
- Masaya dokununca servis hemen olur. Art arda servis bahşişi en çok yüzde 20 artırır. "Hepsine servis" düğmesi bekleyenlerin tümüne verir.
- Oyuncu yokken ekip, çalışma saati ve stok yettiği kadar satar; kasa içeri girince alınır.
- Eski restoranın yıldızı, masaları ve dekoru korunur. `ks.rs.v2` geçişin yapıldığını gösterir.

## Ortak çiftlik
`ORTAK_SURUM` 12 (fiyatlar iki telefonda aynı olsun diye fiyat değişince artırıldı). Servis, stok ve para farkları toplanır. Aynı sofra, geliştirme ya da dekor iki kez ödenirse biri geri verilir. Ekibin aynı saatleri iki telefonda sayılırsa çoğu alınır, fazlası düşülür.

## Denge
Sofralar malzemesinin 2 ile 2,3 katına, atölye yemeği 1,7 katına satılır (`rsKat`): tezgâhta her şey en çok 2 katına gider, restoran ondan geri kalmaz. Sonra açılan sofra her zaman daha çok kazandırır. Dolap, çalışma süresini dolduracak kadar yemek alır. Ucuzlayan geliştirmelerin farkı bir kez geri verilir (`rsIade`, `rs.fy`). Kasaba ve restoranın payı günlük üretimin yüzde 1-70 aralığında kalmalı (`denge.test.js`).

## Yapılmayanlar
Eksik malzemeyi altınla tamamlama yok: çiftlikte üretmek anlamını korusun.
