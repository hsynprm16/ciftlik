# Ortak çiftlik: iki oyuncu, iki karakter

Durum: tasarım kullanıcıya sunuldu, itiraz gelmedi; erkek karakter kararı eklendi.

## Amaç
İki eş, kendi iPhone'larından aynı çiftliği aynı anda oynasın. Bugün kayıt her telefonun `localStorage` alanında durduğu için çiftlikler ayrı ilerliyor. Biri önde kalıyor.

## Hedefler
- Birinin yaptığı değişiklik, ikisi de çevrimiçiyken birkaç saniyede diğerinde görünür.
- Kimse diğerinin yaptığını silmez.
- İki karakter vardır, herkes kendisininkini yönetir ve giydirir.
- Başlangıç, daha ileride olan eşin çiftliğidir. Hiçbir ilerleme kaybolmaz.
- İnternet yokken açık oyun oynanabilir, bağlantı gelince değişiklikler eklenir.

## Hedef dışı
Sohbet, bildirim, ikiden fazla oyuncu, oyunun internetsiz sıfırdan açılması.

## Olmaması gerekenler
- Kayıt kaybı ya da eski kaydın açılmaması.
- Gizli kodun herkese açık depoya, commit mesajına ya da çıktıya girmesi.
- Takvim kayıtlarının ya da erişiminin etkilenmesi.
- Bağlantısı olmayan oyuncuda davranış değişmesi: gizli kod yoksa oyun bugünkü gibi yalnız yerel çalışır.

## Yaklaşımlar
1. **Farkları birleştirmek (önerildi, kullanıcı itiraz etmedi):** Telefon, son eşitlenen hâl ile şimdiki hâl arasındaki farkı ortak kaydın en yeni sürümüne uygular. Birleştirme kuralları yazmak gerekir.
2. **Bütün kaydı göndermek:** Basittir, ama aynı anda oynarken son kaydeden diğerinin emeğini siler. Elendi.
3. **Bir telefonu ana cihaz yapmak:** İki telefonun hep açık olmasını ister. Elendi.

Kullanıcının kararları: aynı anda oynama, baştan iki karakter.

## Ortak ve ayrı veriler
| Ortak | Telefona ya da oyuncuya ait |
|---|---|
| Altın, inci, puan, seviye, ambar, arazi, tarlalar, hayvanlar, atölyeler, siparişler, tezgâh, tekne, süsler, yerleşim, görevler, günlük ödüller, posta kutusu, satın alınmış kıyafetler | Ses ve görünüm ayarları (`set`), kamera, açık pencere, karakterin görünüşü (`kr`) ve yeri (`kz`) |

Satın alınan kıyafetler ortak kayıtta tutulur, her karakterin giyebildiği parçalar ayrıdır. Günlük hediye ve çark çiftlik başına günde birdir.

## Eşitleme
- Takvim'in Firebase Realtime Database'i kullanılır. Çiftlik `/c/<çiftlik kodu>` altında durur; kod Takvim'inkinden farklı ve rastgeledir. Yalnızca bu yol okunur ve yazılır.
- Kod, `#c=<kod>&ben=1|2` bağlantısıyla gelir, telefonda saklanır. Bağlantı olmayan sayfalarda eşitleme hiç başlamaz.
- Dinleme `EventSource`, yazma ise `ETag` / `if-match` ile koşullu yapılır. Arada başkası yazdıysa en yeni hâl alınır, fark yeniden uygulanır.
- Kaydın yanında, işlenen son yazmaların kimlikleri tutulur. Yanıtı kaybolan bir yazma ikinci kez uygulanmaz.
- Eşitlenen son hâl (taban) ve gönderilmemiş fark `localStorage` içinde kalır; uygulama kapansa da kaybolmaz.
- Uzak değişiklik, oyuncu bir şey sürüklerken ya da yerleştirirken ekrana uygulanmaz, bitince uygulanır.

