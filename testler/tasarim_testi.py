# -*- coding: utf-8 -*-
"""Tasarım için statik denetimler. Çalıştır: python testler/tasarim_testi.py"""
import glob
import io
import os
import re
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Yasak renk/yazı taraması burada listelenen yollar üstünde yapılır.
# Sonraki görevler listeyi genişletir. Klasör ya da dosya yolu olabilir.
YASAK_TARAMA = ["ortak", "ana", "index.html", "kanal/index.html", "prompter/index.html",
                "rehber/index.html", "sozluk/index.html",
                "araclar/stil.css", "araclar/cozunurluk/index.html",
                "araclar/model-adi/index.html", "araclar/hatalar/index.html"]
YASAK = ["linear-gradient", "#000000", "#000;", "#FFF;", "#FFFFFF",
         "#7BC96F", "Nunito", "Fraunces"]
ES5_YASAK = ["=>", "async ", "await ", "let ", "const "]

RENKLER = {
    "zemin": "#09090C", "panel": "#121217", "panel-2": "#17171E",
    "cizgi": "#25252F", "cizgi-2": "#33333F", "metin": "#F3F1EE",
    "ikincil": "#B4AEA6", "soluk": "#8C867E", "kirmizi": "#FF5A4E",
    "uzerinde": "#1A0B08", "bal": "#FFC857",
}


def oku(yol):
    with io.open(os.path.join(KOK, yol), encoding="utf-8") as f:
        return f.read()


def videolar():
    """ortak/veriler.js içindeki VIDEOLAR: [(kimlik, bolum, kisa)], en yeni başta."""
    v = oku("ortak/veriler.js")
    v = v[:v.index("REHBER")]
    sonuc = re.findall(r"kimlik:'([^']+)',\s*bolum:(\d+).*?kisa:'([^']*)'", v)
    assert sonuc, "veriler.js içinde video bulunamadı"
    return [(k, int(b), ks.replace("\\'", "'")) for k, b, ks in sonuc]


def sade(metin):
    return re.sub(r"\s+", "", metin).lower()


def dosyalar(yollar, uzantilar):
    sonuc = []
    for y in yollar:
        tam = os.path.join(KOK, y)
        if os.path.isdir(tam):
            for kok, _, adlar in os.walk(tam):
                for a in sorted(adlar):
                    if a.endswith(uzantilar):
                        sonuc.append(os.path.join(kok, a))
        elif os.path.isfile(tam):
            sonuc.append(tam)
    return sonuc


def blok(css, baslangic):
    """`baslangic` ile açılan at-kural bloğunun içeriği (iç içe parantez dengeli)."""
    i = css.find(baslangic)
    assert i >= 0, baslangic + " yok"
    j = css.index("{", i)
    derin, k = 1, j + 1
    while derin and k < len(css):
        derin += {"{": 1, "}": -1}.get(css[k], 0)
        k += 1
    return css[j + 1:k - 1]


def test_jetonlar():
    css = sade(oku("ortak/tuval.css"))
    for ad, deger in RENKLER.items():
        assert ("--%s:%s" % (ad, deger.lower())) in css, "jeton eksik: --" + ad


def test_yasak_renkler():
    for yol in dosyalar(YASAK_TARAMA, (".css", ".js", ".html")):
        with io.open(yol, encoding="utf-8") as f:
            metin = f.read()
        for y in YASAK:
            assert y.lower() not in metin.lower(), "%s içinde yasak: %s" % (yol, y)


def test_fener_dokunmatik():
    assert ".lamba{display:none}" in sade(blok(oku("ortak/tuval.css"), "@media (hover:none)")), \
        "hover:none içinde .lamba gizlenmiyor"
    assert "'mouse'" in oku("ortak/fener.js"), "pointerType 'mouse' denetimi yok"


def test_hareket_azaltma():
    b = sade(blok(oku("ortak/tuval.css"), "@media (prefers-reduced-motion:reduce)"))
    assert ".belir{" in b and "opacity:1" in b, "azaltılmış harekette .belir görünür değil"
    assert "html{scroll-behavior:auto}" in b, "azaltılmış harekette yumuşak kaydırma kapanmıyor"
    f = oku("ortak/fener.js")
    assert "documentElement.addEventListener('pointerleave'" in f, "fener pointerleave documentElement'e bağlı değil"
    assert "requestAnimationFrame" in f, "fener pointermove rAF ile kısılmalı"


