# Köyü Canlandırma: köy haritası, dostluk, tren, pazar, şenlik, müze, konak, sesler, denge

Durum: kullanıcı bütün onayları baştan verdi (2026-12-26). "Benim kararım" yazan yerler kullanıcıdan gelmedi.

## Amaç
Oyunun şimdiye kadarki en büyük güncellemesi. İki eşin birlikte çalışacağı uzun vadeli bir amaç gelsin, oyun baştan aşağı yenilenmiş hissettirsin.

## Kullanıcının kararları
- Yeni köy haritası temel; dokuz özelliğin hepsi tek güncellemede çıkar.
- Grafikler Blender'ın en son sürümüyle (5.3.1) yapılır, özgün ve güzel olur.
- Bütün sesler ücretsiz programlarla yenilenir.
- Oyunun dengesi baştan sona kontrol edilir.
- Yayından önce çalışmayan bir yer kalmadığı denenir. İlerleme yüzdeyle bildirilir.

## Olmaması gerekenler
Kayıt kaybı, ödülün iki kez verilmesi, eşleri yarıştıran dil, açılışın yavaşlaması, gizli kodun depoya girmesi, gerçek veritabanında deneme.

## Yaklaşımlar
1. **Çarşı gibi ayrı sahne (seçildi):** Çiftlik yerleşimi değişmez, köyün resimleri ayrı dosyada durur ve ilk girişte iner.
2. **Çiftlik haritasını büyütmek:** Tek harita olurdu, ama zemin tuvali telefonda fazla büyür ve var olan yerleşimle çakışır. Elendi.
3. **Yalnız menü penceresi:** En kolayı, ama köyün canlandığı görünmez. Elendi.

## 1. Köy ve onarım (benim kararım: sayılar)
- Köy 5. seviyede açılır. Çiftlikteki durak ve Gez penceresinden gidilir.
- Sekiz yer: çeşme (5), okul (7), değirmen (9), iskele (11), çay bahçesi (13), istasyon (15), müze (17), konak (20).
- Her yerin üç aşaması vardır: yıkık, onarılıyor, canlı. Bir aşama, istenen ürünler verilince tamamlanır.
- Verilen ürünün olağan değeri hemen altın ve puan olarak ödenir; yarım kalan onarım kimseye kaybettirmez.
- Aşama bitince inci, altın ve canlı aşamada kalıcı bir kazanç gelir. Açılış töreni penceresi iki telefonda da bir kez görünür.
- Onarım arttıkça köyde gezen insan, çocuk ve kedi sayısı artar; gece ışıkları yanar.

Kalıcı kazançlar: çeşme sulamayı güçlendirir; okul puanı %5 artırır; değirmen un, şeker ve yağı hızlandırır; iskele fazladan balık şansı verir; çay bahçesi her gün bir ikram verir; istasyon treni açar; müze koleksiyonu açar; konak evi açar.

## 2. Dostluk
Sekiz köylünün kalp seviyesi 0-5'tir. Her köylüye günde bir hediye verilir; sevdiği ürün daha çok puan getirir. Sipariş ve misafir satışı da dostluğu artırır. Her kalpte hikâyenin bir bölümü, 3. kalpte özel tarif, 5. kalpte hatıra süsü gelir. Doğum gününde hediye iki kat sayılır.

## 3. Tren
İstasyon canlanınca gelir. Dört yolcu birer ürün ister, 6 saat bekler, sonra 2 saat yoktur. Yolcu altın ve müze parçası bırakabilir. Hepsi mutlu olursa ek ödül vardır.

## 4. Köy pazarı
Her hafta üç ürün gözdedir ve pazarda 1,6 katına satılır. Günlük alım sınırı vardır, böylece başka satış yollarını öldürmez. Haftanın ürünleri hafta numarasından türetilir.

## 5. Şenlikler
Mevsime göre biri oynanır: uçurtma, balık yarışı, hasat, kartopu. Günde üç ödüllü oyun, sonrası ödülsüzdür. Puanlar yan yana gösterilir, "ikinizin toplamı" ödül getirir; yarıştırma yoktur.

## 6. Müze
20 eski eşya, dört takım. Hasat, balık, tren ve şenlikten çıkar. Fazlası altına çevrilir. Tamamlanan takım süs verir.

## 7. Konak
Canlanınca içine girilir. Dört oda, her odada döşenecek yerler vardır. Eşya altınla alınır, istenince değiştirilir. İki karakter odada görünür.

## 8. Birlikte onarım
Her yerde kimin ne kattığı iki renkle, suçlamadan gösterilir.

## Sesler
FluidSynth ve GeneralUser GS ile gerçek çalgılardan kısa efektler ve sakin fon müzikleri, FFmpeg ile sıkıştırma. Hayvan kayıtları kalır, temizlenir. Müzik ayrı dosyadır, sonradan iner, ayarlardan kapanır. Ses dosyası inmezse eski üretilen sesler çalar.

## Denge
Oyun, 1'den 40. seviyeye kadar benzetimle oynatılır. Bakılanlar: seviye başına süre, altın birikimi, hangi satış yolunun baskın olduğu, atıl ürünler, yeni kazançların toplam etkisi. Var olan oyuncunun elindekini azaltan değişiklik yapılmaz.

## Kayıt
`kt` onarıma verilenler, `kk` oyuncu katkısı, `do` dostluk puanı, `dg` günün hediyeleri, `tr` tren, `pz` pazar satışı, `sn` şenlik, `mz` müze, `ko` konak eşyaları, `kb` alınmış ödüller. Hepsi `fresh`, `clean`, `birlestir` ve `coz` içinde ele alınır. `ORTAK_SURUM` 3'ten 4'e çıkar. Alanı olmayan eski kayıt boş değerle açılır.

## Yayın koşulu
Birleştirme testleri önce yazılır; var olan bütün testler geçer; yeni pencere ve düğmelerin hepsi WebKit'te denenir; iki telefon yan yana denenir; eski sürümden geçişte hiçbir şey eksilmez; ekranlar gündüz, gece ve kışın gözle kontrol edilir.
