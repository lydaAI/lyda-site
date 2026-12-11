# Lyda AI — site (lyda.info)

Bu dosya, depoda çalışacak her Claude Code oturumu için bağlam. Sohbet geçmişi
olmadan da projeye devam edilebilsin diye yazıldı. Bir karar değişirse burayı da
güncelle, yoksa bir sonraki oturum eski kurala göre çalışır.

## Proje

**Lyda AI**, temelinde Türkçe yapay zekâ — özellikle ComfyUI — içeriği üreten bir
YouTube kanalı. Bu depo kanalın web yüzü: bağlantı paneli + ComfyUI rehberi +
çalışan araçlar. Hedef kitle Türkçe konuşan, ComfyUI'a yeni başlayan insanlar.

İçerik **ComfyUI'a sıkıştırılmamalı** — kanal daha geniş bir yapay zekâ
alanını kapsıyor, site de buna yer bırakacak şekilde kurulmalı.

Dil: **tamamı Türkçe**. Kod içindeki değişken/sınıf adları da Türkçe
(`.kapi`, `--kirmizi`, `.secenek`). Yeni kod yazarken bu düzeni koru,
İngilizce sınıf adı karıştırma.

## Yayın

GitHub Pages, `lydaAI/lyda-site`, `main` / `(root)`. **`main`'e push = canlı.**
Ara aşama, staging, build adımı yok. Yayın 30–60 saniye içinde geçer.

- `CNAME` dosyası `lyda.info` içerir — **silme, değiştirme.** Silinirse özel
  alan adı düşer.
- Kayıt şirketi Squarespace (Google Domains göçünden miras).
- Apex A kayıtları: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`,
  `185.199.111.153`. `www` CNAME → `lydaai.github.io`.
- Mail: Google Workspace, `lyda@lyda.info`. MX `smtp.google.com` (öncelik 1),
  SPF `v=spf1 include:_spf.google.com ~all`, DKIM `google._domainkey`,
  DMARC `v=DMARC1; p=none; rua=mailto:lyda@lyda.info`. DKIM'in Admin
  Console'dan **başlatılmış** olması gerekiyor, yoksa Google `*.gappssmtp.com`
  adına imzalar ve mailler spama düşer. Bu çözüldü; bir daha spam sorunu olursa
  ilk bakılacak yer burası.

## Dosya ve URL haritası

```
index.html                   → lyda.info            karşılama: sahne + üç kapı (Kanal, Prompter, Rehber)
kanal/index.html             → /kanal/              son video, bütün videolar, topluluk
prompter/index.html          → /prompter/           "yakında" sayfası (araç yok)
rehber/index.html            → /rehber/             rehber çerçevesi: REHBER listesi + Kaynaklar
sozluk/index.html            → /sozluk/             45 terimlik ComfyUI sözlüğü
araclar/cozunurluk/          → /araclar/cozunurluk/ çözünürlük seçici
araclar/model-adi/           → /araclar/model-adi/  model dosya adı çözücü
araclar/hatalar/             → /araclar/hatalar/    hata sözlüğü
araclar/stil.css             →                      sözlük benzeri iç sayfaların (araçlar, `main.sayfa`) paylaşılan stili
ortak/tuval.css              →                      bütün sayfaların ortağı: jetonlar, nokta ızgarası, lamba (fener),
                                                    gezinti, "İçeriğe atla", altbilgi, .belir
ortak/sayfa.css              →                      sayfa bileşenleri: kapı, kaynak kartı, .secenek çipi, rozet,
                                                    kanal/rehber/prompter düzeni, @view-transition
