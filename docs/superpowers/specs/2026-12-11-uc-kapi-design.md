# Lyda AI sitesi: karşılama + üç kapı (tasarım)

Tarih: 2026-12-11 · Durum: Onaylandı (Emir, 2026-12-11)
Önceki spec: `2026-12-10-site-yeniden-tasarim-design.md` (Canlı Tuval). Renk, yazı,
köşe ve hareket jetonları oradan aynen geçer; bu belge yalnız **site yapısını ve
ana sayfayı** değiştirir.

## Neden

Canlı Tuval tasarımı Rams denetiminde 13/30 aldı (`.superpowers/design-is-canli-tuval/`).
En büyük kayıp dürüstlük ve anlaşılırlıktı: giriş, henüz olmayan Prompter'ı
çalışıyormuş gibi gösteriyordu ve ilk ekran ComfyUI jargonuyla doluydu.

Emir'in asıl itirazı daha temel: **Site onu bir ComfyUI kursuna hapsediyor.** Lyda AI
bir yapay zekâ kanalı. Ağırlık ComfyUI'da olsa da kanal oraya sıkışmamalı. Şimdiye
kadar kanal, Prompter ve rehberi tek sayfaya sıkıştırmaya çalıştık. Emir'in istediği,
bunların **bir sitenin üç ayrı parçası** olması: her birinin kendi sayfası olsun,
ana sayfa da güzel bir karşılama olsun.

## Hedefler

1. Ana sayfa Lyda AI'ı ComfyUI'a sıkıştırmadan tanıtır ve ziyaretçiyi üç kapıdan
   birine yönlendirir.
2. Kanal, Prompter ve Rehber'in her biri ayrı bir sayfadır ve kendi başına büyüyebilir.
3. Sitede hiçbir şey olduğundan fazlasını iddia etmez. Prompter yalnızca "yakında"
   olarak görünür, sahte çıktı ya da sahte sayaç olmaz.
4. Önce iskelet kurulur. İçerik (rehber yapısı, metinler) sonra gelir ve iskelet
   buna esnek kalır.

## Hedef dışı

- Rehberin içerik yapısı. 7 durak, sözlük ve araçlar bunun temeli **değil**; Emir
  bu kısmın çok değişeceğini söyledi.
- Prompter'ın kendisi, demosu ya da örnek çıktıları. Hepsi askıda.
- Yeni renk, yazı tipi ya da tasarım sistemi.
- Sözlük ve araç sayfalarının yeniden tasarımı. Bunlar yalnızca ortak düzeltmeleri
  alır (aşağıda).

## Başarısızlık sayılacaklar

- Ana sayfanın yine "ComfyUI kursu" gibi okunması.
- Prompter'ın kullanılabilir gibi görünmesi: yazı alanı, imleç, örnek çıktı.
- Sayfaların ayrı ayrı uydurulmuş gibi durması. Dördü aynı ailenin parçası olmalı.
- Büyük süs, az içerik. Fener kalıyor, gerisi içerik.

## Yaklaşımlar (karşılama sayfası için)

| | Yaklaşım | Artısı | Eksisi |
|---|---|---|---|
| **1** | **Sahne + üç kapı**: büyük karşılama cümlesi, altında üç ayrı karakterde kart | Gerçek içerik (son video) ilk ekranda; üç parça eşit ve net; telefonda doğal olarak alt alta dizilir | Kart düzeni tanıdık bir kalıp |
| 2 | Düğüm haritası: ortada Lyda, üç kabloyla üç düğüme bağlı | Node estetiğini en iyi taşıyan | Gerçek içerik yok; dar ekranda kablolar dağılır |
| 3 | Editoryal satırlar: dev başlıklı üç satır | En temiz, en uzun ömürlü | Soğuk, kanalın enerjisi yok |

**Seçilen: 1** (Emir, 2026-12-11, "Evet, 1"). Taslak:
`.superpowers/design-is-canli-tuval/ekran/karsilama-m1.png`.

## Site haritası

| Adres | Sayfa | Durum |
|---|---|---|
| `/` | Karşılama | yeniden yazılır |
| `/kanal/` | Kanal | yeni |
| `/prompter/` | Prompter | yeni, "yakında" |
| `/rehber/` | Rehber | yeni çerçeveye geçer |
| `/sozluk/`, `/araclar/*/` | Mevcut sayfalar | adresleri aynı kalır, yalnızca ortak düzeltmeler |