def test_belir_js_isaretine_bagli():
    css = sade(oku("ortak/tuval.css"))
    # koşulsuz .belir{ ... opacity:0 kuralı olmamalı (yalnız .js altında gizlenir)
    for m in re.finditer(r"(^|[^.\w-])\.belir\{([^}]*)\}", css):
        assert "opacity:0" not in m.group(2), "koşulsuz .belir kuralı opacity:0 içeriyor"
    assert ".js.belir{opacity:0" in css, ".js .belir gizleme kuralı yok"
    assert "classname" in sade(oku("ortak/fener.js")) and "js'" in oku("ortak/fener.js"), \
        "fener.js documentElement'e js sınıfı eklemiyor"


def test_es5():
    for yol in dosyalar(["ortak", "ana"], (".js",)):
        with io.open(yol, encoding="utf-8") as f:
            metin = f.read()
        for y in ES5_YASAK:
            assert y not in metin, "%s içinde ES5 dışı: %r" % (yol, y)


DIS_BAGLANTILAR = [
    "https://youtube.com/@lydaai", "https://discord.gg/lyda",
    "https://instagram.com/lyda.ai", "https://x.com/Lyda_AI",
    "https://huggingface.co/LydaAI", "https://huggingface.co/LydaAI/workflows",
    "https://youtube.com/playlist?list=OYNATMA_LISTESI_ID",
]


def test_dis_baglantilar_korundu():
    h = oku("index.html")
    for b in DIS_BAGLANTILAR:
        assert b in h or b.replace("https://youtube.com", "https://www.youtube.com") in h, "dış bağlantı yok: " + b
    for m in re.finditer(r"<a\b[^>]*href=\"http[^>]*>", h):
        assert 'target="_blank"' in m.group(0) and 'rel="noopener"' in m.group(0), \
            "dış bağlantıda target/rel eksik: " + m.group(0)[:80]


def test_ic_baglantilar():
    h = oku("index.html")
    for b in ["/sozluk/", "/rehber/", "/araclar/hatalar/", "/araclar/model-adi/", "/araclar/cozunurluk/"]:
        assert b in h, "iç bağlantı yok: " + b


def test_bolumler():
    h = oku("index.html")
    for i in ["kahraman", "ogren", "videolar", "prompter", "topluluk"]:
        assert h.count('id="%s"' % i) == 1, "bölüm kimliği tek değil: " + i
    seviyeler = [int(x) for x in re.findall(r"<h([1-6])\b", h)]
    assert seviyeler.count(1) == 1, "h1 tek olmalı"
    assert seviyeler[0] == 1 and 4 not in seviyeler and 5 not in seviyeler and 6 not in seviyeler, "başlık sırası bozuk"
    assert seviyeler[1] == 2, "h1'den sonra doğrudan h3"
    onceki = 1
    for s in seviyeler:
        assert s <= onceki + 1, "başlık seviyesi atlıyor"
        onceki = s


def test_uydurma_yok():
    h = oku("index.html")
    for y in ["18:24", "12:08", "2 gün önce", "Lyda Atölye"]:
        assert y not in h, "uydurma içerik: " + y
    v = videolar()
    m = re.search(r'id="h-sayi"><b>(\d+)</b>', h)
    assert m and int(m.group(1)) == len(v), "'N bölüm yayında' sayısı VIDEOLAR uzunluğuyla uyuşmuyor"
    enbuyuk = max(b for _, b, _ in v)
    for k in re.findall(r"Bölüm (\d+) yayında", h):
        assert int(k) <= enbuyuk, "veride olmayan bölüm yayında görünüyor: " + k


def test_kahraman_yedegi_veriyle_tutarli():
    h = oku("index.html")
    kimlik, bolum, kisa = videolar()[0]
    assert ("Bölüm %d yayında: %s" % (bolum, kisa)) in h, "hero rozeti son videoyla uyuşmuyor"
    assert re.search(r'id="h-cta" href="https://www\.youtube\.com/watch\?v=%s"' % kimlik, h), "hero CTA son videoya gitmiyor"
    d = h[h.index('id="d-video"'):h.index('id="d-prompter"')]
    assert 'v=' + kimlik in d and ("Bölüm %d" % bolum) in d, "#d-video yedeği son videoyla uyuşmuyor"
    t = oku("ana/tuval.js")
    for k in ["h-etiket", "h-cta", "h-sayi", "VIDEOLAR.length", "Kanala git", "https://www.youtube.com/@lydaai"]:
        assert k in t, "tuval.js içinde yok: " + k