ortak/fener.js               →                      imleç ışığı (--mx/--my) + kaydırınca belirme + .js işareti
ortak/veriler.js             →                      VIDEOLAR ve REHBER dizileri (gerçek veri burada)
ortak/videolar.js            →                      #kanal-kapi, #son-video, #video-izgara kaplarını VIDEOLAR'dan doldurur
ortak/rehber.js              →                      #rehber-liste kabını REHBER'den doldurur
testler/tasarim_testi.py     →                      statik tasarım denetimleri (jeton, yasaklı renk, ES5, yedekler)
docs/superpowers/            →                      tasarım spec'leri ve planlar (önceki tuval tasarımı, üç kapı)
gorseller/01.jpg … 09.jpg    →                      eski Prompter demosunun görselleri; hiçbir sayfa kullanmıyor
paylasim.png                 →                      1200×624 sosyal kart
favicon*.{ico,png}           →                      site ikonları
CNAME                        →                      özel alan adı (dokunma)
dogrula.py                   →                      commit öncesi doğrulama betiği
```

## Marka

Tasarım kaynağı artık claude.ai'deki "Lyda AI" tasarım sistemi değil,
**onaylı yeniden tasarım spec'i**: `docs/superpowers/specs/2026-12-10-site-yeniden-tasarim-design.md`
(Emir, 2026-12-10); site yapısı sonradan üç kapılı yapıya geçti
(`2026-12-11-uc-kapi-design.md`, Emir onaylı) ama jetonlar bu spec'ten aynen
geçer. Değer değişecekse önce oradan teyit et. Eski sistemin
"Gece/Gündüz" ayrımı bu site için bitti; site tek temada, koyu **tuval** zeminde.

**Renkler** (`:root` tek yerde: `ortak/tuval.css`; diğer dosyalar `var()` ile alır,
yeni onaltılık renk uydurma). Oranlar `--zemin / --panel / --panel-2` üzerinde ölçüldü:

| Değişken | Değer | Kullanım |
|---|---|---|
| `--zemin` | `#09090C` | sayfa zemini |
| `--panel` | `#121217` | kart, düğüm gövdesi |
| `--panel-2` | `#17171E` | hover, ikincil yüzey |
| `--cizgi` | `#25252F` | kenar, ayırıcı (anlam taşımaz) |
| `--cizgi-2` | `#33333F` | belirgin kenar |
| `--metin` | `#F3F1EE` | ana metin (17,64 / 16,56 / 15,82:1) |
| `--ikincil` | `#B4AEA6` | açıklama (9,04 / 8,49 / 8,11:1) |
| `--soluk` | `#8C867E` | en soluk metin (5,52 / 5,18 / 4,95:1) |
| `--kirmizi` | `#FF5A4E` | tek ana vurgu: kablo, düğme, hazır durumu (6,46 / 6,07 / 5,79:1) |
| `--uzerinde` | `#1A0B08` | kırmızı dolgu üstündeki metin (6,23:1); kırmızı üstüne krem/beyaz yazma |
| `--bal` | `#FFC857` | seyrek ikinci vurgu: görsel çıktı kablosu, fener, "yeni", odak halkası (12,93 / 12,14 / 11,59:1) |

Köşeler: `--kose-kucuk` 12px, `--kose-orta` 20px, `--kose-buyuk` 32px,
`--kose-hap` 999px. Keskin köşe yok. Kartlar düz panel + 1px kenar; gölge yok (yalnız
`.son-kart` oynat halkasında ve logo noktasında yarı saydam kırmızı halo). Easing: `--egri` = `cubic-bezier(.23,1,.32,1)`.

**Kırmızı tek ana vurgu; bal seyrek ikinci vurgu.** Anlam hiçbir zaman yalnız
renkle verilmez (✓/✕ + kelime). **Yeşil yok** (kırmızı–yeşil renk körlüğü).
Saf `#000`, `#FFF`, `#FF0000` ve **doğrusal gradyan** kullanma; atmosfer
gerekiyorsa `radial-gradient`. Eşikler: normal metin 4,5:1, ≥24px (ya da ≥18,66px
kalın) metin 3:1. **Küçük kırmızı metni panel içine koyma** (panelde 6,07:1 ama
hover/yarı saydam yüzeylerde sınıra yaklaşır); panel içi küçük bağlantı `--metin`
ve kırmızı alt çizgi olsun (`.mini-abone` böyle). Odak halkası 3px düz `--bal`;
kırpan (`overflow`) bir kapsayıcının kenarına bitişik odaklanabilir öğe koyma,
halka (3px + 3px ofset) kesilir.

**Yazı tipleri** (Google Fonts):
- Bricolage Grotesque 500/700/800 yüklü; başlık, logo, büyük sayılar 800
- Manrope 400/500/700/800 — gövde, 17px (en küçük metin 12px, gövde ≥ 14px)
- JetBrains Mono — kod, dosya adı, etiket, hata mesajı; `font-variant-ligatures:none`

**Simgeler**: simge yazı tipi yok. Simgeler metin/mono işaretlerdir (`Aa`, `!?`,
`.st`, `8×`, `→`, `↗`) ve `aria-hidden` ile işaretlenir. Font Awesome'ı
geri ekleme.

**Ses tonu**: samimi ama abartısız, ikinci tekil şahıs ("öğren", "kur").
Pazarlama dili, ünlem yağmuru, emoji yok. **Uydurma içerik yok**: sahte video,
süre ya da sayı canlıya çıkmaz.

## Tasarım dili

Konsept: koyu **tuval** zemin, tek tema. Her sayfanın zemininde sabit 24px nokta
ızgarası var; imleç çevresindeki noktaları bal rengine yakan **fener** bütün
sayfalarda kalır. Gerisi içeriktir: süs yok denecek kadar az.

