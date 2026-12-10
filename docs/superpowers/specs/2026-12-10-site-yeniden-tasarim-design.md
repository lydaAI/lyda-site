# lyda.info yeniden tasarımı: "Canlı Tuval"

Tarih: 2026-12-10 · Karar veren: Emir · Yazan: Claude
Onaylı prototip: `.superpowers/brainstorm/2556-1796874142/content/nefes-v2.html`
(commit'lenmez; yerelde durur, görsel referans budur)

## Neden

lyda.info, Lyda AI YouTube kanalının web yüzü. Emir'in istediği: sitenin
"en güzel, en profesyonel" hali; mevcut tasarım sistemine sadık kalmak
zorunlu değil (Emir, 2026-12-10: "Benim tasarım sistemime sadık kalmana
gerek yok. En güzelini istiyorum.").

Site üç şeyi taşıyacak (Emir'in sözleriyle):
1. **Lyda Prompter** sitede çalışacak.
2. **YouTube kanalı ve topluluklar** hakkında bilgi.
3. **ComfyUI öğretici** kısmı (rehber, sözlük, araçlar).

Gelen ziyaretçinin çoğu YouTube'dan gelecek; sitenin ilk işi "bu kanal
canlı, burada senin için üç şey var" demek.

## Seçilen yön

Üç görsel yön gösterildi (A Node Tuvali, B Sıcak Defter, C Stüdyo).
Emir: "%55 C, %45 A" ve "şaşırt beni". Bunun üzerine ikisini birleştiren
**Canlı Tuval** prototipi yapıldı; Emir "Devam et" dedi.

- C'den: video ve Prompter önde, iddialı bir ürün/YouTuber sitesi dili.
- A'dan: sayfanın kendisi bir ComfyUI tuvali; bölümler düğüm, aralarında kablo.
- B elendi: açık tema ve maskot öne çıkmıyor.

### Yaklaşımlar (nasıl yapılacağı)

| Yaklaşım | Artı | Eksi |
|---|---|---|
| **Düz HTML/CSS/JS, build yok, GitHub Pages (seçilen)** | Mevcut düzen, sıfır maliyet, Emir'in alışkanlığı, `main`'e push = canlı | Video listesi elle güncellenir |
| Astro/Next gibi bir framework | Bileşen, veri dosyası | Build adımı ve bağımlılık; CLAUDE.md bunu açıkça kayıp sayıyor |
| Prompter ile birlikte sunuculu site | Tek yerde her şey | Prompter henüz hazır değil; statik siteyi gereksiz yere ağırlaştırır |

Claude'un kararı: düz HTML. Prompter hazır olunca kendi alt alanında
(`app.lyda.info` gibi) ayrı çalışır; bu site ona yalnız vitrin ve bağlantı verir.

## Hedefler

- Ana sayfa ilk ekranda kanalı, Prompter'ı ve öğreticiyi birlikte gösterir.
- Giriş ekranı **canlı bir node tuvali**: düğümler kablolarla bağlı, sayfa
  ComfyUI kuyruğu gibi kendi kendine "çalışır" (prototipteki döngü).
- Bütün site (ana sayfa, `/rehber/`, `/sozluk/`, `/araclar/*`) aynı yeni
  görsel dili kullanır.
- Mevcut URL'ler bozulmaz.
- WCAG AA: metin kontrastı ≥ 4,5:1, klavye ile her şey erişilebilir,
  `prefers-reduced-motion` saygısı.

## Hedef olmayanlar

- Lyda Prompter'ın kendisi (arayüzü, hesap, API). Bu iş ayrı proje.
- E-posta toplama / bülten altyapısı.
- Çok dillilik.
- Rehber bölüm içeriklerinin yazılması (içerik Emir'in videolarına bağlı).

## Başarısızlık sayılacaklar (çalışsa bile)

- Uydurma içeriğin canlıya çıkması: sahte video adı, sahte süre, sahte
  "Bölüm 3 yayında", sahte abone/üye sayısı. Prototipteki bütün bu metinler
  yer tutucu; canlıda yalnız gerçek veri durur, yoksa o öğe hiç görünmez.
- Animasyonun içeriği okunmaz yapması veya telefonu yorması.
- Mevcut bir bağlantının (`/sozluk/`, araç adresleri) 404'e düşmesi.
- Bir build adımı ya da npm bağımlılığı eklenmesi.

## Kısıtlar

- GitHub Pages, `lydaAI/lyda-site`, `main`'e push = canlı; push yalnız
  Emir "yayınla" deyince.
- `CNAME` dosyasına dokunulmaz.
- Kod adları Türkçe, JS ES5 üslubu (prototipteki `async/await` döngüsü
  ES5'e çevrilir: `setTimeout` zinciri).
- Dış bağlantılar `target="_blank" rel="noopener"`.
- Her sayfa `<!DOCTYPE html>` ile başlar; commit öncesi `python dogrula.py`.

## Görsel dil (yeni sistem)

Mevcut "Lyda AI" tasarım sisteminden bilinçli çıkış (Emir'in izniyle).
Bu kararlar `CLAUDE.md` Marka bölümüne yazılır, eskisi güncellenir.

**Renkler**

| Ad | Değer | Kullanım |
|---|---|---|
| `--zemin` | `#09090C` | sayfa zemini |
| `--panel` | `#121217` | kart, düğüm gövdesi |
| `--panel-2` | `#17171E` | hover, ikincil yüzey |
| `--cizgi` | `#25252F` | kenar |
| `--cizgi-2` | `#33333F` | belirgin kenar |
| `--metin` | `#F3F1EE` | ana metin |
| `--ikincil` | `#B4AEA6` | açıklama |
| `--soluk` | `#8C867E` | en soluk metin; panel üstünde 4,5:1 kontrolü yapılacak, tutmazsa açılır |
| `--kirmizi` | `#FF5A4E` | tek ana vurgu (eskisiyle aynı) |
| `--uzerinde` | `#1A0B08` | kırmızı dolgu üstündeki metin |
| `--bal` | `#FFC857` | ikinci vurgu: ikinci kablo tipi, "yeni", ilerleme, odak halkası |

Kurallar korunur: yeşil yok; anlam yalnız renkle verilmez; saf `#000`/`#FFF` yok.

**Yazı tipleri** (Google Fonts): Bricolage Grotesque 800 başlıklar,
Manrope 400/500/700/800 gövde, JetBrains Mono kod/etiket
(`font-variant-ligatures:none`). Türkçe karakterler (ğ, ş, ı, İ) üç fontta
da prototipte doğru göründü.

**Biçim**: köşeler 10/14/16/20/24/32 px; zeminde 24 px'lik nokta ızgarası;
kartlar düz panel + 1 px kenar. Gölge yalnız düğümlerde (yükseklik hissi).

**Kablo metaforu**: kablolar düğümlerin port'larından çıkan bezier eğriler.
Kırmızı kablo = bilgi/video akışı, bal kablo = üretim akışı, soluk kesikli
kablo = topluluk bağlantısı. Rehber sayfasında tek yatay kablo durakları bağlar.

## Sayfalar ve bölümler

### Ana sayfa `/`

1. **Gezinti**: yüzen hap biçimli çubuk; logo (`lyda` + kırmızı nokta),
   Öğren / Videolar / Prompter / Topluluk (sayfa içi çapalar),
   sağda kırmızı "Abone ol" (YouTube kanalına). Dar ekranda bağlantılar gizlenir,
   logo ve Abone ol kalır.
2. **Giriş (canlı tuval)**: solda başlık "Yapay zekâyı düğüm düğüm öğren.",
   altında açıklama, iki düğme (Son videoyu izle / Rehbere başla) ve üç sayı
   (yalnız gerçek sayılar: 7 rehber bölümü, 45 terim, 4 araç).
   Sağda tuval, dört düğüm:
   - **Son Video**: en son videonun küçük görseli, adı, süresi; tıklayınca YouTube'da açılır.
   - **Lyda Prompter**: Türkçe fikir yazılıyor, İngilizce prompt üretiliyor
     (örnek, başlıkta "örnek" ibaresi). Prompter yayına girene kadar demo.
   - **Görsel**: 20 adım sayacı, görsel bulanıktan nete (difüzyon taklidi).
     Görseller sitedeki `gorseller/` dosyaları; her görsele uygun örnek prompt eşlenir.
   - **Topluluk**: küçük avatar dizisi (site görselleri) ve Discord çağrısı.
   Döngü: video düğümü çalışır → kırmızı kabloda akış → Prompter yazar →
   bal kabloda akış → Görsel netleşir → 3 sn bekler → sıradaki örnek.
   Düğümler başlığından sürüklenebilir (yalnız ince imleçli cihazlarda),
   kablolar onlarla esner. İmleç etrafında ızgarada bal rengi ışık.
3. **01 / Öğren**: rehberin 7 durağı tek kabloyla bağlı yatay yol
   (gerçek bölüm adları: Kurulum, Arayüz ve node mantığı, Model seçimi ve
   kurulumu, LoRA kullanmak, Sıfırdan workflow, Kaydetmek ve paylaşmak,
   KSampler ayarları). Durum gerçek: yayında olan kırmızı "hazır", diğerleri
   "yakında". Altında 4 araç kartı (sözlük, hata sözlüğü, model adı çözücü,
   çözünürlük seçici), her biri kendi sayfasına.
4. **02 / Videolar**: 1 büyük + 4 küçük video kartı; gerçek videolardan.
5. **03 / Üret**: Prompter vitrini; başlık "Türkçe düşün, Lyda yazsın.",
   sohbet önizlemesi (örnek olduğu yazılı), "yakında" durumu.
6. **04 / Topluluk**: Discord büyük kart; YouTube, Instagram, X, e-posta.
   Mevcut sitedeki gerçek bağlantılar kullanılır.
7. **Altbilgi**: dev çerçeve yazı "lyda." + iç sayfa bağlantıları.

### İç sayfalar

`/rehber/`, `/sozluk/`, `/araclar/cozunurluk/`, `/araclar/model-adi/`,
`/araclar/hatalar/`: içerik ve işlevler aynen kalır; yalnız görsel dil
değişir (yeni renkler, fontlar, gezinti çubuğu, altbilgi, nokta ızgarası
zemin). `araclar/stil.css` yeni sistemin paylaşılan dosyası olur;
`sozluk/index.html` satır içi stili de yeni jetonlara geçer.
Rehber sayfasının yol haritası ana sayfadaki "yedi durak" görünümünü kullanır.

## Hareket

- Döngü yalnız giriş tuvali görünürken çalışır (IntersectionObserver +
  `visibilitychange`); ekran dışındayken durur.
- Görsel netleşmesi WAAPI ile (`element.animate`), kablo akışı CSS
  `stroke-dashoffset`, kaydırınca belirme CSS geçişi.
- Eğri: `cubic-bezier(.23,1,.32,1)`.
- `prefers-reduced-motion`: döngü yok; tuval son hâliyle durağan (prompt
  yazılı, görsel net); belirme ve çizilme animasyonları kapalı.
- Dar ekranda (< 1080 px) tuval düğümleri sabit yerleşimle alt alta dizilir,
  sürükleme kapalı; kablolar yine çizilir.

## Prototipten taşınmayacaklar (denetim uyarıları)

Prototip `impeccable` denetiminde şunları aldı; uygulamada kapatılır:
- düşük kontrast (özellikle `--soluk` panel üstünde) → ölçülüp düzeltilir;
- 11–12 px altı metinler → en az 12 px etiket, 14 px gövde;
- başlık seviyesi atlama (h1 → h3) → düzgün h2/h3 sırası;
- sıkışık iç boşluk;
- dekoratif radyal ışık lekeleri: kaldırıldı; yerine fener (yukarıda).

## Veri ve yedek durumlar

- **Video verisi** (şu an 2 video var, yukarıdaki tablo): elle tutulan küçük bir liste (sayfa içinde tek bir JS
  dizisi: YouTube kimliği, başlık, süre, tarih). Küçük görseller
  `i.ytimg.com/vi/<id>/hqdefault.jpg` adresinden. Liste boşsa:
  Son Video düğümü **Kanal** düğümüne dönüşür (kanal adı, "Abone ol",
  YouTube'a bağlantı); "Son videoyu izle" düğmesi "Kanala git" olur;
  "02 / Videolar" bölümü gizlenir. Döngünün ilk adımı Kanal düğümünden başlar.
  1–4 video varsa ızgara o kadar kartla kurulur.
- **Rehber durumu**: yazılı rehber metinleri henüz yok, ama iki video
  yayında. Video karşılığı olan duraklar kırmızı ve "▶ Bölüm N" rozetli,
  YouTube'a bağlanır; diğerleri "yakında". Sayı satırı "2 bölüm yayında".
- **Bağlantılar**: mevcut sitedeki bütün dış bağlantılar korunur
  (CLAUDE.md kural 2: belirsiz sinyalle silme). Topluluk bölümüne
  Hugging Face kartı eklenir; oynatma listesi bağlantısı Videolar bölümünün
  "Tüm videolar" düğmesi olur. Kimliği olmayan (yer tutucu) bağlantılar
  bugünkü gibi askıda kalır; Emir verince dolar.
- **Örnek prompt'lar**: Prompter demosundaki Türkçe fikir ve İngilizce
  prompt metinlerini Claude yazar; her biri arayüzde "örnek" diye
  işaretlenir ve görselin gerçek üretim prompt'u olduğu iddia edilmez.
  Metinler yayından önce Emir'in onayından geçer (CLAUDE.md kural 5).

## Bütün sitede tuval zemini ve ışık (Emir, 2026-12-10)

Emir: ışık efekti kalsın, sitenin tamamında olsun; arka plan da her yerde
ComfyUI tuvali gibi olsun; ama "yapay zekâ klişesi" olmaktan çıksın.
Bunun için ışık **renkli sis** olmaktan çıkıp tuvalin kendisine bağlandı:

- **Tuval zemini**: her sayfada sabit (`position:fixed`) 24 px nokta ızgarası.
- **Fener**: imleç renkli bir leke bırakmaz; yalnız imlecin çevresindeki
  ızgara noktalarını bal rengine yakar (ComfyUI tuvalinde el feneri gibi).
  Yalnız fareyle çalışır; dokunmatik ekranda yok. İmleç pencereden çıkınca söner.
- **Kaldırılan klişeler**: girişteki kırmızı radyal parıltı, imleci izleyen
  kırmızı sis, kart köşelerindeki renkli hâleler, altbilgideki parlayan nokta.
- **Omurga kablosu (çalışma izi)**: ana sayfada bölümlerin solundan geçen
  dikey kablo. Kaydırdıkça kırmızı sinyal ilerler; ucunda beyaz bir düğüm.
  Her bölüm başlığının yanındaki port, sinyal ulaşınca dolar ve başlık
  etiketi `bekliyor` → `✓ çalıştı` olur (ComfyUI'da düğümlerin sırayla
  çalışması gibi). Dar ekranda (< 1080 px) gizlenir. Hareket azaltma
  açıksa kablo tamamen dolu ve bütün bölümler "çalıştı" görünür.
- İç sayfalarda (rehber, sözlük, araçlar) tuval zemini ve fener aynen;
  omurga yalnız ana sayfada ve rehber yol haritasında.

## Gerçek videolar (Emir'in verdiği)

| Bölüm | Başlık (YouTube) | Süre | Tarih | Kimlik |
|---|---|---|---|---|
| 1 | ComfyUI Türkçe Rehber #1 — Sıfırdan Kurulum ve İlk Görsel | 30:37 | 2026-10-21 | `hUWbsawwKic` |
| 2 | ComfyUI Türkçe Rehber #2 — Sıfırdan Workflow Kurmak ve KSampler Ayarları | 29:48 | 2026-12-03 | `BmQpvZtgzoY` |

- Bölüm 2'de YouTube gömme kapalı (`playableInEmbed:false`); videolar
  sitede oynatılmaz, YouTube'da açılır.
- Küçük görseller bölüm adını ve maskotu zaten içeriyor; üstüne yazı
  bindirilmez, başlık kartın altına yazılır.
- Videolar bölümü: Bölüm 2 büyük, Bölüm 1 küçük, üçüncü kart kesik
  çerçeveli "Bölüm 3 hazırlanıyor · Kanala abone ol".
- Giriş etiketi: "YENİ · Bölüm 2 yayında: Workflow ve KSampler".
- Sayılar: "2 bölüm yayında", "45 terim", "4 araç".
- Rehber durakları ↔ video eşleşmesi (**Emir doğrulayacak**):
  Kurulum → Bölüm 1; Sıfırdan workflow ve KSampler ayarları → Bölüm 2;
  diğer dördü "yakında".

## Yapıcıya bırakılanlar

- Dosya bölünmesi (ortak CSS/JS dosyası mı, satır içi mi), sınıf adları.
- Mobil yerleşimin ayrıntısı, kırılma noktaları.
- Döngü zamanlamaları (prototipteki değerler başlangıç noktası).
- Gezinti çubuğundaki bağlantıların iç sayfalarda neyi gösterdiği.

## Claude'un verdiği kararlar (Emir kontrol etsin)

1. Düz HTML, build yok, Prompter ayrı alt alanda.
2. Prompter "Haber al" e-posta kutusu **canlıya çıkmaz** (sunucu yok);
   yerine "Discord'da haber al" düğmesi.
3. Arka plandaki akan görsel duvarı kaldırılır.
4. Yer tutucu veriler canlıya çıkmaz; gerçek veri yoksa o öğe gizlenir.
5. Yeni fontlar ve koyu zemin, bu sitede mevcut tasarım sisteminin yerini
   alır (Emir'in açık izni); `CLAUDE.md` Marka bölümü buna göre yeniden
   yazılır. claude.ai'deki "Lyda AI" tasarım sistemi artifact'ına
   dokunulmaz; o, kanalın diğer işleri için durur.
6. Video listesi boşken Kanal düğümü yedeği (bugün gerekmiyor, 2 video var).
9. Işık: renkli sis yerine yalnız ızgara noktalarını yakan fener; omurga
   kablosu kaydırmayla "çalışır". Discord daveti `discord.gg/lyda` çalışıyor
   (Emir, 2026-12-10).
7. Hugging Face ve oynatma listesi bağlantıları korunur.
8. Örnek prompt'ları Claude yazar, "örnek" etiketiyle; Emir onaylar.
