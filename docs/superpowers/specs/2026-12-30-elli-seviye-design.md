# 50. seviyeye kadar dolu çiftlik

Durum: kullanıcı onayladı (2026-12-30), aşamalar sırayla yayına çıkıyor.

## İstek ve nedeni

Kullanıcı 26. seviyede ve "oyun tıkandı" diyor: hayvanlar 6'da, ağaçlar 5'te kaldı, yenisi gelmiyor. Kendi sözleriyle istedikleri:

- Son seviye 50 olsun; oraya kadar düzenli aralıklarla ürün ve bina gelsin.
- Yeni hayvan ve yeni kümes gelsin (sayıyı azaltmaktan daha mantıklı buluyor). Ağaç hakkı da artsın ("10 seviyede bir" ya da daha sık).
- Lokanta baştan aşağı değişsin: müşteri çok hızlı geliyor, ürün yetişmiyor. **Seçimi: kendi işleyen lokanta (B).**
- Yeni bir fırın, mutfak, süthane, reçel evi, dokuma evi gibi binalar olabilir.
- Ekim listesi ucuzdan pahalıya ya da kısadan uzuna sıralansın, aralarındaki dengesizlik düzelsin.
- Atölye tarifleri gözden geçirilsin: elma, şeftali, kiraz, nar ve limon ambarda birikiyor.
- Gölde tek tür balık gelmesin.
- Maden oyunu tamamen kalksın. Çiftliğin en sağında, kendiliğinden ürün çıkaran bir dağ olsun; ürünleriyle takı gibi şeyler yapılsın.
- Köy, "Nereye gidelim" ekranından çiftliğin sağ en altına taşınsın; az yer kaplasın ama çiftlik büyük dursun.

## Bugünkü durum (koddan ve ölçümden)

- Son yeni hayvan 22. (manda), son yeni ağaç 29. seviyede (incir). 29-45 arasındaki tek yeni bina kahveci (40). 45'ten sonra içerik yok, seviye sınırı da yok.
- 5 elma ağacı saatte 36 elma verebilir; elmalı iki tarif en çok 14 harcar. Kiraz 15'e 8. Siparişler bir seferde meyveden en çok 3 tane ister.
- Balık: iki isabette gelenlerin %59'u sazan, üç isabette %39'u alabalık.
- Ekim listesi koddaki yazılış sırasıyla çıkar.
- Lokantada boş masaya 0,6-2,6 saniyede yeni müşteri gelir, temel sabır 42 saniyedir. Kasabanın payı 20. seviyeden sonra günlük üretimin %50-65'idir, çoğu lokantadan gelir.
- Çiftlik haritası 3200x2240, köy 2250x1560. Çiftliğin sağ kenarı satın alınan arazilerle doludur.

## Hedef dışı ve kaçınılacaklar

- Kayıttan hiçbir şey sessizce eksilmez. Kalkan her şeyin parası geri verilir ya da karşılığı verilir.
- Oyuncunun kurduğu yerleşim, tarlalar ve süsler yerinden oynatılmaz.
- Yenilik penceresi ya da güncelleme bildirimi yok. Çiftçi geri gelmez. Karakter çizimleri değişmez.
- Acele ettiren ya da saniyeyle yarıştıran yeni bir oyun eklenmez.

## Yaklaşımlar

**Lokanta.** A: müşterisi saatlerce bekleyen sipariş kartları. B: yemeği bırak, kendiliğinden satılsın. Kullanıcı **B**'yi seçti.

**Köyün taşınması.**
1. Köy haritasını olduğu gibi yana eklemek: tuval 5450 birim genişler, telefonda bellek yetmez, "az yer kaplasın" isteğine de uymaz.
2. Köy binalarını taşınabilir çiftlik nesnesi yapmak: oyuncunun dolu arazisinde 13 binaya yer gerekir, iki telefonda yerleşim çakışır.
3. **Seçilen:** haritayı sağa doğru büyütüp alt köşesine sıkı yerleşimli, sabit bir köy kurmak. Yerleşime dokunmaz, kurallar (`koy.js`) aynı kalır, yalnız sahne değişir.

**Hayvanlar.** Ağıl sınırını 6'dan yukarı çekmek ağılı kalabalıklaştırıyor ve yeni bir şey hissi vermiyor. **Seçilen:** yeni türler ve ikinci ağıllar (kullanıcının tercihi).

## Tasarım

İş dört aşamadır. Her aşama kendi başına çalışır, denenir ve kullanıcı onayıyla yayına çıkar.

### 1. Denge