**Gezinti** (dört sayfada aynı, `ortak/tuval.css`): solda `lyda.` logosu (ana sayfaya
gider), ortada hap içinde `Kanal · Rehber · Prompter [yakında]`, sağda kırmızı
"Abone ol" düğmesi (YouTube kanalı). Bulunulan sayfa `aria-current="page"` ile
işaretlenir. Prompter menüde son sıradadır ve soluk durur, ama tıklanabilir:
"yakında" sayfasına gider.

**Altbilgi**: mevcut ortak altbilgi kalır (sosyal bağlantılar, mail).

## Karşılama sayfası (`/`)

Yukarıdan aşağı:

1. **Gezinti.**
2. **Sahne**: karşılama cümlesi + kısa alt metin. Cümle ComfyUI'a değil yapay zekâ
   ile üretmeye işaret eder. Taslaktaki metin ("Yapay zekâyla üretmeyi Türkçe
   anlatıyorum.") **yer tutucudur, Emir onaylayacak**. Başlık 72–80px aralığında
   tutulur ki 1440×900 ekranda üç kapının üst kısmı ilk ekranda görünsün. Başlığın
   üstüne etiket satırı konmaz.
3. **Üç kapı**: masaüstünde yan yana (Kanal geniş, diğer ikisi eşit), < 900px'te alt alta.
   Kartın tamamı tek bir bağlantıdır.
   - **Kanal**: içinde son videonun kapağı ve bölüm/süre bilgisi (`VIDEOLAR[0]`).
     Altında başlık, bir cümle, "Kanala gir →". Bağlantı `/kanal/`.
     `VIDEOLAR` boşsa kapak yerine düz panel gösterilir.
   - **Prompter**: kesik kenarlı, zemin rengi, "Yakında" rozeti. Ne olacağını anlatan
     tek cümle. **Yazı alanı, imleç ya da örnek yoktur.** Bağlantı `/prompter/`.
   - **Rehber**: küçük statik node çizimi (süs, `aria-hidden`), başlık, bir cümle,
     "Rehbere gir →". Bağlantı `/rehber/`.
4. **Altbilgi.**

Bu sayfada artık yok: canlı düğüm tuvali, ComfyUI kuyruğu döngüsü, omurga kablosu,
sürükleme, istatistik satırı, 01–04 numaralı bölümler.

## Kanal sayfası (`/kanal/`)

- Başlık + bir cümle (yer tutucu).
- **Son video** büyük kart (`VIDEOLAR[0]`).
- **Bütün videolar** ızgarası (`VIDEOLAR`, mevcut `ana/videolar.js` mantığı). "Tüm
  videolar" bağlantısı gerçek oynatma listesi kimliği gelene kadar
  `youtube.com/@lydaai/videos` adresine gider.
- **Topluluk**: Discord (`discord.gg/lyda`), Instagram, X kartları. Sahte yüz ya da
  sayı olmaz.
- Video kapağı yüklenemezse düz panel ve başlık gösterilir.

## Prompter sayfası (`/prompter/`)

- "Yakında" rozeti, başlık, aracın ne yapacağını anlatan 2–3 cümle (yer tutucu,
  Emir onaylayacak).
- Haberdar olmak için tek yol: YouTube'a abone ol ya da Discord. Form ya da mail
  toplama yok.
- Demo, örnek prompt ya da örnek görsel yok.

## Rehber sayfası (`/rehber/`)

İçeriğe bağlı olmayan bir **çerçeve**:

- Başlık + bir cümle (yer tutucu).
- **"Buradan başla"** alanı: içi `ana/veriler.js` içindeki yeni bir `REHBER` dizisinden
  dolar (`baslik`, `kisa`, `bag`, `durum: 'hazir' | 'yakinda'`). Şimdilik içinde
  yalnızca yayındaki iki video bölümü var. Dizi boşsa alan "Rehber hazırlanıyor"
  der.
- **"Kaynaklar"** alanı: mevcut sözlük ve üç araç sayfasına kartlar. Bu sayfalar
  zaten var; burada sadece listelenirler.

Şu anki 7 duraklı yol haritası ve rozetleri bu sayfadan kalkar. Kod git geçmişinde
durur, yeniden yapı gerekirse oradan alınır. **Emir'in onayı gerekir** (bkz. açık
sorular).

## Ortak düzeltmeler (bütün sayfalar, denetimden)