def test_prompter_yakinda():
    h = oku("index.html")
    assert "yakında Lyda Prompter" in h, "hero cümlesinde 'yakında Lyda Prompter' yok"
    v = h[h.index('class="vitrin'):h.index('id="topluluk"')]
    assert re.search(r'class="yakinda">Yakında<', v), "vitrinde görünür 'Yakında' rozeti yok"


def test_tuval_isaretleme():
    h = oku("index.html")
    for i in ["d-video", "d-prompter", "d-gorsel", "d-topluluk"]:
        assert 'id="%s"' % i in h, "düğüm yok: " + i
    for p in ["video-o", "prompter-i", "prompter-o", "gorsel-i", "topluluk-i"]:
        assert 'data-port="%s"' % p in h, "port yok: " + p
    assert len(videolar()) >= 1, "VIDEOLAR boş"
    assert "LydaTuval" in oku("ana/tuval.js"), "LydaTuval açılmıyor"


def test_prompter_js_siz_dolu():
    v = oku("ortak/veriler.js")
    o = v[v.index("ORNEKLER"):]
    fikir = re.search(r"fikir:'((?:[^'\\]|\\.)*)'", o).group(1).replace("\\'", "'")
    prompt = re.search(r"prompt:'((?:[^'\\]|\\.)*)'", o).group(1).replace("\\'", "'")
    h = oku("index.html")
    assert '<span id="p-yazi">%s</span>' % fikir in h, "JS'siz FİKRİN kutusu ORNEKLER[0] ile dolu değil"
    assert '<div class="cikti" id="p-cikti">%s</div>' % prompt in h, "JS'siz PROMPT kutusu ORNEKLER[0] ile dolu değil"
    assert "tuval.querySelectorAll('.calisiyor, .aktif')" in oku("ana/dongu.js"), "temizle() tuvalle sınırlı değil"


def test_ornek_etiketi():
    h = oku("index.html")
    m = re.search(r'id="d-prompter".*?</div>', h, re.S)
    assert m and "örnek" in m.group(0), "Prompter düğüm başlığında 'örnek' yok"
    assert "örnek" in h[h.index('id="prompter"'):], "vitrin sohbetinde 'örnek' yok"


def test_dugum_mutlak_js_altinda():
    css = sade(oku("ana/ana.css"))
    assert ".dugum{position:relative" in css, "varsayılan .dugum düzeni mutlak olmamalı"
    assert ".js.dugum{position:absolute}" in css, "mutlak konum .js altında olmalı"
    for m in re.finditer(r"(^|[^.\w-])\.dugum\{[^}]*position:absolute", css):
        raise AssertionError("koşulsuz .dugum{position:absolute}")
    assert ".kablo-taban.soluk{opacity:.25}" in css, "soluk kablo opaklığı yok"


def test_dongu_kurallari():
    d = oku("ana/dongu.js")
    for k in ["visibilitychange", "IntersectionObserver", "prefers-reduced-motion", ".animate(", "LydaDongu"]:
        assert k in d, "dongu.js içinde yok: " + k
    assert "setInterval" not in d, "dongu.js setInterval kullanıyor"
    assert "ORNEKLER[0]" in d and "20/20 · bitti" in d, "azaltılmış hareket son hâli yok"
    assert "/ana/dongu.js" in oku("index.html"), "index.html dongu.js'i yüklemiyor"


def test_gorsel_js_altinda_gizli():
    css = sade(oku("ana/ana.css"))
    for m in re.finditer(r"(^|[^.\w-])\.cerceveimg\{([^}]*)\}", css):
        assert "opacity:0" not in m.group(2) and "blur(" not in m.group(2), "koşulsuz .cerceve img gizliyor"
    assert ".js.cerceveimg{" in css and "opacity:0" in css[css.index(".js.cerceveimg{"):][:200], ".js .cerceve img gizleme yok"