- **Ekim listesi** süreye göre kısadan uzuna sıralanır, eşitlikte ucuz olan önce gelir. Süre ve tohum fiyatları birlikte artacak biçimde ayarlanır, böylece iki sıralama aynı olur. Kilitli ekinler sonda, açılacakları seviyeye göre durur. Ekilmiş tarlaların süresi değişmez.
- **Kâr kuralı:** uzun süren ekin tek ekimde daha çok kazandırır. Aynı süre aralığında sonradan açılan ekin daha iyidir.
- **Meyveler:** her meyvenin en az üç tarifi olur ve bu tarifler bütün ağaçların verdiğini harcayabilir. Yeni tarifler: elma suyu, elma kurusu, şeftali reçeli, şeftali suyu, kiraz şurubu, kirazlı kek, nar ekşisi, limon reçeli.
- **Bütün tarifler** malzeme, süre ve kâr yönünden taranır. İşlenen ürün ham hâlinden %20-110 fazla eder; aynı seviyedekilerin iki katından çok kazandıran kalmaz.
- **Siparişler ve tekne** ambarda çok biriken üründen daha sık ister; pansiyon misafirleri de yeni meyve ürünlerini ister. Meyve ve hayvan ürününde adet 1-3 yerine seviyeyle 6'ya kadar çıkar.
- **Balık:** torba yöntemi. Açık her tür torbaya eşit sayıda girer, karışık çekilir, torba bitince yenilenir. Uzun vadede üç tür eşit sayıda gelir; isabet yalnız kaç tane geldiğini belirler.

### 2. 26-50. seviye

50 son seviyedir. 50'den sonra puan çubuğu dolmaya devam eder; her dolduğunda seviye yerine altın ve inci gelir. Puan ihtiyacı değişmez.

| Seviye | Yeni gelen (kalın: bu işte eklenecek) |
|---|---|
| 26 | Enginar |
| 27 | Fındık ağacı, kuruyemişçi |
| 28 | Susam, **ikinci kümes** |
| 29 | İncir ağacı |
| 30 | **Kaz ve ağılı (kaz tüyü)**, **ağaç hakkı 6** |
| 31 | Kuşburnu |
| 32 | **İkinci fırın** |
| 33 | **Ayva ağacı** |
| 34 | **İkinci inek ahırı** |
| 35 | **Alpaka ve ağılı (alpaka yünü)**, köy sepeti |
| 36 | Patlıcan |
| 37 | **İkinci mutfak** |
| 38 | Kavun, **ikinci koyun ağılı** |
| 39 | **Dut ağacı** |
| 40 | Kahve, kahveci, **ağaç hakkı 7** |
| 41 | **İkinci süthane** |
| 42 | **İpek böceği (ipek), dutla beslenir** |
| 43 | Salep |
| 44 | **İkinci keçi ağılı** |
| 45 | **İkinci reçel evi**, keyif tepsisi |
| 46 | **Badem ağacı** |
| 47 | **Vanilya** |
| 48 | **Pastane** |
| 49 | **İkinci dokuma evi** |
| 50 | **Düğün pastası, ağaç hakkı 8, final hatırası** |

- Yeni ürünlerin her birine en az iki tarif gelir; kaz tüyü, alpaka ve ipek dokuma evine, badem ve vanilya pastaneye gider.
- İkinci bina birincinin tariflerini yapar, kendi sırası vardır. İkinci ağıl 6 hayvan alır (ikinci kümes 8).
- Her yeni seviyeye uygun görev eklenir. 45. seviyeye bir hatıra süsü daha gelir.
- Yeni nesneler seviyesine kadar haritada görünmez, açılınca en yakın boş yere konur (bugünkü kahveci gibi). Boş yer yoksa oyuncu bilgilendirilir ve nesne yer açılınca gelir.
- 28. seviyede satılan yeni bir arazi eklenir: **Dağ eteği**, dağın solunda.

### 3. Lokanta

- İçerideki salon, masalar, servis, sabır, yıldız, bahşiş, ünlü misafir ve hazır sofralar kalkar. Bina çiftlikte aynı yerde kalır; dokununca tek pencere açılır.
- Pencerede **raflar** vardır. Her rafa ambardan bir çeşit yiyecek konur: atölye yemekleri, meyve, sebze, süt, yumurta, bal ve balık.
- Her raf kendi başına ve yavaş satar. Ucuz ürün birkaç dakikada, pahalı ürün daha uzun sürede gider; böylece her raf saatte yaklaşık aynı parayı kazandırır. Fiyat değerinin 1,3 katıdır.
- Boş raf ceza getirmez, müşteri küsmez. Oyuncu yokken de raf bitene kadar satış sürer.
- Para kasada birikir. Binanın üstünde tutar yazar, tek dokunuşla alınır. Kapıya yürüyen misafirler süs olarak kalır.
- Üç geliştirme: raf sayısı (4'ten 10'a), rafın aldığı miktar (10'dan 50'ye), satış hızı.
- Denge hedefi: günlük üretimin %10-25'i.
- **Geçiş:** alınmış sofra, geliştirme ve dekorun ödenen altını bir kez tam geri verilir. Mutfakta bekleyen porsiyonlar satış fiyatından altına döner, kasadaki para eklenir. Lokantayı kurmuş olan yeniden para ödemez.
- Garson işten kalkar, kalan günlerinin ücreti geri verilir. Semaver aleti, bahşiş yerine lokantanın satış fiyatını ve pansiyon ücretini aynı oranlarda artırır.

