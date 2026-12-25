# Birlikte oynama: hediye, özet, haftalık hedef, yan yana anlar

Durum: kullanıcının onayı bekleniyor. "Benim kararım" yazan yerler kullanıcıdan gelmedi, öneridir.

## Amaç
İki eş aynı çiftlikte oynuyor, ama oyunda ikisini birbirine bağlayan bir şey yok. Birbirlerinin izini görsünler, küçük sürprizler yapsınlar, ortak bir amaca çalışsınlar.

## Kullanıcının kararları
- Dört özellik de eklenecek: not ve hediye, "sen yokken" özeti, haftalık ortak hedef, yan yana anlar.
- Hepsi tek güncellemede yayınlanacak.
- Yayından önce sorun çıkmadığından emin olunacak.
- Önceki işlerden süren koşullar: ilerleme bozulmaz, telefonda elle bir şey yapılmaz.

## Hedef dışı
Telefon bildirimi, serbest sohbet, ikiden fazla oyuncu, iki kişinin aynı anda oynamasını şart koşan görevler.

## Olmaması gerekenler
- Kayıt kaybı, hediyenin ya da notun kaybolması, ödülün iki kez verilmesi.
- Yazılan notların ya da gizli kodun depoya, commit mesajına veya test çıktısına girmesi.
- Bir eşin diğerini suçlayacağı ya da yarıştıracağı dil ("sen az çalıştın" gibi).
- Ortak bağlantısı olmayan oyunda davranış değişmesi. Dört özellik de orada görünmez.

## Yaklaşımlar
1. **Mevcut ortak kayda eklemek (seçildi):** Not, hediye, sayaç ve katkılar `birlestir.js` kurallarıyla taşınır. İnternetsiz yapılanlar sonradan ulaşır. Yeni birleştirme kuralları ve sürüm artışı ister.
2. **Veritabanında ayrı kayıt:** Birleştirme yazılmaz, ama katkı ambardan düşüp hedefe ulaşmayabilir. İki kayıt birbirinden kopabilir. Elendi.

Anlık hareketler kalıcı değildir, bu yüzden mevcut `/oyuncu/<ben>` hattından gider.

Yayın için "iki adımda" önerildi, kullanıcı "hepsi birden" dedi.

## 1. Not ve hediye
- Eşin karakterine dokununca pencere açılır: **Hediye gönder**, eş çevrimiçiyse ayrıca **yan yana anlar**.
- Hediyeler (benim kararım): gül, çikolata, Türk kahvesi, kurabiye, peluş ayı, kalp. Hepsi ücretsizdir. Altın ve ambar ortak olduğu için hediye ürün ya da altın taşımaz.
- Not isteğe bağlıdır, en çok 140 karakterdir. Ekrana her zaman kaçışlanarak (`esc`) yazılır.
- Açılmamış paket alıcının karakterinin yanında durur. Dokununca açılır, kalpler çıkar.
- Açılmamış en çok 5 paket olabilir (benim kararım).
- Açılanlar posta kutusundaki yeni **Hatıralar** sekmesinde durur. Mevcut günlük notlara dokunulmaz.
- En yeni 200 hatıra saklanır (benim kararım). Açılmamış paket hiçbir zaman silinmez.

Kayıt: `hd: [{i, k, b, m, t, a}]` (kimlik, tür, gönderen 1|2, not, zaman, açıldı). `kimlikListe` ile birleşir. `a` alanını yalnız alıcı değiştirir.

## 2. Sen yokken
- `ev()` çağrıları, yapanın sayacına da yazılır: `kim: {1: {...}, 2: {...}}`. Sayaçlar yalnız artar, `farkMap` ile oyuncu başına toplanır.
- Sayılanlar: hasat, hayvan ve ağaç ürünü, sipariş, atölye ürünü, balık, misafir.
- Her telefon, eşin en son gördüğü sayaçlarını kendinde tutar. Bu bilgi ortak kayda girmez.
- Oyun açılınca ya da en az 10 dakika sonra geri dönülünce, eşitleme tamamlandıktan sonra fark gösterilir (süreyi kullanıcı 30 dakikadan 10 dakikaya indirdi). Fark yoksa pencere çıkmaz.
- Güncellemeden sonraki ilk açılışta sayaçların o anki hâli başlangıç kabul edilir, özet çıkmaz.
- **Kalp gönder**, notsuz bir kalp hediyesidir.
- Açılışta en çok bir pencere çıkar: yenilik penceresi varsa özet ondan sonra gelir.