def test_ipucu_ve_tutamac_js_altinda():
    css = sade(oku("ana/ana.css"))
    m = re.search(r"(^|\})\.ipucu\{([^}]*)\}", css)
    assert m and "display:none" in m.group(2) and "display:flex" not in m.group(2), ".ipucu taban kuralı display:flex içeriyor"
    assert not re.search(r"(^|\})\.dugum-bas\{[^}]*cursor:grab", css), "koşulsuz cursor:grab"
    assert re.search(r"\.js\.dugum-bas\{[^}]*cursor:grab", css), ".js .dugum-bas cursor:grab yok"


def test_ilerleme_transform():
    css = sade(oku("ana/ana.css"))
    assert "transition:width" not in css, "css width geçişi var"
    assert ".style.width" not in oku("ana/dongu.js"), "dongu.js style.width kullanıyor"
    assert "scalex(0)" in css, ".ilerleme div scaleX(0) değil"


def test_video_yedek():
    h = oku("index.html")
    m = re.search(r'id="video-izgara"[^>]*>(.*?)</noscript>', h, re.S)
    assert m and "<noscript>" in m.group(1), "#video-izgara içinde noscript yok"
    assert re.search(r'<a\b[^>]*href="https://(www\.)?youtube\.com/@lydaai"[^>]*target="_blank"[^>]*rel="noopener"', m.group(1)), "noscript kanal bağlantısı yok"
    assert "/ortak/videolar.js" in h and h.index("/ortak/veriler.js") < h.index("/ortak/videolar.js"), "videolar.js veriler.js'ten sonra yüklenmeli"
    yol = h[h.index('class="yol'):h.index('class="araclar')]
    duraklar = re.findall(r'<(?:a|div)\b[^>]*class="durak[^"]*"[^>]*>.*?</(?:a|div)>\s*(?=<(?:a|div)\b[^>]*class="durak|\s*</div>)', yol, re.S)
    assert len(duraklar) == 7, "7 durak olmalı: %d" % len(duraklar)
    beklenen = [("Kurulum", "▶ BÖLÜM 1"), ("Arayüz ve node mantığı", "YAKINDA"), ("Model seçimi ve kurulumu", "YAKINDA"),
                ("LoRA kullanmak", "YAKINDA"), ("Sıfırdan workflow", "▶ BÖLÜM 2"),
                ("Kaydetmek ve paylaşmak", "YAKINDA"), ("KSampler ayarları", "▶ BÖLÜM 2")]
    kimlikler = dict((str(b), k) for k, b, _ in videolar())
    r = oku("rehber/index.html")
    rehber = [re.sub(r"<[^>]+>.*?</[^>]+>|<[^>]+>", "", x).strip() for x in re.findall(r"<h2>(.*?)</h2>", r, re.S)]
    assert len(rehber) == 7, "rehberde 7 h2 olmalı"
    for d, (ad, rozet), rh in zip(duraklar, beklenen, rehber):
        assert re.search(r"<h3>%s</h3>" % re.escape(ad), d), "durak adı: " + ad
        assert ad == rh, "rehber başlığıyla uyuşmuyor: %s / %s" % (ad, rh)
        assert re.search(r'class="rozet">%s<' % re.escape(rozet), d), "rozet: %s %s" % (ad, rozet)
        if rozet == "YAKINDA":
            assert "<a " not in d and "href" not in d, "yakında durak bağlantılı: " + ad
        else:
            n = rozet[-1]
            assert d.lstrip().startswith("<a "), "hazır durak bağlantı değil: " + ad
            assert 'href="https://www.youtube.com/watch?v=%s"' % kimlikler[n] in d, "durak videosu yanlış: " + ad
            assert 'target="_blank"' in d and 'rel="noopener"' in d, "durak dış bağlantı nitelikleri: " + ad


def test_ortak_veri():
    v = oku("ortak/veriler.js")
    assert "var VIDEOLAR" in v and "var REHBER" in v
    assert not os.path.exists(os.path.join(KOK, "ana/veriler.js"))
    assert v.count("durum:'hazir'") + v.count("durum:'yakinda'") == v.count("baslik:") - len(videolar())