### Birleştirme kuralları
- **Miktarlar** (altın, inci, ambar, gübre, yem, istatistik): artış ve azalışlar toplanır, sonuç sıfırın altına inmez.
- **Puan ve seviye:** toplam puana çevrilip toplanır, seviye yeniden hesaplanır. Aynı seviye ödülü iki kez verilmez.
- **Tarla, hayvan, sipariş, atölye sırası, tezgâh, tekne:** her öğe ayrı birleştirilir. Aynı öğeyi ikisi de değiştirdiyse ilk ulaşan geçerlidir.
- **Süs, not, satın alınanlar, tamamlanan görevler:** ekleme ve çıkarmalar birleştirilir.
- **Rastgele üretilenler** (yeni sipariş, günün işleri): ilk ulaşan geçerlidir, diğer telefon onu alır.

Bilinen sınır: ikisi aynı ekini aynı anda toplarsa ürün iki kez sayılabilir. Para son kez ikisi tarafından aynı anda harcanırsa ikisinin alışverişi de geçer, bakiye sıfırda kalır.

## İki karakter
- `kz` ve `S.kr` tek karakter varsayar. Çizim ve hareket, oyuncuya göre iki karakter alacak biçimde ayrılır; görünüş önbelleği de oyuncuya göre tutulur.
- Çiftlikte karakter bugünkü gibi yerinde durur, sahibi basılı tutup taşır. Çarşıda yürür.
- Diğer oyuncu çevrimiçiyken bulunduğu sahnede (çiftlik ya da çarşı) görünür, hareketi en çok saniyede bir gönderilir. Çevrimdışıyken çiftlikte son yerinde durur.
- Herkes yalnız kendi karakterini taşır ve giydirir.
- **Kullanıcının kararı:** İkinci oyuncu yeni bir erkek karakterdir. Saçı, sakalı ve kıyafetleri sıfırdan çizilir; mevcut kadın karakterin çizimi ve kıyafetleri değişmez.
- Erkek karakterin dolabı ayrıdır (saç, sakal, üst, alt, ayakkabı, şapka, gözlük). Satın alınanlar ortak kayıtta durur, ama her karakter kendine uygun parçaları görür.
- Karakter türü oyuncuya bağlıdır: mevcut çiftliğin sahibi kadın, diğer oyuncu erkek karakterle oynar.

## İlk kurulum
1. İki telefonda da **Kodu kopyala** ile yedek alınır.
2. Veritabanı kurallarına `/c/<kod>` eklenir. Mevcut `/o/...` kuralı aynen korunur. Bu adım kullanıcının ayrı onayını ister.
3. İlerideki eş kendi bağlantısını açar. Oyun, seviye ve altını gösterip "Ortak çiftlik bu olsun mu?" diye sorar. Ortak kayıt ancak onayla ve bir kez oluşturulur.
4. Diğer eş kendi bağlantısını açar. Telefonundaki çiftlik ayrı bir anahtarda yedeklenir, ortak çiftlik gelir.
5. Ana ekran simgesinin kaydı Safari'den ayrı olduğundan bağlantı simgenin içinde de geçerli olmalıdır: ayarlara "Ortak çiftlik bağlantısı" kutusu konur.

Dikkat: Takvim'in `kur.js` ve `kod-yenile.js` araçları veritabanı kurallarının tamamını yeniden yazar. Çiftlik kuralını silmemeleri için onlar da güncellenir.

## Deneme
- Birleştirme, arayüzden bağımsız işlevler olarak yazılır ve önce testleri yazılır: aynı anda kazanma ve harcama, aynı tarla, kaybolan yanıt, çevrimdışı dönüş, eski kayıt.
- Sahte veritabanıyla iki oyun yan yana açılıp denenir. Gerçek veritabanında deneme yapılmaz.
- Yeni oyun, eski kayıt ve bağlantısız kullanım ayrıca denenir.
- Yayına göndermeden önce kullanıcıdan onay alınır.