- Her sayfanın başına "İçeriğe atla" bağlantısı.
- Aynı çip dört farklı şekilde yazılmış; hepsi tek bileşene (`.secenek`) indirilir.
- 16px kart köşesi `--kose-kucuk`/`--kose-orta` jetonuna bağlanır.
- Sözlükteki `#temizle` düğmesine `font:inherit` verilir.
- `prefers-reduced-motion` altında `@view-transition` kapatılır.
- Topluluk avatarları (`/gorseller/*` 30px) kaldırılır.

## Kalan ve kalkan parçalar

| Parça | Karar |
|---|---|
| `ortak/tuval.css` jetonları, nokta ızgarası, `.belir` | kalır |
| `ortak/fener.js` (imleç ışığı) | kalır, bütün sayfalarda |
| `ana/veriler.js` `VIDEOLAR` | kalır; `REHBER` eklenir; `ORNEKLER` kaldırılır |
| `ana/videolar.js` | kalır, Kanal sayfasında kullanılır |
| `ana/tuval.js`, `ana/dongu.js`, `ana/omurga.js` | kaldırılır (git geçmişinde durur) |
| Kablo renk anlamı (kırmızı veri, bal görsel) | yalnız Rehber kartının süs çiziminde |

## Kısıtlar

- Düz HTML/CSS/ES5, build yok, Türkçe sınıf adları. Bağımlılık eklenmez.
- `CNAME` dosyasına dokunulmaz. `main`'e push, Emir "yayınla" demeden yapılmaz.
- Kontrast eşikleri, yeşil yasağı, doğrusal gradyan yasağı ve 3px bal odak halkası
  aynen geçerli.
- Dış bağlantılarda `target="_blank" rel="noopener"`.
- `dogrula.py` ve `testler/tasarim_testi.py` yeni yapıya göre güncellenir ve geçer.
- Çalışma `canli-tuval` dalının üstüne açılan yeni bir dalda yapılır (benim kararım:
  jetonlar ve ortak dosyalar orada).

## Kurucu denetiminden çıkan kararlar (benim kararlarım)

- **Paylaşılan veri ve kod `ortak/`'a taşınır.** `ana/veriler.js` → `ortak/veriler.js`,
  `ana/videolar.js` → `ortak/videolar.js`. `videolar.js` tek bir dosyada üç küçük
  işlev sunar: karşılamadaki Kanal kartı, Kanal sayfasındaki son video kartı,
  video ızgarası. Her sayfa yalnızca kendi kabını taşır; kabı olmayan işlev sessizce
  çıkar. `ana/` klasörü boşalırsa silinir.
- **Yeni gezinti bütün sayfalara gelir**: sözlük ve üç araç dahil. Ortak bileşen
  olduğu için bu "ortak düzeltme" sayılır. Bağlantılar `/kanal/`, `/rehber/`,
  `/prompter/` olur; eski `/#ogren` gibi çapalar kalkar.
- **Dar ekranda gezinti gizlenmez.** Hamburger yok, üç öğe sığıyor. < 640px'te üstte
  logo ve kısa "Abone" düğmesi, altında tam genişlikte üç öğeli hap. "Yakında"
  etiketi dar ekranda da görünür.
- **Rehber "Kaynaklar"**: sözlük ve **üç** araç (çözünürlük, model adı, hata
  sözlüğü). "Dört araç" ifadesi sözlüğü de sayıyordu.
- **7 durağa bağlı talimatlar emekliye ayrılır.** Uygulama sırasında CLAUDE.md'deki
  "Yeni bölüm yayınlanınca" ve "Dosya ve URL haritası" yeni yapıya göre yazılır.
  `REHBER` dizisindeki `bag` alanı şimdilik YouTube video adresidir.
- **JS'siz yedek**: karşılamadaki Kanal kartı ve Kanal sayfasındaki son video
  statik HTML'de de yazılı olur, JS bunları `VIDEOLAR`'dan günceller. Kapak
  yüklenemezse JS görseli gizler, altındaki düz panel görünür.
- **Dal**: `canli-tuval`'den açılan `uc-kapi`. Bu belge onaydan sonra o dalda
  commit edilir.

## Uygulayıcıya kalan

- Kartların tam ölçüleri, boşluklar, hover ayrıntısı (jetonlar içinde).
- Rehber kartındaki süs çiziminin şekli.
- Kanal ızgarasının kolon sayısı.
- Test dosyalarının yeni beklentileri.

## Emir'in kararları (2026-12-11)

1. Rehber sayfasından 7 duraklı yol haritası kalkar.
2. Karşılama cümlesi ve kart metinleri yer tutucuyla kurulur; Emir sonra düzeltir.
   Yer tutucu metinler yayından önce onayından geçer.