def test_videolar_js():
    j = oku("ortak/videolar.js")
    for k in ["kanal-kapi", "son-video", "video-izgara", "textContent", "onerror"]:
        assert k in j, "videolar.js: " + k
    assert "innerHTML" not in j
    assert not os.path.exists(os.path.join(KOK, "ana/videolar.js"))


def test_videolar_bos_dizi():
    j = oku("ortak/videolar.js")
    assert "İlk bölüm hazırlanıyor." in j and ".length" in j and "hidden" in j


def test_kapak_hata_yedegi():
    j = oku("ortak/videolar.js")
    assert "onerror" in j and "kirik" in j


def test_topluluk_erisilebilir_ad():
    h = oku("index.html")
    for ad in ["Instagram: Üretimler", "X: Duyurular", "YouTube: @LydaAI"]:
        assert 'aria-label="%s"' % ad in h, "toplulukta erişilebilir ad yok: " + ad


def test_omurga():
    j = oku("ana/omurga.js")
    assert "passive:true" in sade(j), "omurga.js scroll dinleyicisi passive değil"
    assert "offsetTop" in j, "omurga.js offsetTop kullanmıyor"
    assert "getBoundingClientRect" not in j, "omurga.js getBoundingClientRect kullanıyor"
    assert "setInterval" not in j and "requestAnimationFrame" in j, "omurga.js rAF ile kısılmalı"
    assert "calisti" in j and "fonts.ready" in j, "omurga.js calisti / fonts.ready"
    css = sade(oku("ana/ana.css"))
    assert re.search(r'\.numara::after\{content:"[^"]*bekliyor', css), ".numara::after bekliyor değil"
    assert re.search(r'\.numara\.calisti::after\{content:"[^"]*✓çalıştı', css), ".numara.calisti::after ✓ çalıştı değil"
    assert re.search(r'\.numara::after\{content:"[^"]*"/""', css), "durum metni erişilebilir adın dışında değil"
    assert "@media(max-width:1080px){.omurga{display:none}}" in css, "omurga dar ekranda gizlenmiyor"
    assert "transform:scaley(0)" in css and "transform-origin:top" in css, "dolu kablo scaleY değil"
    m = blok(oku("ana/ana.css"), "@media (min-width:1081px)")
    assert ".js .numara::after" in m, "durum metni .js ve geniş ekranla sınırlı değil"


IC_SAYFALAR = ["kanal", "prompter", "rehber", "sozluk", "araclar/cozunurluk", "araclar/model-adi", "araclar/hatalar"]
STIL_KULLANAN = ["araclar/cozunurluk", "araclar/model-adi", "araclar/hatalar", "rehber"]
# Araç sayfalarındaki form/çıktı kimlikleri (Task 7 öncesi dosyalardan çıkarıldı)
IC_KIMLIKLER = {
    "sozluk": ["arama", "bos", "durum", "temizle"],
    "araclar/cozunurluk": ["boy", "detay", "en", "kontrol-sonuc", "kopyala", "model", "model-not",
                           "olcu", "oran-etiket", "oranlar", "tablo-govde", "uyari-alani"],
    "araclar/model-adi": ["dosya", "ornekler", "ozet", "parcalar"],
    "araclar/hatalar": ["arama", "bos", "durum", "etiketler", "temizle"],
}


def test_ic_sayfalar():
    for yol in IC_SAYFALAR:
        h = oku(yol + "/index.html")
        assert h.startswith("<!DOCTYPE html>"), yol + ": DOCTYPE ilk bayt değil"
        assert "/ortak/tuval.css" in h and "/ortak/fener.js" in h, yol + ": ortak dosyalar bağlı değil"
        if yol in STIL_KULLANAN and yol != "rehber":
            assert h.index("/ortak/tuval.css") < h.index("/araclar/stil.css"), yol + ": tuval.css stil.css'ten önce olmalı"
        assert '<div class="lamba" id="lamba"></div>' in h, yol + ": lamba yok"
        assert '<header class="gez">' in h and '<footer class="altbilgi">' in h, yol + ": gezinti/altbilgi yok"
        for y in ["Nunito", "cdnjs", "fa-solid", "fa-brands", "font-awesome"]:
            assert y not in h, "%s: yasak: %s" % (yol, y)
        assert "Bricolage" in h and "Manrope" in h, yol + ": yeni font bağlantısı yok"
        assert h.count("<h1") == 1, yol + ": h1 tek olmalı"
    assert oku("sozluk/index.html").count('class="terim') == 45, "sözlük terim sayısı 45 değil"
    for yol, idler in IC_KIMLIKLER.items():
        h = oku(yol + "/index.html")
        for i in idler:
            assert 'id="%s"' % i in h, "%s: kimlik kayboldu: %s" % (yol, i)
    s = oku("araclar/stil.css")
    for eski in ["--zemin-panel", "--metin-ikincil", "--metin-soluk", "--uzerinde-kirmizi", "--odak"]:
        assert eski not in s and eski not in oku("sozluk/index.html"), "eski jeton adı: " + eski
    assert ":root" not in s, "araclar/stil.css içinde :root kalmış"


