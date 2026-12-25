# Birlikte oynama: uygulama planı

> Bu oturumda sırayla uygulanır (superpowers:executing-plans). Kutular ilerlemeyi gösterir.

**Hedef:** Not ve hediye, "sen yokken" özeti, haftalık ortak hedef ve yan yana anlar, tek güncellemede.

**Yapı:** Kalıcı veri (`hd`, `kim`, `hf`) ortak kayda eklenir ve `birlestir()` ile taşınır. Anlık hareketler `/oyuncu` mesajındaki `h` alanıyla gider. Arayüz yeni `kaynak/birlikte.js` dosyasındadır.

**Belge:** `docs/superpowers/specs/2026-12-25-birlikte-oynama-design.md`

## Genel koşullar
- Not en çok 140 karakter, açılmamış paket gönderen başına en çok 5, saklanan açılmış hatıra 200.
- Özet en az 30 dakika aradan sonra. Haftalık ödül 5 inci ve 1 hatıra süsü, bir kez.
- `ORTAK_SURUM` 3. Ortak bağlantı yoksa hiçbiri görünmez.
- Notlar ekrana `esc` ile yazılır. Gerçek veritabanına dokunulmaz.
- Dal: `birlikte`. Bütün yayın koşulları geçmeden `main` gönderilmez.

## Gözden kaçabilecekler (testleri ilgili görevde)
1. Taban eski sürümdendir, yeni alanlar yoktur: birleştirme çökmez, veri kaybolmaz (Görev 1).
2. Hedef yalnız birleşince tamamlanır, kimse ödülü işaretlememiştir: ödül yine bir kez verilir (Görev 1).
3. Hatıra süsü mağazadan bedava alınamaz, satılıp yok edilemez (Görev 2).
4. Not yazarken gelen değişiklik yazıyı silmez (Görev 3).
5. Eski hareket, oyun sonradan açılınca yeniden oynamaz (Görev 4).

## Görev 1: Kayıt ve birleştirme
Dosyalar: `data.js`, `mantik.js`, `birlestir.js`, `esitle.js`; test: `test/birlikte.test.js`.

Üretir: `HEDIYE{k:[ad]}`, `HAFTA[[ad,metin,süs]]` (8), `KIM{1,2}`, `KIMS`, `haftaD(date)→'Y-A-G'`, `haftaUret(d,lv,ürünler)→{d,h,w,p,o}`, `haftaTamam(hf)→bool`; `S.hd`, `S.kim`, `S.hf`.
- [ ] Testler: eski kayıt boş alanlarla açılır; bozuk hediye atılır; 200 sınırı açılmamışı silmez; iki taraf aynı anda hediye yollar; açma karşıya geçer; sayaçlar toplanır; aynı hafta katkısı toplanır; çift ödül geri alınır; yalnız birleşince tamamlanan hafta bir kez ödüllenir; yeni hafta eskisini geçer; tabansız eski kayıt; `haftaUret` belirlenimci ve her seviyede yapılabilir.
- [ ] Testlerin başarısız olduğunu gör, uygula, geçtiğini gör, commit.

## Görev 2: Çizimler ve hatıra süsleri
Dosyalar: `birlikte.js` (çizimler `yapilar.js` düzeninde), `data.js` (`DE` içinde dördüncü alan `1` = hatıra), `ui.js`, `mantik.js`.
- [ ] `denge.test.js` 8 süsün ve 6 hediyenin çizilebildiğini sınar. Mağaza hatırayı yalnız depoda ya da çiftlikte varsa gösterir, satma düğmesi çıkmaz.
- [ ] Çizimlere görüntüden bak, commit.

## Görev 3: Hediye, hatıralar, özet, haftalık sekme
Dosyalar: `birlikte.js`, `dunya.js` (paket, dokunma), `ui.js` (pencereler), `a.html`, `build.sh`.
- [ ] `test/birlikte.py`: gönderme, ulaşma, açma, hatıralar, 5 sınırı, kaçışlama, yazı korunur, 30 dakika özeti, kalp, katkı, ödül.
- [ ] Uygula, geçtiğini gör, commit.

## Görev 4: Yan yana anlar
Dosyalar: `birlikte.js`, `ortak.js`, `dunya.js`.
- [ ] `test/birlikte.py`: hareket karşıda oynar, bir kez oynar, eskisi oynamaz, yerler değişmez, çevrimdışıyken düğme yok, fotoğraf modu.
- [ ] Uygula, geçtiğini gör, commit.

## Görev 5: Güncelleme ve yayın
Dosyalar: `ui.js` (yenilik penceresi 3), `test/guncelleme.py`, `test/tum.py`, `CLAUDE.md`.
- [ ] Yayındaki sürümden geçiş (`git show main:index.html`), bütün testler, gözle gündüz, gece ve kar.
- [ ] Değişikliğin tamamını taze gözle oku, bulunanları düzelt, testleri yinele.
- [ ] Gizli kod ve kişisel not taraması, `main` ile birleştir, gönder, canlı dosyayı yerelle karşılaştır.