## 3. Haftalık ortak hedef
- Hafta pazartesi 00.00'da, telefonun saatiyle başlar.
- Hedef bir hikâye ve üç üründen oluşur (köy düğünü, okul kermesi, bayram sofrası gibi). Ürünler çiftliğin açık içeriğinden, miktarlar seviyeye göre seçilir.
- Hedef hafta numarasından ve seviyeden türetilir. İki telefon farklı üretirse ortak kayda ilk ulaşan geçerlidir. Ortak kayıt gelmeden üretilmez (`uretBekle`).
- Katkı ambardan verilir. Verilen ürünün olağan değeri kadar altın ve puan hemen ödenir. Bu yüzden bitmeyen hafta kimseye kaybettirmez (benim kararım).
- Görevler penceresine **Bu hafta** sekmesi gelir: her ürünün ilerlemesi ve iki oyuncunun katkısı ayrı renkte görünür.
- Ödül: o haftanın hatıra süsü ve 5 inci. 8 farklı süs sırayla döner (benim kararım). Süs depoya konur, sonra yerleştirilir.

Kayıt: `hf: {d, h, w, p: {1: {...}, 2: {...}}, o}` (hafta, hikâye, istenen, katkı, ödül verildi). Aynı haftada katkılar `farkMap` ile toplanır. Hafta farklıysa yeni olan geçerlidir. `o` iki tarafta da işaretlendiyse ikinci ödül geri alınır, `gd` kuralı gibi. İkisi aynı anda fazladan katkı yaparsa fazlası sayılır, altını da ödenmiş olur.

## 4. Yan yana anlar
- Yalnız eş çevrimiçi ve aynı sahnedeyken açılır: el salla, sarıl, dans et, birlikte fotoğraf.
- Hareket `/oyuncu` mesajına `h: {k, i}` olarak eklenir. Her `i` bir kez oynatılır, 10 saniyeden eski olan oynatılmaz.
- Sarılma ve dansta karakterler birkaç saniye yan yana çizilir. Kayıtlı yerleri değişmez, bitince yerlerine dönerler.
- Onay istenmez, hareket iki ekranda da görünür.
- Birlikte fotoğraf iki karakteri kadraja alıp mevcut fotoğraf modunu açar.
- "Hareketi azalt" ayarında karakterler yan yana durur, sallanmaz.

## Kayıt ve güncelleme güvenliği
- Yeni alanlar `fresh()`, `clean()`, `birlestir()` ve `coz()` tarafından ele alınır. Alanı olmayan eski kayıt boş değerle açılır.
- `ORTAK_SURUM` 2'den 3'e çıkar. Güncellenmemiş telefon ortak kayda yazmayı bırakır ve kendini yeniler.
- Oyuncu adları: `ben=1` Ahsen, `ben=2` Hüseyin (benim kararım, kullanıcı doğrulayacak).

## Yayın koşulu
Hepsi geçmeden yayın yapılmaz:
1. Yeni birleştirme kuralları için önce testler yazılır: aynı anda hediye, aynı anda katkı, çift ödül, hafta geçişi, kaybolan yanıt, internetsiz dönüş.
2. Var olan bütün testler geçer.
3. İki oyun yan yana, sahte veritabanıyla dört özelliği baştan sona dener.
4. Eski sürümden geçişte altın, inci, seviye, ambar, hayvanlar ve yerleşim aynı kalır.
5. Bir telefon yeni, biri eskiyken kazanılanlar kaybolmaz.
6. Ortak bağlantısı olmayan oyun bugünkü gibi çalışır.
7. Yeni ekranlar telefon boyutunda, gündüz ve gece gözle kontrol edilir.

Gerçek veritabanında deneme yapılmaz. Denemeler bilgisayarda iPhone'un tarayıcı motoruyla yapılır, gerçek telefonda değil.

## Yapana bırakılanlar
Çizimlerin ayrıntısı, hikâye metinleri, miktar formülü (`denge.test.js` ile sınanır), pencere düzeni.