Site **üç kapılı bir karşılama** (`/`) ve üç ayrı parçadan oluşur: **Kanal**
(videolar, topluluk), **Prompter** (yakında) ve **Rehber** (ComfyUI öğrenme
çerçevesi). Ana sayfa ComfyUI'a sıkıştırılmaz; ağırlık orada olsa da kanal
daha geniş. Spec: `docs/superpowers/specs/2026-12-11-uc-kapi-design.md`.

Karşılama akışı: gezinti (yüzen hap: logo · Kanal / Rehber / Prompter [yakında] ·
"Abone ol") → sahne (karşılama cümlesi) → üç kapı (Kanal geniş ve son videonun
kapağıyla; Prompter kesik kenarlı, "Yakında" rozetli, **yazı alanı/demo yok**;
Rehber küçük statik node çizimiyle) → altbilgi. Kartın tamamı tek bağlantıdır;
< 900px'te alt alta dizilir. Gezinti dar ekranda gizlenmez (hamburger yok).

**Kablo renk anlamı**: kırmızı = veri/bilgi akışı; bal = görsel çıktı. Kablo
yalnız **Rehber kapısının süs çiziminde** (`aria-hidden`) ve onun `.kablo` /
`.kablo-kesik` sınıflarında yaşar; başka yerde ikinci bir görsel sistem kurma.

**Fener**: imleç renkli leke bırakmaz; yalnız imlecin çevresindeki ızgara
noktalarını bal rengine yakar (`.lamba`, `--mx/--my`). Dokunmatikte yok, imleç
pencereden çıkınca söner.

**Erişilebilirlik**: her sayfada gövdenin ilk öğesi "İçeriğe atla" (`.atla`),
ardından `.lamba`, ardından gezinti; `#icerik` ana alanda. Süs oklar
(`→`, `↗`) `aria-hidden`. Altbilgi bağlantıları 44px yüksekliğinde.

