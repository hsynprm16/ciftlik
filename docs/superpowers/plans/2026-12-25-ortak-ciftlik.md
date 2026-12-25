# Ortak Çiftlik Uygulama Planı

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** İki eş aynı çiftliği kendi telefonlarından aynı anda, biri kadın biri erkek iki karakterle oynasın.

**Architecture:** Her telefon oyunu bugünkü gibi yerel `S` üzerinde oynatır. Saf `birlestir(taban, yerel, uzak)` işlevi üç yollu birleştirme yapar; `esitle.js` sonucu Firebase'e `ETag` koşuluyla yazar ve `EventSource` ile dinler. Karakterlerin yeri ve görünüşü kayıttan ayrı bir yolda tutulur.

**Tech Stack:** Düz JavaScript, canvas, Firebase Realtime Database REST, `node --test`, elle deneme için Playwright (WebKit).

**Spec:** `docs/superpowers/specs/2026-12-25-ortak-ciftlik-design.md`

## Global Constraints
- Kökteki `index.html` elle düzenlenmez; `kaynak/` değişir, `bash kaynak/build.sh` çalışır.
- Yeni ad, metin ve commit mesajları Türkçe. Parçalar tek kapsamda birleşir: yeni adlar mevcutlarla çakışmaz.
- Kayıt anahtarı `ciftlik1` korunur. Yeni alan `fresh()` ve `clean()` içine birlikte eklenir.
- Gizli kod depoya, commit'e, konsola ya da çıktıya yazılmaz. Testte `testkod_ciftlik_1234567890` kullanılır.
- Bağlantı kodu yoksa ağ isteği yapılmaz, oyun bugünkü gibi çalışır.
- **Kullanıcının kuralı: eşinin kaydı kaybolmaz.** Bağlanmadan önce kayıt `ciftlik1_tek` anahtarına kendiliğinden kopyalanır ve geri okunup doğrulanır; doğrulanamazsa bağlanma durur. Bu anahtar hiçbir kodla silinmez ya da üstüne yazılmaz. `ben=1` telefonunda uzak kayıt, yerel çiftliğin yerine kendiliğinden geçmez.
- **Kullanıcının kuralı: eşi telefonda uğraşmaz.** Onun telefonunda tek işlem, bağlantının oyunun ayarlarına bir kez yapıştırılmasıdır (kullanıcı yapabilir). Sonrası kendiliğinden çalışır.
- Gerçek veritabanında ve gerçek kayıtla deneme yapılmaz.
- Çalışma `ortak-ciftlik` dalındadır. `main`'e gönderme ve veritabanı kuralını değiştirme ayrı ayrı kullanıcı onayı ister.
- `docs/` commit'e eklenmez (depo ve site herkese açık).
- Commit'ler `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` ile biter.

## Review Focus
1. Yazma başarılı olup yanıt kaybolursa kazanç iki kez eklenmemeli (Görev 2).
2. Telefon saatlerce çevrimdışı kalıp dönünce iki tarafın emeği de durmalı (Görev 2).
3. İkisi aynı anda hayvan alırsa iki hayvan da gelmeli; aynı tekil şeyi alırlarsa ikincinin parası iade edilmeli (Görev 1).
4. Pencere açıkken ya da eşya sürüklerken gelen değişiklik oyunu bozmamalı (Görev 3).
5. Bozuk ya da boş uzak kayıt yerel çiftliği silmemeli (Görev 2).

## Dosyalar
| Dosya | Sorumluluk |
|---|---|
| `kaynak/birlestir.js` (yeni) | `need`, `toplamPuan`, `birlestir`; DOM ve ağ kullanmaz |
| `kaynak/esitle.js` (yeni) | Kimlik, yazma sırası, dinleme, oyuncu durumu; oyuna yalnız geri çağrılarla dokunur |
| `kaynak/erkek.js` (yeni) | Erkek karakterin çizimi ve dolabı |
| `kaynak/mantik.js`, `dunya.js`, `ui.js`, `build.sh` | Bağlantı noktaları |
| `test/birlestir.test.js`, `test/esitle.test.js`, `test/sahte.js`, `test/yukle.js` (yeni) | Testler, sahte veritabanı, parçaları Node'da yükleme |
| `../Takvim/src/ciftlik-ac.js` (yeni), `kod-yenile.js`, `kur.js` | Veritabanı kuralı |

