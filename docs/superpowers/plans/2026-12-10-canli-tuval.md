# Canlı Tuval Yeniden Tasarımı — Uygulama Planı

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** lyda.info'yu onaylı "Canlı Tuval" tasarımına geçirmek: canlı node tuvali girişi, gerçek videolar, bütün sitede tuval zemini + fener, ana sayfada omurga kablosu; iç sayfalar aynı görsel dilde.

**Architecture:** Düz HTML/CSS/JS, build yok. Ortak görsel dil `ortak/tuval.css` + `ortak/fener.js` dosyalarında; her sayfa bunları bağlar. Ana sayfanın davranışı `ana/` altında küçük, tek işli ES5 dosyalarına bölünür (veri, tuval/kablolar, döngü, omurga). İç sayfalar içerik ve işlevini korur, yalnız stil ve iskelet değişir.

**Tech Stack:** HTML5, CSS (custom properties, mask, `@media`), ES5 JS + WAAPI (`element.animate`), Google Fonts (Bricolage Grotesque, Manrope, JetBrains Mono), Python 3 (`python`, `python3` değil) doğrulama betikleri.

**Spec:** `docs/superpowers/specs/2026-12-10-site-yeniden-tasarim-design.md`
**Görsel referans:** `.superpowers/brainstorm/2556-1796874142/content/nefes-v2.html` (commit'lenmez; CSS değerleri ve döngü zamanlamaları buradan alınır).

## Global Constraints

- `main`'e push = canlı. **Push yalnız Emir "yayınla" deyince.** Her görev yerel commit'le biter.
- Commit: `git commit --author="Claude <noreply@anthropic.com>" -m "<Türkçe, emir kipi, tek satır>"`; committer Emir'in git kimliği kalır.
- `CNAME`'e dokunma. `.superpowers/` ve `DESIGN-IS-2026-12-10/` commit'lenmez.
- Kod adları Türkçe; JS ES5 (`var`, fonksiyon bildirimi, `async/await` yok, ok fonksiyonu yok).
- Her sayfa `<!DOCTYPE html>` ile başlar, önünde boşluk yok.
- Dış bağlantılar `target="_blank" rel="noopener"`.
- Renkler (spec'ten aynen): `--zemin #09090C`, `--panel #121217`, `--panel-2 #17171E`, `--cizgi #25252F`, `--cizgi-2 #33333F`, `--metin #F3F1EE`, `--ikincil #B4AEA6`, `--soluk #8C867E`, `--kirmizi #FF5A4E`, `--uzerinde #1A0B08`, `--bal #FFC857`. Yeşil yok, saf `#000`/`#FFF` yok, doğrusal gradyan yok.
- Fontlar: Bricolage Grotesque 800 başlık, Manrope 400/500/700/800 gövde, JetBrains Mono etiket/kod (`font-variant-ligatures:none`).
- En küçük metin 12px; gövde ≥ 14px. Metin kontrastı ≥ 4,5:1.
- Uydurma içerik canlıya çıkmaz (sahte video/süre/sayı). Prompter örnekleri "örnek" etiketli.
- `prefers-reduced-motion: reduce` altında döngü yok, belirme/çizilme yok, omurga tam dolu.
- Mevcut bütün dış bağlantılar korunur: `youtube.com/@lydaai`, `discord.gg/lyda`, `instagram.com/lyda.ai`, `x.com/Lyda_AI`, `huggingface.co/LydaAI`, `huggingface.co/LydaAI/workflows`, `youtube.com/playlist?list=OYNATMA_LISTESI_ID` (yer tutucu, askıda).
- Commit öncesi: `PYTHONIOENCODING=utf-8 python dogrula.py` → "Temiz." ve `PYTHONIOENCODING=utf-8 python testler/tasarim_testi.py` → "TAMAM".

## Review Focus

1. **Gizli/arka plan sekmesi**: döngü sekme gizliyken durmalı, dönünce kaldığı yerden değil temiz bir turdan başlamalı (yarım kalmış bulanık görsel kalmamalı). → Task 4 testi.
2. **Pencere boyutu değişince düğümler**: tuval daraldığında taşınmamış düğümler tuval içinde kalmalı, kablolar kopmamalı; < 1080px'te sürükleme kapalı. → Task 3 testi.
3. **Dokunmatik cihaz**: fener görünmez, sürükleme sayfa kaydırmasını engellemez. → Task 1 ve Task 3 testleri.
4. **JS kapalı / yüklenemedi**: videolar bölümü ve Son Video düğümü yine kanala giden bir bağlantı gösterir (`<noscript>` / statik yedek). → Task 5 testi.
5. **Hareket azaltma**: tuval son hâliyle durağan (prompt yazılı, görsel net), omurga dolu, bütün bölümler "✓ çalıştı". → Task 4 ve Task 6 testleri.

---

## Dosya haritası

| Dosya | Sorumluluk |
|---|---|
| `ortak/tuval.css` (yeni) | jetonlar, font yığınları, nokta ızgarası zemin, `.lamba`, `.gez` gezinti, `.altbilgi`, `.belir`, odak halkası, hareket azaltma |
| `ortak/fener.js` (yeni) | imleç ışığı (`--mx/--my`), kaydırınca belirme (IntersectionObserver) |
| `ana/veriler.js` (yeni) | `VIDEOLAR` ve `ORNEKLER` dizileri |
| `ana/tuval.js` (yeni) | giriş düğümlerinin yerleşimi, kablo çizimi, sürükleme |
| `ana/videolar.js` (yeni) | video ızgarasını `VIDEOLAR`'dan kurar |
| `ana/dongu.js` (yeni) | ComfyUI kuyruğu taklidi çalışma döngüsü |
| `ana/omurga.js` (yeni) | kaydırmaya bağlı omurga kablosu ve bölüm durumları |
| `ana/ana.css` (yeni) | yalnız ana sayfaya özel stiller (giriş, düğümler, bölümler) |
| `index.html` | baştan yazılır |
| `araclar/stil.css` | yeni jetonlara geçer; ortak parçalar `ortak/tuval.css`'ten gelir |
| `rehber/index.html`, `sozluk/index.html`, `araclar/*/index.html` | yeni iskelet (gezinti, altbilgi, ortak CSS/JS bağları) |
| `testler/tasarim_testi.py` (yeni) | statik denetimler (aşağıda) |
| `CLAUDE.md` | Marka, Tasarım dili, Dosya haritası, Bilinen eksikler güncellenir |

`testler/tasarim_testi.py` yapısı: her denetim `def test_<ad>():` fonksiyonu, `assert` ile; `main()` hepsini çalıştırır, başarısızları listeler, hepsi geçerse `TAMAM` yazar ve 0 ile çıkar, yoksa 1. Dosyaları `io.open(..., encoding='utf-8')` ile okur.

---

### Task 1: Ortak görsel dil — jetonlar, tuval zemini, fener

**Files:**
- Create: `ortak/tuval.css`, `ortak/fener.js`, `testler/tasarim_testi.py`

**Interfaces:**
- Produces: CSS değişkenleri (Global Constraints'teki adlarla) + `--egri: cubic-bezier(.23,1,.32,1)`; sınıflar `.lamba`, `.lamba.sonuk`, `.belir`, `.belir.gorundu`, `.gez`, `.logo`, `.abone`, `.altbilgi`, `.dev`; `fener.js` sayfada `#lamba` öğesini ve `.belir` öğelerini kendisi bulur, dışa bir şey vermez.

- [ ] **Step 1: Testleri yaz** — `testler/tasarim_testi.py` içinde:
  - `test_jetonlar()`: `ortak/tuval.css` 11 rengi Global Constraints'teki değerlerle içerir (`--zemin:#09090C` vb., büyük/küçük harf duyarsız, boşluklar yok sayılır).
  - `test_yasak_renkler()`: `ortak/`, `ana/`, `araclar/stil.css`, bütün `index.html`'lerde `linear-gradient`, `#000000`, `#000;`, `#FFF;`, `#FFFFFF`, `#7BC96F`, `Nunito`, `Fraunces` geçmez.
  - `test_fener_dokunmatik()`: `ortak/tuval.css` içinde `@media (hover:none)` bloğu `.lamba{display:none}` içerir; `ortak/fener.js` içinde `pointerType` denetimi (`'mouse'`) vardır.
  - `test_hareket_azaltma()`: `ortak/tuval.css` içinde `prefers-reduced-motion` bloğu `.belir` için `opacity:1` içerir.
  - `test_es5()`: `ortak/*.js` ve `ana/*.js` içinde `=>`, `async `, `await `, `let `, `const ` geçmez.
- [ ] **Step 2: Çalıştır, düştüğünü gör** — `PYTHONIOENCODING=utf-8 python testler/tasarim_testi.py` → dosya bulunamadığı için 5 başarısız.
- [ ] **Step 3: `ortak/tuval.css` yaz** — değerler prototipteki `:root`, `body::before` (24px ızgara, `rgba(243,241,238,.085)`), `.lamba` (bal noktalar `rgba(255,200,87,.75)`, 160px maske), `.gez`, `.logo`, `.abone`, `.belir`, `:focus-visible{outline:3px solid var(--bal)}`, `.dev` (altbilgi dev yazı, `-webkit-text-stroke:1.5px #4A4A58`, parlama yok). Gezintinin dar ekran kuralı (< 1080px'te `nav` gizli) burada.
- [ ] **Step 4: `ortak/fener.js` yaz** — prototipteki fener (yalnız `e.pointerType==='mouse'`; `pointerleave` → `.sonuk`) ve belirme gözlemcisi (`threshold:.15`, gözlenen öğe bir kez açılır). `IntersectionObserver` yoksa bütün `.belir`'lere doğrudan `gorundu` ekle.
- [ ] **Step 5: Testleri çalıştır** → `TAMAM`.
- [ ] **Step 6: Commit** — `git add ortak testler && git commit --author="Claude <noreply@anthropic.com>" -m "Ortak tuval zemini ve feneri ekle"`

---

### Task 2: Ana sayfa iskeleti ve ortak gezinti/altbilgi

**Files:**
- Modify: `index.html` (baştan yazılır; `<head>` meta/OG/favicon satırları korunur, Font Awesome bağlantısı kalkar)
- Create: `ana/ana.css`

**Interfaces:**
- Consumes: Task 1 sınıfları.
- Produces: ana sayfa bölüm kimlikleri `#kahraman`, `#ogren`, `#videolar`, `#prompter`, `#topluluk`; bölüm başlığı numaraları `.numara` (metin biçimi `"01 / ÖĞREN"`); `main#ana`. Gezinti ve altbilgi HTML'i (iç sayfalarda Task 7 aynısını kopyalar):
  - Gezinti: `<header class="gez">` → `a.logo[href="/"]` (`<i></i>lyda`), `nav` (Öğren `/#ogren`, Videolar `/#videolar`, Prompter `/#prompter`, Topluluk `/#topluluk`), `a.abone[href="https://youtube.com/@lydaai"]` "Abone ol".
  - Altbilgi: `<footer class="altbilgi">` → `p.dev` "lyda" + `<i></i>`; alt satırda `© 2026 Lyda AI` ve iç bağlantılar Sözlük `/sozluk/`, Hata sözlüğü `/araclar/hatalar/`, Model adı `/araclar/model-adi/`, Çözünürlük `/araclar/cozunurluk/`, Rehber `/rehber/`.

- [ ] **Step 1: Testleri ekle**
  - `test_dis_baglantilar_korundu()`: `index.html` Global Constraints'teki 7 dış bağlantının hepsini içerir; her `href="http` bağlantısının etiketinde `target="_blank"` ve `rel="noopener"` var (Google Fonts `<link>`'leri hariç).
  - `test_ic_baglantilar()`: `index.html` içinde `/sozluk/`, `/rehber/`, `/araclar/hatalar/`, `/araclar/model-adi/`, `/araclar/cozunurluk/` geçer.
  - `test_bolumler()`: `id="kahraman"`, `id="ogren"`, `id="videolar"`, `id="prompter"`, `id="topluluk"` birer kez; başlık sırası h1 (1 adet) → h2'ler → h3'ler (h1'den sonra doğrudan h3/h4 yok; h4 kullanılmaz).
  - `test_uydurma_yok()`: `index.html` içinde `Bölüm 3 yayında`, `18:24`, `12:08`, `2 gün önce`, `Lyda Atölye` geçmez.
- [ ] **Step 2: Çalıştır** → yeni testler düşer.
- [ ] **Step 3: `index.html` yaz** — iskelet sırası spec "Ana sayfa" bölümündeki 1–7; bu görevde bölümlerin statik içeriği (Öğren yolu, araç kartları, Prompter vitrini, Topluluk kartları, altbilgi) prototip v2'deki metinlerle yazılır. Prototipteki `h4`'ler `h3` olur. Topluluk kartları: Discord (büyük; metin "Soru-cevap, üretim paylaşımı, workflow takası", düğme "Sunucuya katıl →"), YouTube `@lydaai`, Instagram, X, Hugging Face (`huggingface.co/LydaAI`, açıklama "Modeller ve workflow'lar"; ikinci bağlantı `/workflows` kart içinde küçük bağlantı), e-posta `lyda@lyda.info` (`mailto:`). Prompter vitrininde e-posta formu yok; düğme "Discord'da haber al" → `https://discord.gg/lyda`. Videolar bölümünün "Tüm videolar ↗" düğmesi oynatma listesi bağlantısıdır. Ana sayfa stilleri `ana/ana.css`'e (prototip v2'den, h4 seçicileri h3'e çevrilmiş). Giriş tuvali, video kartları ve omurga yeri bu görevde boş kapsayıcılarla bırakılır: `#tuval`, `#video-izgara`, `#omurga`.
- [ ] **Step 4: Testler + `dogrula.py`** → `TAMAM`, `Temiz.`
- [ ] **Step 5: Tarayıcıda bak** — `python -m http.server 8777` (zaten açıksa yeniden başlatma), `http://localhost:8777/` 1440 ve 375 genişlikte: yatay taşma yok (`document.documentElement.scrollWidth <= innerWidth`).
- [ ] **Step 6: Commit** — `-m "Ana sayfayı Canlı Tuval iskeletine geçir"`

---

### Task 3: Giriş tuvali — düğümler, kablolar, sürükleme

**Files:**
- Create: `ana/veriler.js`, `ana/tuval.js`
- Modify: `index.html` (`#tuval` içi), `ana/ana.css`

**Interfaces:**
- Produces:
  - `ana/veriler.js`: `var VIDEOLAR = [ {kimlik:'BmQpvZtgzoY', bolum:2, baslik:'Sıfırdan workflow kurmak ve KSampler ayarları', kisa:'Sıfırdan workflow ve KSampler', sure:'29:48', tarih:'3 Aralık'}, {kimlik:'hUWbsawwKic', bolum:1, baslik:'Sıfırdan kurulum ve ilk görsel', kisa:'Kurulum ve ilk görsel', sure:'30:37', tarih:'21 Ekim'} ];` (en yenisi başta) ve `var ORNEKLER = [ {fikir, prompt, gorsel} ×3 ]` (prototipteki üç örnek: `/gorseller/05.jpg`, `/gorseller/07.jpg`, `/gorseller/02.jpg`).
  - `ana/tuval.js`: global `LydaTuval` nesnesi: `LydaTuval.ciz()` (bütün kabloları yeniden çizer), `LydaTuval.kablo(i)` (i. bağın `{taban, akis}` SVG path'lerini döner; 0 = video→prompter kırmızı, 1 = prompter→görsel bal, 2 = video→topluluk soluk kesikli).
  - Düğüm kimlikleri `#d-video`, `#d-prompter`, `#d-gorsel`, `#d-topluluk`; port öznitelikleri `data-port="video-o|prompter-i|prompter-o|gorsel-i|topluluk-i"`; ilerleme `#p-yazi`, `#p-cikti`, `#p-ilerleme`, `#g-img`, `#g-adim`.

- [ ] **Step 1: Testleri ekle**
  - `test_tuval_isaretleme()`: `index.html` dört düğüm kimliğini ve beş `data-port` değerini içerir; `ana/veriler.js` `BmQpvZtgzoY` ve `hUWbsawwKic` içerir.
  - `test_ornek_etiketi()`: Prompter düğümünün başlığında ve vitrin sohbetinde "örnek" kelimesi geçer.
- [ ] **Step 2: Çalıştır** → düşer.
- [ ] **Step 3: Uygula** — Son Video düğümü `VIDEOLAR[0]`'dan doldurulur: kapak `https://i.ytimg.com/vi/<kimlik>/maxresdefault.jpg`, üstüne yazı bindirilmez (başlık `.video-baslik` altta), tıklayınca `https://www.youtube.com/watch?v=<kimlik>` yeni sekmede. `VIDEOLAR` boşsa düğüm Kanal düğümü olur (başlık "Lyda AI", "Abone ol" → kanal). `<noscript>` içinde düğüm yerine kanala bağlantı. Yerleşim oranları prototip v2'deki `data-x/data-y`; taşınmamış düğümler `resize`'da yeniden yerleşir ve `W - genişlik - 4`'ü aşmaz. Sürükleme yalnız `matchMedia('(min-width:1080px) and (pointer:fine)')` doğruyken bağlanır; dar ekranda düğümler `position:static` ile alt alta dizilir ve SVG gizlenir.
- [ ] **Step 4: Testler** → `TAMAM`.
- [ ] **Step 5: Tarayıcı denetimi** (javascript ile ölç):
  - 1440 genişlikte dört düğümün `getBoundingClientRect()`'leri birbirini kesmez.
  - Pencereyi 1440→1100 yap: her düğüm tuvalin içinde, kablo `d` öznitelikleri `NaN` içermez.
  - 375 genişlikte `.dugum-bas` üstünde `pointerdown` dinleyicisi yok (sürükleme kapalı), yatay taşma yok.
- [ ] **Step 6: Commit** — `-m "Giriş tuvaline düğümleri ve kabloları ekle"`

---

### Task 4: Çalışma döngüsü

**Files:**
- Create: `ana/dongu.js`

**Interfaces:**
- Consumes: `LydaTuval.kablo(i)`, `ORNEKLER`, Task 3 kimlikleri.
- Produces: `LydaDongu.baslat()`, `LydaDongu.durdur()`.

- [ ] **Step 1: Test ekle** — `test_dongu_kurallari()`: `ana/dongu.js` içinde `visibilitychange`, `IntersectionObserver`, `prefers-reduced-motion`, `.animate(` geçer; `setInterval` geçmez.
- [ ] **Step 2: Çalıştır** → düşer.
- [ ] **Step 3: Uygula** — Adımlar ve süreler prototip v2'deki `dongu()` ile aynı (video çalışır 700ms → kırmızı akış 700ms → Prompter fikri 34ms/harf yazar → 350ms → ilerleme 1,4s + prompt 55ms/kelime → bal akış 800ms → görsel 2,6s WAAPI netleşme, 20 adım × 120ms → 3,2s bekle → sıradaki örnek). ES5: her adım bir sonrakini `setTimeout` ile çağırır; tek bir `zamanlayici` değişkeni tutulur, `durdur()` onu temizler, bütün `.calisiyor` ve `.aktif` sınıflarını kaldırır ve tuvali temiz başlangıca alır. Tuval görünür değilse (`IntersectionObserver`, eşik 0,2) veya `document.hidden` ise durur; tekrar görünür olunca **yeni bir turla** başlar. Hareket azaltmada döngü hiç başlamaz; `ORNEKLER[0]` son hâliyle yazılır (görsel `filter:none`, sayaç `20/20 · bitti`, ilerleme %100).
- [ ] **Step 4: Testler** → `TAMAM`.
- [ ] **Step 5: Tarayıcı denetimi** —
  - 12 sn bekle: `#g-adim` en az bir kez `20/20 · bitti` olur, `getComputedStyle(#g-img).filter` `blur(0px) …` olur.
  - Sayfayı tuvalin altına kaydır, 2 sn sonra `document.querySelectorAll('.calisiyor').length === 0`; yukarı dön, 1 sn içinde `#d-video` `.calisiyor` olur.
  - Hareket azaltma: tarayıcı paneli bu ayarı taklit edemiyor; `prefers-reduced-motion` dalları kod okunarak denetlenir ve raporda bu sınır açıkça yazılır.
- [ ] **Step 6: Commit** — `-m "Giriş tuvaline çalışma döngüsünü ekle"`

---

### Task 5: Video ızgarası ve Öğren yolu verisi

**Files:**
- Create: `ana/videolar.js`
- Modify: `index.html` (`#video-izgara`, Öğren yolu), `ana/ana.css`

**Interfaces:**
- Consumes: `VIDEOLAR`.
- Produces: `ana/videolar.js` — `#video-izgara`'yı doldurur.

- [ ] **Step 1: Test ekle** — `test_video_yedek()`: `index.html` `#video-izgara` içinde `<noscript>` ile `youtube.com/@lydaai` bağlantısı var; Öğren yolunda 7 `.durak`, rozetler "▶ BÖLÜM 1" (Kurulum), "▶ BÖLÜM 2" (Sıfırdan workflow, KSampler ayarları), kalan dördü "YAKINDA"; durak adları `rehber/index.html`'deki 7 `<h2>` ile aynı sırada ve aynı metinde.
- [ ] **Step 2: Çalıştır** → düşer.
- [ ] **Step 3: Uygula** — Izgara: `VIDEOLAR[0]` büyük kart, `VIDEOLAR[1..3]` küçük kartlar, sonda kesik çerçeveli "Bölüm N+1 hazırlanıyor · Kanala abone ol ↗" kartı (N = en büyük `bolum`). Kart: üstte 16:9 kapak (yazı bindirilmez, süre rozeti sağ altta), altta `small` (`BÖLÜM n · tarih`, ilki `· YENİ`) ve `h3` başlık. Boş listede bölüm `hidden`. Hazır duraklar ilgili videoya bağlanır (`<a>`), "yakında" duraklar bağlantısız.
- [ ] **Step 4: Testler** → `TAMAM`.
- [ ] **Step 5: Tarayıcı denetimi** — kapak görselleri yüklenir (`naturalWidth > 0`), 375px'te kartlar tek sütun, taşma yok.
- [ ] **Step 6: Commit** — `-m "Videoları ve rehber duraklarını gerçek veriye bağla"`

---

### Task 6: Omurga kablosu

**Files:**
- Create: `ana/omurga.js`
- Modify: `ana/ana.css`

**Interfaces:**
- Consumes: `section.blok`, `.numara`, `#omurga` (Task 2).
- Produces: sınıflar `.isaret.calisti`, `.numara.calisti`.

- [ ] **Step 1: Test ekle** — `test_omurga()`: `ana/omurga.js` içinde `passive:true`, `offsetTop` geçer, `getBoundingClientRect` geçmez (dönüşümlü öğelerde yanlış konum verdiği prototipte görüldü); `ana/ana.css` içinde `.numara::after` içeriği `bekliyor`, `.numara.calisti::after` içeriği `✓ çalıştı`; omurga `@media (max-width:1080px)` altında `display:none`.
- [ ] **Step 2: Çalıştır** → düşer.
- [ ] **Step 3: Uygula** — prototip v2'deki `omurgaKur()` / `omurgaGuncelle()` (işaret y'si `offsetTop` zinciriyle; dolu yükseklik `scrollY + innerHeight*.55 - üst`). `load`, `resize` ve `document.fonts.ready` sonrası yeniden kur. Hareket azaltmada dolu yükseklik %100, bütün işaretler ve numaralar `calisti`.
- [ ] **Step 4: Testler** → `TAMAM`.
- [ ] **Step 5: Tarayıcı denetimi** — her bölümün başına `scrollTo({behavior:'instant'})` ile git: o bölümün ve öncekilerin `.numara`'sı `calisti`, sonrakiler değil; işaretin dikey merkezi `.numara` satırının merkezinden en çok 6px sapar.
- [ ] **Step 6: Commit** — `-m "Ana sayfaya omurga kablosunu ekle"`

---

### Task 7: İç sayfaları yeni dile geçir

**Files:**
- Modify: `araclar/stil.css`, `rehber/index.html`, `sozluk/index.html`, `araclar/cozunurluk/index.html`, `araclar/model-adi/index.html`, `araclar/hatalar/index.html`

**Interfaces:**
- Consumes: Task 1 (`ortak/tuval.css`, `ortak/fener.js`), Task 2 gezinti/altbilgi HTML'i.

- [ ] **Step 1: Test ekle** — `test_ic_sayfalar()`: 6 iç sayfanın her biri `ortak/tuval.css` ve `ortak/fener.js`'i bağlar, `<div class="lamba" id="lamba">`, `header.gez` ve `footer.altbilgi` içerir, `Nunito` ve `cdnjs` geçmez; `sozluk/index.html` içinde `class="terim` sayısı 45 kalır; araç sayfalarındaki form öğe kimlikleri (mevcut dosyalardan `id="` listesi Step 1'de çıkarılıp sabit listeye yazılır) aynen durur.
- [ ] **Step 2: Çalıştır** → düşer.
- [ ] **Step 3: Uygula** — `araclar/stil.css`'te `:root`, font ve zemin tanımları silinir (artık `ortak/tuval.css`'te); kalan jetonlar (`.sayfa`, `.panel`, `.tablo`, `.secenek`, `.komsu` …) yeni değişken adlarına geçer: eski `--zemin-panel`→`--panel`, `--metin-ikincil`→`--ikincil`, `--metin-soluk`→`--soluk`, `--uzerinde-kirmizi`→`--uzerinde`, `--kose-*` değerleri aynen. Başlıklar Bricolage Grotesque 800. `sozluk/index.html` satır içi `:root` bloğu silinip aynı eşleme uygulanır. Rehber yol haritası ana sayfadaki "yedi durak" görünümünü kullanır (aynı rozet kuralları, Task 5). Font Awesome kalkar; simge gereken yerde metin/mono işaret (prototipteki `Aa`, `!?`, `.st`, `8×`).
- [ ] **Step 4: Testler + `dogrula.py`** → `TAMAM`, `Temiz.`
- [ ] **Step 5: Tarayıcı denetimi** — 6 sayfa: konsol hatası yok; sözlük araması "clip" ve "İ" ile sonuç döner; çözünürlük aracı −5, boş, 1023, 1024 girişlerinde önceki mesajları verir; hata sözlüğüne tam hata metni yapıştırınca sonuç çıkar.
- [ ] **Step 6: Commit** — `-m "İç sayfaları Canlı Tuval diline geçir"`

---

### Task 8: Kontrast, CLAUDE.md ve son doğrulama

**Files:**
- Modify: `CLAUDE.md`

- [ ] **Step 1: Kontrast ölçümü** — tarayıcıda her sayfada görünen her metin öğesinin rengi ile en yakın arka plan rengi arasındaki oranı hesaplayan betiği çalıştır (önceki turda kullanılan yöntem: `getComputedStyle` + WCAG bağıl parlaklık). Beklenen: 4,5:1 altında 0 öğe (≥ 24px veya ≥ 18,66px kalın metinde eşik 3:1). Düşen olursa ilgili jetonu açarak düzelt, testi yeniden çalıştır.
- [ ] **Step 2: `CLAUDE.md` güncelle** — Marka bölümü yeni renk tablosu ve fontlarla; "Tasarım dili" bölümü: Canlı Tuval, fener, omurga, kablo renk anlamları, artık geçersiz olan `.fon`/`--fon-perde`/`svg.kablo` notları kaldırılır; Dosya haritasına `ortak/`, `ana/`, `testler/`, `docs/`; doğrulama komutlarına `testler/tasarim_testi.py`; Bilinen eksikler: Discord "teyit edildi (Emir, 2026-12-10)", rehber 2 bölümün videosu yayında; `gorseller/` artık arka plan değil, Prompter demosunda kullanılıyor; "Sırada ne var"a "Prompter örnek prompt'larının Emir onayı".
- [ ] **Step 3: Son doğrulama** — `dogrula.py` → `Temiz.`; `testler/tasarim_testi.py` → `TAMAM`; 7 sayfa 200; 1440 ve 375 genişlikte ekran görüntüsü al ve Emir'e göster.
- [ ] **Step 4: Commit** — `-m "CLAUDE.md'yi Canlı Tuval tasarımına göre güncelle"`
- [ ] **Step 5: Push etme.** Emir'e özet ver; "yayınla" derse `git push origin main`.

---

## Emir'in onayını bekleyen içerik (bloklamaz, yayından önce)

- `ORNEKLER` içindeki üç Türkçe fikir + İngilizce prompt ve vitrin sohbet metni.
- Rehber durağı ↔ video eşleşmesi (Kurulum → Bölüm 1; Sıfırdan workflow ve KSampler ayarları → Bölüm 2).
- Topluluk kartlarındaki açıklama metinleri.