def test_rehber_yol():
    r = oku("rehber/index.html")
    assert r.count('class="durak') == 7, "rehberde 7 durak olmalı"
    for k, b, _ in videolar():
        assert k in r, "rehberde video yok: bölüm %d" % b
    assert "rozet" in r and "▶ BÖLÜM 1" in r and "YAKINDA" in r, "rehber rozetleri yok"


def test_altbilgi_ortak():
    t = oku("ortak/tuval.css")
    assert ".alt-satir" in t, ".alt-satir ortak CSS'te olmalı"
    assert ".alt-satir" not in oku("ana/ana.css"), ".alt-satir ana.css'te kalmış"


SAYFALAR = ["index.html", "kanal/index.html", "prompter/index.html", "rehber/index.html",
            "sozluk/index.html", "araclar/cozunurluk/index.html",
            "araclar/model-adi/index.html", "araclar/hatalar/index.html"]


def test_gezinti_her_sayfada_ayni():
    parcalar = set()
    for y in SAYFALAR:
        h = oku(y)
        bas = h.index('<header class="gez">'); son = h.index("</header>", bas)
        parcalar.add(re.sub(r'\s*aria-current="page"', "", h[bas:son]))
        assert '<a class="atla" href="#icerik">' in h and 'id="icerik"' in h, y
        for b in ['href="/kanal/"', 'href="/rehber/"', 'href="/prompter/"', "yakında"]:
            assert b in h[bas:son], y + ": " + b
        assert "/#ogren" not in h and "/#videolar" not in h, y + ": eski çapa"
    assert len(parcalar) == 1, "gezinti sayfalar arasında farklı"


def test_gezinti_dar_ekran():
    t = oku("ortak/tuval.css")
    assert ".gez nav{display:none}" not in t.replace(" ", "")
    assert "@media (max-width:640px)" in t and ".atla" in t
    assert "min-height:44px" in t.replace(" ", "")


def test_aria_current():
    for y, bag in [("kanal/index.html", "/kanal/"), ("prompter/index.html", "/prompter/"), ("rehber/index.html", "/rehber/")]:
        assert re.search(r'href="%s"[^>]*aria-current="page"|aria-current="page"[^>]*href="%s"' % (bag, bag), oku(y)), y


def test_prompter_sayfasi_durust():
    h = oku("prompter/index.html")
    assert "Yakında" in h
    for yasak in ["<input", "<textarea", "<form", "örnek", "ORNEKLER"]:
        assert yasak not in h, "prompter: " + yasak


def test_kanal_sayfasi():
    h = oku("kanal/index.html")
    for k in ['id="son-video"', 'id="video-izgara"', "@lydaai/videos", "discord.gg/lyda", "instagram.com/lyda.ai", "x.com/Lyda_AI", "/ortak/videolar.js"]:
        assert k in h, "kanal: " + k
    assert "/gorseller/" not in h, "kanal: avatar/yüz kalmış"
    assert videolar()[0][0] in h, "kanal: statik yedek son videoyla tutarsız"


def main():
    basarisiz = []
    for ad in sorted(k for k in globals() if k.startswith("test_")):
        try:
            globals()[ad]()
            print("ok   " + ad)
        except Exception as e:
            basarisiz.append(ad)
            print("FAIL %s: %s" % (ad, e))
    if basarisiz:
        print("Başarısız: " + ", ".join(basarisiz))
        return 1
    print("TAMAM")
    return 0


if __name__ == "__main__":
    sys.exit(main())