Bilinen CSS/JS incelikleri, bozmadan önce nedenini bil:
- **`.js` sınıfı kapısı**: `fener.js` `<html>`'e `.js` koyar (boşluksuz, zaten
  varsa dokunmaz); gizleyen/belirten kurallar (`.js .belir`) yalnız `.js` varken
  geçerli. JS kapalıysa sayfa okunur ve bağlantılar çalışır (statik yedek: Kanal
  kartı, son video ve REHBER listesi HTML'de de yazılı).
- `.belir` öğeleri `translateY` altındayken `getBoundingClientRect()` yanlış
  konum verir; düzen hesabı `offsetTop` zinciriyle yapılır.
- Arka plan sekmesinde animasyon/`requestAnimationFrame` donar; tarayıcıyla
  kontrol ederken sekme önde olmalı.
- `html{scroll-behavior:smooth}` var; kaydırma ölçen kontrollerde
  `scrollTo({top, behavior:'instant'})` kullan, yoksa yarı yolda ölçersin.
- Yalnız `transform`, `opacity`, `filter` canlandır. `width/height/top/left`
  canlandırma.
- Kapak yüklenemezse `videolar.js` görseli gizler, altındaki düz panel kalır.
- Gezinti, altbilgi ve "İçeriğe atla" 8 sayfada **bayt bayt aynı** olmalı
  (test zorlar); değişiklik 8 dosyada birden yapılır. Tek fark `aria-current`.
- `@view-transition { navigation: auto }` sayfalar arası geçiş için; yalnız
  `prefers-reduced-motion:no-preference` altında açık (`ortak/sayfa.css`,
  `araclar/stil.css`). Yalnız Chrome/Edge'de çalışır, diğerlerinde sessizce düşer.
- Çip tek bileşen: `.secenek` (`ortak/sayfa.css`). Dosya adı çipleri (model adı
  örnekleri) mono yazı tipiyle, sayfanın satır içi ek stilinde.
- Türkçe arama her yerde `toLocaleLowerCase("tr")` + `.replace(/ı/g,"i")` ile
  (`sadelestir()`). Yalnız "tr" küçültme "İ"yi çözer ama "CLIP"i "clıp" yapıp
  İngilizce terimleri bulunmaz kılıyordu; iki tarafı da katlamak ikisini çözer.
- Hata sözlüğü birebir eşleşme bulamazsa sorguyu kelimelere bölüp en çok
  kelimesi tutan kayıtları gösteriyor (tam hata mesajı yapıştırılınca).
- `prefers-reduced-motion` altında bütün animasyonlar sıfırlanıyor; yeni
  animasyon eklersen `ortak/tuval.css`'teki bloğa da bak.
- Altbilgideki dev "lyda" yazısı süs (`aria-hidden`), kontrast ölçümüne girmez.

## Kod düzeni

Build adımı, bağımlılık, framework **yok** — düz HTML/CSS/JS. Öyle kalsın;
bir araç zinciri eklemek bu projenin boyutuna göre net bir kayıp.

- Her sayfa `ortak/tuval.css` + `ortak/fener.js`'i bağlar; jetonlar, gezinti,
  altbilgi orada. Kopyalama, orada ara.
- `index.html`, `kanal/`, `prompter/`, `rehber/`: ortak dosyalar + `ortak/sayfa.css`
  (+ gereken `ortak/*.js`). Veri `ortak/veriler.js`'te, her sayfa yalnız kendi
  kabını taşır; kabı olmayan işlev sessizce çıkar.
- `araclar/*/`: `/araclar/stil.css` + sayfaya özel satır içi ek. Ortak jetonları
  (`.sayfa`, `.geri`, `h1`, `.panel`, `.tablo`) orada ara. `sozluk/index.html`
  stili satır içi, ama jetonlar `var()`.
- JS yok denecek kadar az ve ES5 (`var`, fonksiyon bildirimi; ok fonksiyonu,
  `async/await`, `let/const` yok). Mevcut dosyalarda bu üslubu sürdür.
- Dış bağlantılar her zaman `target="_blank" rel="noopener"`.
- Sayfa `<!DOCTYPE html>` ile başlamalı, önünde tek boşluk bile olmasın
  (quirks mode'a düşüyor — bir kez oldu).

## Çalışma kuralları

Bu bölüm Emir'le çalışırken öğrenilenler. Teknik kurallar kadar bağlayıcı.

1. **Soru sorulduğunda değişiklik yapma.** "Şu nasıl olur?", "bu ne?",
   "başvuru ne tam olarak?" — bunlar soru. Cevap ver, dur, onay bekle. İki kez
   bu yüzden fırça yedim: *"Oğlum niye hemen değiştirdin amk soru sormuştum."*
2. **Belirsiz sinyalle silme.** "Şuan yok" bir şeyin kaldırılması talebi
   değildi; oynatma listesi satırını ve X simgesini silince *"lan niyer sildin
   kalsın öyle"* geldi. Silmek geri alması en pahalı iş; emin değilsen sor.
3. **Dürüst teşhis koy.** Beğenmediği bir tasarımda "neden olmadığını" açıkça
   söylemek işe yarıyor; savunmak yaramıyor.
4. **Darboğazı hatırlat.** Sitenin cilası değil, **video içeriği** eksik. Site
   işi sonsuza kadar genişletilebilir; buna harcanan zaman içerikten çalıyor.
5. **Kendi alanında ona güven.** Sözlük, hata açıklamaları, model adı
   çözümlemeleri benim yazdığım metinler ama **onun** alanı — doğruluk
   kontrolü ondan geçmeli.
6. Windows uzantıları gizliyor: dosya adı isterken `01.jpg` gibi tam ad verme,
   `01` de — yoksa `01.jpg.jpg` oluyor (bir kez oldu).

## Değişiklik öncesi doğrulama

Her commit öncesi (Windows'ta `python`; `python3` Store kısayoluna gidiyor):

```bash
PYTHONIOENCODING=utf-8 python dogrula.py                  # etiket dengesi + iç bağlantılar + DOCTYPE → Temiz.
PYTHONIOENCODING=utf-8 python testler/tasarim_testi.py    # jeton, yasaklı renk, ES5, yedekler → TAMAM
```

Görsel kontrol için yerel sunucu:

```bash
python -m http.server 8777     # depo kökünden
```

Kontrast ölçümü: tarayıcıda her görünen metin için `getComputedStyle` rengi ile
en yakın opak ata arka planı (yarı saydamlar üst üste bindirilerek) WCAG bağıl
parlaklığıyla karşılaştırılır; `.belir` öğelerine `gorundu` ekleyip ölç. Önbellek
CSS'i eski tutar: `cache-control: no-cache` gönder.

Playwright'la (bulut kutusunda) ekran görüntüsü alırken iki tuzak var:
- Chromium `/opt/pw-browsers/` altında, `executablePath` ile verilmeli;
  `playwright install` **çalıştırma**.
- Bu kutuda CDN'ler (Google Fonts dahil) ve `lyda.info` 403 dönebilir; yazı
  tipleri düşer, düzen yine de doğrulanabilir. npm ve GitHub erişimi açık.

## Commit

Mesajlar Türkçe, emir kipi, tek satır: *"İki alan arasına ayraç ekle"*,
*"Hata sözlüğü aracı ekle"*. Gövde gerekiyorsa boş satırdan sonra.

Commit'in yazarı `Claude <noreply@anthropic.com>` olmalı. Nereden commit
attığına göre "Verified" farklı sağlanıyor:

- **Bulut / web oturumu:** commit'i ortam imzalıyor; yazar Claude yeterli.
- **Emir'in Windows bilgisayarı (yerel):** depo SSH anahtarıyla imzalıyor
  (`~/.ssh/lyda_imza`, `commit.gpgsign` yerel ayarda açık). GitHub imzayı
  yalnız **committer** e-postası hesapta doğrulanmışsa kabul eder, o yüzden
  committer Emir'in kimliği (`Lyda <lyda@lyda.info>`, git ayarında zaten var)
  kalmalı, yazar Claude verilmeli:
  `git commit --author="Claude <noreply@anthropic.com>" -m "…"`.
  Committer'ı Claude yaparsan GitHub commit'i "Unverified" gösterir.
  Bu makinede `python3` Store kısayoluna gidiyor; `python` kullan.

## Yeni bölüm yayınlanınca

1. Videoyu `ortak/veriler.js` içindeki `VIDEOLAR` dizisinin **başına** ekle
   (`kimlik`, `bolum`, `baslik`, `kisa`, `sure`, `tarih`). Karşılamadaki Kanal
   kartı, Kanal sayfasındaki son video ve video ızgarası JS ile bu diziden gelir.
   Dizi boşalırsa kapak yerine düz panel görünür.
2. Gerekiyorsa `REHBER`'e kayıt ekle (`baslik`, `kisa`, `bag`, `durum`:
   `hazir` | `yakinda`). `bag` şimdilik YouTube video adresi.
3. Statik yedekleri (JS'siz görünüm) güncelle: `index.html` `#kanal-kapi`,
   `kanal/index.html` `#son-video` ve `#video-izgara`, gerekiyorsa
   `rehber/index.html` `#rehber-liste`. Testler yedeklerin `veriler.js` ile
   tutarlı olduğunu denetler.
4. İki doğrulama komutunu çalıştır (yukarıda).

## Bilinen eksikler ve yer tutucular

- **Lyda Prompter askıda**: çalışan araç, demo ve örnek yok; `/prompter/` yalnız
  "yakında" der. Araç gelince sayfa, kapı kartı ve gezinti "yakında" etiketi
  birlikte güncellenir.
- **Metinler yer tutucu, Emir'in onayında**: karşılama cümlesi, üç kapının
  açıklamaları, Kanal/Rehber/Prompter sayfa cümleleri. Yayından önce onayından
  geçer; Emir düzeltince buradan kaldır.
- **7 durak kaldırıldı (2026-12-11)**: eski yol haritası, omurga ve canlı tuval
  git geçmişinde durur; rehber içeriği yeniden
  kurulacak, çerçeve esnek. Rehberde şimdilik yalnız yayındaki iki video var.
- `discord.gg/lyda` — davet bağlantısı **teyit edildi** (Emir, 2026-12-10).
- Kanal sayfasındaki "Tüm videolar" bağlantısı gerçek oynatma listesi kimliği
  gelene kadar `youtube.com/@lydaai/videos` adresine gider.
- "Modeller" konu başlığı benim koyduğum geçici bir ad; değişebilir.
- `og:url` `https://lyda.info` (sonda eğik çizgi yok), canlı bağlantı
  `lyda.info/` olarak görünüyor — kozmetik tutarsızlık, dokunulmadı.
- Maskot (kedi) sitede kullanılmıyor; yalnız `paylasim.png` içinde var.

## Sırada ne var

Emir'in onayladığı ama **girdi beklediği** işler:

- **Sampler/scheduler karşılaştırma aracı** — sabit seed'de örnek görsel
  ızgarasını onun üretmesi lazım.
- **Workflow galerisi** — onun `.json` workflow dosyaları lazım.
- **Lyda Prompter'ın kendisi** — şu an yalnız "yakında" sayfası; çalışan araç değil.
- Sözlük / hata sözlüğü / model adı metinlerinin doğruluk kontrolü.

Emir'in **onayını bekleyen içerik** (bloklamaz, yayından önce):

- Karşılama cümlesi, kapı metinleri ve Kanal/Prompter/Rehber sayfa cümleleri
  (yer tutucu).
- Rehber içeriğinin yapısı (7 durak kaldırıldı, 2026-12-11; yeniden kurulacak).
- Topluluk kartlarındaki açıklama metinleri.