### 4. Dağ, takıcı ve köy

Harita sağa doğru 4400 birime çıkar, yükseklik aynı kalır. Yeni bölümün üstünde dağ ve Dağ eteği arazisi, altında köy durur.

**Dağ**
- Maden sahnesi, kazma, enerji, azık ve kat inme kalkar. En sağda madeni içinde olan bir dağ durur.
- 10. seviyede açılır, saat başı kendiliğinden cevher çıkarır ve önündeki vagonda biriktirir. Vagon 8 saatte dolar, tek dokunuşla alınır.
- Dağın beş kademesi vardır; altınla büyür, büyüdükçe daha çok ve daha değerli cevher verir.
- **Geçiş:** madeni açmış olana dağ açık gelir. İndiği kat başlangıç kademesini belirler: 1-4. kat 1, 5-9. kat 2, 10-14. kat 3, 15-19. kat 4, 20 ve üstü 5. Cevherler ve takılar kalır.
- Kazma her kademede %15 fazla cevher verir, fener vagonun süresini her kademede 2 saat uzatır. Madenci işten kalkar, kalan günlerinin ücreti geri verilir.

**Takıcı**
- Usta atölyesinin yerine çiftlikte, 12. seviyede açılır; atölyeyi kurmuş olana hazır gelir. Aletler burada yükseltilir, örs oyunu kalkar.
- Öteki atölyeler gibi sırayla ve süreyle çalışır. Var olan dört takıya altı yenisi eklenir (gümüş küpe, bakır tepsi, ametist broş, yakut gerdanlık, altın saat, inci işlemeli ayna).
- Cevherler ambarda yer kaplamaz. Biten takılar ambara girer; sipariş, tezgâh, tekne ve tren de ister.

**Köy**
- 1250x900 birimlik köşeye sığar: sekiz onarım yeri, iş bürosu, pansiyon, pazar, pano ve şenlik çadırı. Binalar bugünkünün yaklaşık %80'i boyundadır ve yerleri sabittir. Tren köyün üst kenarından geçer.
- Kurallar, onarım ilerlemesi, dostluk, müze, pazar ve şenlik aynen kalır. Konak ve pansiyonun içine yine girilir, çıkınca çiftliğe dönülür.
- 5. seviyeden önce köy görünür ama kapalıdır.
- "Nereye gidelim" ekranı kalkar; araba düğmesi doğrudan çarşıya götürür. Köye ve dağa haritayı kaydırarak ya da pusuladaki "Git" ile gidilir.
- Köy resimleri (3,6 MB) oyun açıldıktan sonra arka planda iner; inene kadar basit çizimler görünür.

## Ortak çiftlik ve kayıt

- Kayıt biçimi ya da içerik değişen her aşamada `ORTAK_SURUM` artar. `fresh()`, `clean()` ve birleştirme kuralları birlikte güncellenir.
- Geri ödemeler kayıtta işaretlenir; iki telefon aynı anda geçse de para bir kez verilir.
- Dağ ve lokanta, bugünkü `rsHesap` gibi son hesap anından saf olarak hesaplanır; oyuncu bir şey yapmadıkça kayda yazılmaz.
- 50'yi geçmiş bir kayıt 50'ye iner, fazla puanı ödüle döner.

## Doğrulama

- Her aşamada var olan bütün denemeler geçer. Kalkan maden ve salon denemelerinin yerine yeni kuralların denemeleri yazılır.
- Yeni denge denemeleri: ekim listesinde süre ve fiyat birlikte artar; her meyvenin tarifleri bütün ağaçların ürününü harcayabilir; 3000 balıkta her türün payı %30-37; 26-50 arasında üst üste iki seviyede yalnız tarif ya da süs gelmez; lokantanın payı %10-25.
- 26. seviyede, 6 hayvanlı ve 5 ağaçlı eski bir kayıtla geçiş denenir: altın, ambar, yerleşim, onarımlar ve cevher korunur.
- Telefon boyutunda ekran görüntüsüyle köyün, dağın ve yeni binaların görünüşü denetlenir. Büyük haritanın telefonda akıcı kaldığı ölçülür; tuval sınırı aşılırsa doğu bölümü ayrı tuvale çizilir.

## Yapana bırakılanlar

Yeni tariflerin kesin malzemesi, süresi ve fiyatı; geliştirme ve bina fiyatları; köydeki binaların kesin yeri; görev metinleri. Hepsi yukarıdaki kurallara ve denge denemelerine uyar.