Derleme sırası: art, art2, art3, **erkek**, data, ses, notlar, **birlestir**, mantik, dunya, **esitle**, ui.

---

### Task 1: Birleştirme kuralları

**Files:** Create `kaynak/birlestir.js`, `test/yukle.js`, `test/birlestir.test.js`; Modify `kaynak/mantik.js` (`need` taşınır, `clean`, `produce`), süs ekleyen yerler, `kaynak/build.sh`

**Interfaces — Produces:**
- `need(lv): number` (mantik.js'ten aynen taşınır)
- `toplamPuan(lv, xp): number`
- `birlestir(T, Y, U, simdi): object` — taban, yerel, uzak; girdileri değiştirmez, yeni kayıt döndürür
- `ortakParca(S): object` — `kr`, `kz`, `set`, `ts` çıkarılmış kopya
- `yukle(...dosyalar): object` (test) — parçaları `node:vm` ile yükler, üst düzey adları döndürür
- `bl[b].q[]` ve `decor[]` öğelerinde `i: string` kimliği. `clean()` kimliksiz eski öğeye belirlenimci kimlik verir: sırada `r:s:sıraNo`, süste `k:x:y:sıraNo`.

**Kurallar**
- Tek öğe: `Y==T` ise `U`; `U==T` ise `Y`; ikisi de değiştiyse `U`.
- `coin inci store gub ol.n env st cap nord`: `max(0, U + Y − T)`.
- `lv/xp`: toplam puan farkları toplanır. Seviye ödülü (`lv*20` altın; 5'in katında 3, değilse 1 inci) `ödül(T→sonuç) − ödül(T→Y) − ödül(T→U)` ile düzeltilir. Aynı düzeltme iki tarafça da tamamlanan `gd` görevinin altın ödülü için yapılır.
- `plots`, `orders`, `tz`: dizin bazında tek öğe. `an[g]`: ortak dizinler tek öğe, `T`'den sonra eklenenler iki taraftan art arda, `GR[g].max` ile sınırlı; sığmayanın parası iade edilir.
- `bl[b].q`, `decor`: `i` kimliğiyle tek öğe; silinen öğe geri gelmez. `clean` sıra sınırı 16'dan 32'ye çıkar.
- `te`: `end` aynıysa sandıklar tek tek birleşir. Hepsi dolu ve `cr` hâlâ duruyorsa kalkış ödülü (`%25` altın, 2 inci) verilir, `te={at:simdi+25*DK}`. `end` farklıysa tek öğe.
- `land`, `tz` uzunluğu, `bl[b].s`, `pet`, `gar`, `ar`, yeni `bl[b]`: büyük olan ya da birleşim. Aynı tekil şeyi iki taraf da aldıysa `Y`'nin ödediği iade edilir.
- `gd`, `notes`: birleşim. `ac`, `bo`, `sev`: büyük olan. `gun`: gün ve işler aynıysa `p` farkları toplanır, `o` ve `b` için "veya"; değilse tek öğe. `gp`: `gi` üçünde de aynıysa fark toplanır, değilse `U`.
- `yer`: anahtar bazında tek öğe. `mk`, `gift`, `ca`, `name`: tek öğe. `kr`, `kz`, `set`: her zaman `Y`.

- [ ] **Adım 1:** Testleri yaz. Her biri `fresh()` kopyalarıyla kurulur; beklenen değerler:

```js
test('kazanç ve harcama toplanır')        // T 100, Y 70, U 150 → 120
test('bakiye sıfırın altına inmez')       // T 100, Y 0, U 0 → 0
test('farklı tarlalar korunur')           // Y 0'ı, U 1'i eker → ikisi de dolu
test('aynı tarlada ilk ulaşan geçerli')   // sonuç U'nun ekini
test('seviye ödülü bir kez')              // ikisi de lv 1→2: coin = T+20, inci = T+1
test('yalnız birleşince atlanan seviyenin ödülü verilir')
test('iki yeni hayvan da kalır')          // an.tavuk uzunluğu T+2
test('aynı evcil hayvanda para iade')     // coin = T − bir fiyat
test('toplanan ürün sıraya geri gelmez')
test('ikisi de sıraya ürün ekler')        // iki kimlik de var
test('taşınan ve silinen süs tekrarlanmaz')
test('son sandıkları ayrı doldurunca tekne kalkar') // te.at var, 2 inci
test('kr kz set yerelden gelir')
test('girdiler değişmez')
test('birlestir(T,T,U)=U ve birlestir(T,Y,T)=Y ortak alanlarda')
test('kimliksiz eski kayıt clean ile iki kez aynı kimliği alır')
```
- [ ] **Adım 2:** `node --test test/birlestir.test.js` → `birlestir` tanımsız diye başarısız.
- [ ] **Adım 3:** Yukarıdaki kuralları uygula. Yeni sıra ve süs öğelerine `i` ver.
- [ ] **Adım 4:** Testler geçer; `bash kaynak/build.sh` hatasız biter.
- [ ] **Adım 5:** Commit: `Ortak çiftlik: birleştirme kuralları`

### Task 2: Eşitleme

**Files:** Create `kaynak/esitle.js`, `test/sahte.js`, `test/esitle.test.js`; Modify `kaynak/build.sh`

**Interfaces**
- Consumes: `birlestir`, `ortakParca`
- Produces:
  - `kimlikOku(metin): {k, ben} | null` — `#c=<en az 20 karakter [\w-]>&ben=1|2`
  - `esitleyici({db, kimlik, depo, al, koy, mesgul, oyuncuGeldi, durum, getir=fetch, Kaynak=EventSource})` → `{basla(), kur(S), degisti(), oyuncu(p), dur()}`
  - `al(): S`, `koy(S)`, `mesgul(): boolean`, `durum('bagli'|'kopuk'|'bos'|'yetkisiz')`, `depo`: `localStorage` arayüzü

**Veri**
- `/c/<kod>/kayit` = `{j: JSON.stringify(ortakParca), son: {<cihaz>: <yazma kimliği>}}`. Metin olarak saklanır, çünkü veritabanı boş dizi ve `null` alanları siler.
- `/c/<kod>/oyuncu/<ben>` = `{x, y, s: 'ciftlik'|'carsi', kr, t}`
- Yerel: `ciftlik_kimlik`, `ciftlik_cihaz`, `ciftlik_taban`, `ciftlik_bekleyen` = `{id, g}`

**Yazma:** Değişiklikten 1 sn sonra `g = al()` ve `id` saklanır, `birlestir(taban, g, uzak)` `if-match` ile yazılır. 412'de yeni uzak hâl alınır, aynı `id` ile yinelenir. Yanıt kaybolursa önce okunur: `son[cihaz]===id` ise yazılmış sayılır. Başarıda `koy(birlestir(g, al(), yeni))`, `taban = yeni`, bekleyen silinir. Bekleyen yazma sürerken gelen uzak hâl ekrana uygulanmaz.

- [ ] **Adım 1:** `test/sahte.js`: `sahteDb({port})` → `{adres, oku(), sonrakiYanitiKaybet(), kapat(), ac()}`. GET, PUT, `X-Firebase-ETag`, `if-match`/412, `text/event-stream`, yanlış kodda 401 ve CORS destekler; `kapat()` bağlantıları keser.
- [ ] **Adım 2:** Testleri yaz:

```js
test('iki telefon aynı anda kazanır, ikisi de kalır')   // 100, +50 ve −30 → iki yerde de 120
test('412 sonrası yeniden dener')
test('yanıt kaybolursa kazanç bir kez eklenir')
test('çevrimdışı değişiklik yeniden başlatmadan sonra gider')
test('uzun kopukluktan dönüş iki tarafı da korur')      // diğer taraf bu sırada 50 kez yazar
test('mesgul iken koy çağrılmaz, bitince çağrılır')
test('boş ya da bozuk uzak kayıt yereli değiştirmez')
test('kur dolu kaydın üstüne yazmaz')                   // false döner
test('401 yereli silmez, durum yetkisiz olur')
test('oyuncu en çok saniyede bir yazar')
test('kimlikOku kısa kodu ve ben=3 değerini reddeder')
```
- [ ] **Adım 3:** `node --test test/esitle.test.js` → başarısız.
- [ ] **Adım 4:** `esitle.js`'i yaz. Kopunca 4 sn sonra, sayfa öne gelince ve `online` olayında yeniden bağlanır.
- [ ] **Adım 5:** `node --test test/` geçer. Commit: `Ortak çiftlik: eşitleme`

### Task 3: Oyuna bağlama ve kurulum ekranı

**Files:** Modify `kaynak/ui.js` (`start`, `set`, `ld`, `wp`), `kaynak/mantik.js` (`flush`)

**Interfaces — Consumes:** Görev 2. **Produces:** `uzakUygula(yeni)`, `ortakMi(): boolean`, `BEN: 1|2` (bağlantı yoksa 1), global `ES_VAR` (diğer oyuncu durumu ya da `null`)

- `uzakUygula`: `S = clean(yeni)`, tamamlanan `gi` için `sonraki(S)`, `gsync`, `degisti`, `hud`; açık pencere yeniden çizilir. `arg` süs nesnesiyse aynı `i`'li yenisine bağlanır, artık yoksa pencere kapanır. Kamera ve yürüme sürer.
- `mesgul`: `tut || placing || duz`, ya da kullanıcı bir `input`/`textarea` içindeyse.
- `refill()` ve `gunluk()` ilk eşitleme gelmeden rastgele üretim yapmaz; 5 sn'de gelmezse yapar.
- Başlangıç: kimlik adresten, yoksa depodan alınır; alınınca `#...` adreste **kalır**, çünkü ana ekran simgesi bu adresle açılır.
- Uzak boş ve `ben=1`: "Ortak çiftlik bu olsun mu?" penceresi çiftlik adı, seviye ve altını gösterir; `Evet, ortak olsun` → `kur(S)`. `ben=2`: "Önce eşin kendi bağlantısını açmalı."
- Uzak dolu ve bu telefonda taban yok: mevcut `ciftlik1` → `ciftlik1_tek` (varsa üstüne yazılmaz), sonra ortak kayıt gelir.
- Ayarlar: "Ortak çiftlik bağlantısı" kutusu ve `Bağlan` düğmesi; bağlıyken durum satırı `Ortak çiftlik: bağlı` / `İnternet yok, değişiklikler bekliyor`.
- Ortak çiftlikte `Kodu yükle` ve `Baştan başla` gizlenir, çünkü ikisi de eşin çiftliğini değiştirir.

- [ ] **Adım 1:** `kaynak/` değişikliklerini yap ve derle.
- [ ] **Adım 2:** Playwright'ı proje dışındaki geçici bir ortama kur. `test/iki.py`, WebKit'te iki ayrı bağlam ve sahte veritabanıyla şunları doğrular: 1 kurar, 2 katılır; 1'in ektiği tarla 5 sn içinde 2'de görünür; 2 süs sürüklerken gelen değişiklik bırakınca uygulanır; 2'nin eski kaydı `ciftlik1_tek` içindedir; konsolda hata yoktur. Veritabanı adresi teste yalnız `localhost` üzerinde `window.CIFTLIK_DB` ile verilir.
- [ ] **Adım 3:** `ben=1` ile ilerlemiş kayıt bağlanır: `ciftlik1_tek` önceki kayda eşit, altın ve seviye aynı. Depo yazmaya izin vermiyorsa bağlanma durur. Bağlantısız yeni oyun, u:1, u:3 ve u:4 kayıtlarını aç: ağ isteği yok, hata yok, altın aynı.
- [ ] **Adım 4:** Commit: `Ortak çiftlik: oyuna bağlama ve kurulum`

### Task 4: Erkek karakter

**Files:** Create `kaynak/erkek.js`; Modify `kaynak/art3.js` (`DOLAP`, `FI`), `kaynak/mantik.js` (`fresh`, `clean`), `kaynak/ui.js` (dolap sekmeleri, dükkânlar, `kucuk`)

**Interfaces — Produces:** `erkek(o, f, arka, kirp)` (`kiz` ile aynı imza ve ölçek: 170 birim boy, ayaklar 0,0), `KR0E()`, `kisiCiz(o, f, arka, kirp)` (`o.tip==='e'` ise `erkek`, değilse `kiz`), `DOLAP` içinde `e_sac e_sakal e_ust e_alt e_ayakkabi e_sapka e_gozluk`

Parçalar (ad, fiyat, seviye):
- Saç: Kısa 0/1, Yana taralı 0/1, Dalgalı 120/2, Kıvırcık 220/4
- Sakal: Sakalsız 0/1, Kirli sakal 0/1, Bıyık 0/1, Kısa sakal 0/1, Gür sakal 150/3
- Üst: Beyaz tişört 0/1, Kareli gömlek 90/1, Çiftlik tulumu 180/2, Örgü kazak 340/4, Kot ceket 460/6, Takım elbise 1200/12
- Alt: Kot pantolon 0/1, Haki pantolon 120/2, Siyah pantolon 260/4
- Ayakkabı: Siyah bot 0/1, Spor ayakkabı 80/1, Lastik çizme 140/2, Taba bot 220/4
- Şapka: Şapkasız 0/1, Hasır şapka 200/2, Kasket 280/4, Yün bere 280/4
- Gözlük: Gözlüksüz 0/1, İnce çerçeve 160/2, Güneş gözlüğü 420/6

`KR0E`: `{tip:'e', ten:0, goz:0, kas:1, dudak:0, e_sac:'kisa', e_sakal:'kirli', e_ust:'tisort', e_alt:'kot', e_ayakkabi:'siyah', e_sapka:'yok', e_gozluk:'yok'}`. Saç ve sakal rengi `KAS` renginden gelir. Dolap ve dükkânlar yalnız karaktere uyan sekmeleri gösterir.

- [ ] **Adım 1:** Testler (`test/birlestir.test.js`): `clean` erkek `kr` değerini ve iki türün `gar` parçalarını korur; `tip` yoksa kadın karakter aynen kalır; satın alınmamış ücretli parça giyilemez.
- [ ] **Adım 2:** Çiz ve bağla. `BEN===2` ilk katılışta `KR0E()` alır.
- [ ] **Adım 3:** Bütün parçaları önden, arkadan ve yürürken gösteren bir ekran görüntüsü üret, incele ve **kullanıcıya göster**; beğenmediğini düzelt.
- [ ] **Adım 4:** Kadın karakterin görüntüsü önceki derlemeyle birebir aynı olmalı. Commit: `Erkek karakter ve dolabı`

### Task 5: İki karakter sahnede

**Files:** Modify `kaynak/dunya.js` (`kz`, `walkKz`, `kzSp`, `kzCiz`, iki sahnenin çizimi), `kaynak/mantik.js` (`krDegis`), `kaynak/ui.js`

**Interfaces — Consumes:** `kisiCiz`, `ES_VAR`, `esitleyici.oyuncu`. **Produces:** `kz2` (`kz` ile aynı alanlar ve `s` sahnesi)

- `kzSp` önbellek anahtarı oyuncuyu içerir; `krDegis` ikisini de temizler.
- `kz2` gelen yere yürür; 420 birimden uzaksa doğrudan yerine geçer.
- `t` 40 sn'den eskiyse çevrimdışı sayılır: çarşıda çizilmez, çiftlikte son yerinde durur. Açık oyun 20 sn'de bir durum gönderir.
- `kz2` sürüklenemez, tıklamayı engellemez. İkinci oyuncunun ilk yeri `[760, 700]`, açık değilse en yakın açık nokta.

- [ ] **Adım 1:** `test/iki.py`'ye ekle: iki karakter iki ekranda da görünür; 2 yer değiştirince 1'de 3 sn içinde yeri değişir; 2 çarşıya geçince 1'in çiftliğinden kalkar; `kz2` sürüklenemez.
- [ ] **Adım 2:** Uygula, derle, `node --test test/` ve `python test/iki.py` çalıştır: hepsi geçer.
- [ ] **Adım 3:** Telefon boyutunda ekran görüntülerini incele. Commit: `İki karakter aynı çiftlikte`

### Task 6: Veritabanı kuralı aracı

**Files:** Create `../Takvim/src/ciftlik-ac.js`; Modify `../Takvim/src/kod-yenile.js:21`, `../Takvim/src/kur.js:80`

- Araç mevcut kuralları okur, dosyaya yedekler, yalnız `rules.c[<kod>] = {'.read':true,'.write':true}` ekler. `rules.o` önce ve sonra aynı değilse yedeği geri yükler. Kod `crypto.randomBytes(24).toString('base64url')` ile üretilir, `ayar.json` içinde `ciftlikKod` olarak durur ve ekrana yazılmaz.
- İki kişisel bağlantı, yalnız bu bilgisayarda duran karekodlu bir HTML sayfasına yazılır.
- `kod-yenile.js` ve `kur.js` `ciftlikKod` varsa `c` kuralını korur.

- [ ] **Adım 1:** Saf `kuralEkle(kurallar, kod)` işlevinin testi: `o` aynen kalır, ikinci çalıştırma sonucu değiştirmez.
- [ ] **Adım 2:** Uygula, testi geçir, Takvim deposunda ayrı dalda commit et. Aracı **çalıştırma**.

### Task 7: Yayın

- [ ] **Adım 1:** Bütün testler ve son bir kod incelemesi. Kullanıcıya değişiklikleri ve ekran görüntülerini göster.
- [ ] **Adım 2:** Yedeğin kendiliğinden alındığını testte doğrula. Kullanıcıya, isterse eşinin telefonunda **Kodu kopyala** ile ek yedek alabileceğini söyle.
- [ ] **Adım 3:** **Onay al**, `ciftlik-ac.js`'i çalıştır. Takvim'in açıldığını doğrula. Tarayıcıdan `/c/<kod>/deneme` yolunda `ETag` okunduğunu, eski `ETag` ile yazmanın 412 döndüğünü, akışın geldiğini doğrula ve deneme verisini sil. `ETag` tarayıcıda okunamıyorsa **dur**, yayınlama.
- [ ] **Adım 4:** **Onay al**, `ciftlik`'i `main`'e gönder.
- [ ] **Adım 5:** Önce ilerideki eşin, sonra diğerinin bağlantısı ana ekran simgesinde açılır. İki telefonda aynı altın ve seviye görülmeli.
- [ ] **Adım 6:** `CLAUDE.md` dosya tablosunu ve derleme sırasını yeni parçalarla güncelle.

## Bilinen sınırlar
Aynı ekin ya da günlük hediye aynı anda alınırsa ödül iki kez sayılabilir. Misafirler ve yerdeki sürpriz sandık her telefonda ayrıdır.
