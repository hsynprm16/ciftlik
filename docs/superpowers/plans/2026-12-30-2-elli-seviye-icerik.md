# 26-50. seviye içeriği: uygulama planı

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:executing-plans ile görev görev uygula.

**Goal:** 30-50. seviyelere yeni hayvan, ağaç, ikinci ağıl, ikinci bina, pastane, ağaç hakkı ve son seviye gelsin.

**Architecture:** İkinci ağıl ve ikinci bina, `es` alanıyla aslını gösteren ayrı `GR`/`BI` kayıtlarıdır; tarifler aslında kalır, sıra her binanın kendisindedir. Son seviyeden sonrası `S.tur` sayacıdır; ödül ve birleştirme `derece(s)=lv+tur` ile bugünkü kurallardan geçer.

**Tech Stack:** Düz JavaScript, node:test, Python Playwright (WebKit), Blender 5.3.

**Spec:** `docs/superpowers/specs/2026-12-30-elli-seviye-design.md`, "2. 26-50. seviye"

## Global Constraints

- Kayıttan hiçbir şey sessizce eksilmez; var olan yerleşim, tarla ve süs yerinden oynamaz.
- 50 son seviyedir; puan ihtiyacı (`need`) değişmez.
- İkinci ağıl 6, ikinci kümes 8 hayvan alır. Ağaç hakkı 30, 40 ve 50. seviyede 6, 7, 8.
- Yenilik penceresi ya da güncelleme bildirimi yok. `ORTAK_SURUM` 19 olur.
- İşlenen ürün hamından %20-110 fazla eder; dakikalık kâr aynı seviyedekilerin ortancasının iki katını geçmez.

Dağ eteği arazisi haritanın büyümesini beklediği için 4. aşamada gelir (yeri bugünkü haritanın dışında).

## Review Focus

1. Dolu çiftlikte yeni binaya yer yoksa üst üste binmez: yeri `[0,0]` yazılır, görünmez, dükkân söyler, yer açılınca gelir.
2. İki telefon aynı anda 6. ağacı ya da ikinci fırını alırsa fazlası geri ödenir.
3. İki telefon 50. seviyeden sonra ayrı ayrı puan toplarsa puan kaybolmaz, ödül bir kez verilir.
4. İkinci fırında kurulan iş ikinci fırına girer, kayıt açılıp kapanınca orada kalır.
5. Daha önce verilmiş "canlı armağanı" yeni türleri bedava vermez.

## Görevler

### 1. Son seviye ve `tur` — `birlestir.js`, `mantik.js`, `esitle.js`, `ortak.js`, `ui.js`
Üretir: `SON_LV=50`, `derece(s)`, `need(l)` (50'de sabitlenir), kayıt alanı `tur`.
- [ ] Deneme (`test/elli.test.js`): 50'de `xp(need(50))` → `lv` 50, `tur` 1, altın `seviyeAltin(50)` artar; `clean({lv:53,xp:5})` → `lv` 50, toplam puan korunur; 50. seviyede iki telefonun puanı toplanır, tur ödülü bir kez.
- [ ] Uygula, dene.

### 2. İkinci ağıl, ikinci bina, ağaç hakkı — `data.js`, `mantik.js`, `koy.js`, `yer.js`, `dunya.js`, `ui.js`, `birlikte.js`
Üretir: `cins(g)`, `binaC(b)`, `esler(b)` (aynı işi yapan kurulu binalar), `agacHak(lv)`, `produce(r,b)`, `sirayaKoy(r,b)`, `doldurN(r,b)`, `doldurSira(r,b)`, `yerYok(k,s)`.
- [ ] Deneme: ikinci fırına `produce('ekmek','firin2')` oraya girer, `clean` korur, `tarifSira('firin2')` fırınınkiyle aynı; `buyAn('elma')` 29'da 5'te, 30'da 6'da durur; dolu haritada `yer` `[0,0]`, `nesne` içinde yok, süs kaldırılınca `yeniYer` koyar; 12 cins x 8 ağaçla `tertiple` üst üste bindirmez; birleştirmede fazla ağacın parası döner.
- [ ] Uygula, dene.

### 3. Ürünler, tarifler, görevler, hatıralar — `data.js`, `yapilar.js`, `kasaba.js`
Hayvan: `kaz` (30, mısır 3 → `kaztuyu` 380, 70 dk), `alpaka` (35, havuç 8 → `alpakayun` 560, 90 dk), `ipekbocegi` (42, dut 2 → `ipek` 900, 75 dk), `tavuk2` 28, `inek2` 34, `koyun2` 38, `keci2` 44. Ağaç: `ayva` (33, 250), `dut` (39, 210), `badem` (46, 340). Ekin: `vanilya` (47, 12 saat, tohum 260, değer 1200). Bina: `firin2` 32, `mutfak2` 37, `sut2` 41, `recel2` 45, `pastane` 48, `dokuma2` 49.
Tarif: kazyastik 30, kazyorgan 31, findikkurabiye 31, incirkek 32, ayvarecel 33, ayvatatli 33, ayvasuyu 34, cevizsucuk 34, alpakasal 35, hirka 36, dutsurup 39, dutpekmez 39, dutkurusu 40, ipekesarp 42, ipekelbise 44, bademezme 46, acibadem 46, bademsutu 47, vanilyadondurma 47, muhallebi 47, ekler 48, bademlipasta 48, meyvelipasta 49, ipekhali 49, dugunpasta 50.
Hatıra: 45 `s_tavus` (Çiçekten tavus kuşu), 50 `s_anit` (Altın kalp anıtı). Görevler g42-g63.
- [ ] `denge.test.js` sınırlarını 50'ye çıkar; her yeni ham ürüne iki tarif; 26-50 arasında üst üste iki seviyede yalnız tarif/süs yok; 8 ağacın ürünü tüketilebilir.
- [ ] Uygula, dene.

### 4. Modeller — `3b/elli.py`, `3b/tarla.py`, `paketle.py`
- [ ] 7 hayvan (ikişer duruş), 3 ağaç, 6 bina, 32 simge, vanilya ekini, 2 hatıra. Çiz, bak, `ekle.py`, derle.

### 5. Tarayıcı denemesi ve yayın
- [ ] `test/elli.py`: 26. seviye kaydıyla açılış, 50. seviyede bütün yeni binaları kurma, yeni hayvanları alma ve besleme, ikinci binada üretim, düğün pastası; konsolda hata yok. Ekran görüntülerine bak.
- [ ] Bütün denemeler, `surum.py`, `CLAUDE.md`, commit, `main`, canlıyı doğrula.
