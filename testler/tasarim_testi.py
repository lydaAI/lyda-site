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
YASAK_TARAMA = ["ortak", "index.html", "kanal/index.html", "prompter/index.html",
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


def rehber_kayitlari():
    """ortak/veriler.js içindeki REHBER kayıtları."""
    v = oku("ortak/veriler.js")
    v = v[v.index("var REHBER"):]
    kalip = r"baslik:'((?:[^'\\]|\\.)*)',\s*kisa:'((?:[^'\\]|\\.)*)',\s*bag:'([^']*)',\s*durum:'(\w+)'"
    return [{"baslik": b.replace("\\'", "'"), "kisa": k.replace("\\'", "'"), "bag": g, "durum": d}
            for b, k, g, d in re.findall(kalip, v)]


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
    for yol in dosyalar(["ortak"], (".js",)):
        with io.open(yol, encoding="utf-8") as f:
            metin = f.read()
        for y in ES5_YASAK:
            assert y not in metin, "%s içinde ES5 dışı: %r" % (yol, y)


DIS_BAGLANTILAR = [
    "https://youtube.com/@lydaai", "https://discord.gg/lyda",
    "https://instagram.com/lyda.ai", "https://x.com/Lyda_AI",
    "https://www.youtube.com/@lydaai/videos",
    "https://huggingface.co/LydaAI", "https://huggingface.co/LydaAI/workflows",
]
ALTBILGI_BAGLANTILARI = ['href="https://huggingface.co/LydaAI"', 'href="https://huggingface.co/LydaAI/workflows"',
                         'href="mailto:lyda@lyda.info"']


def altbilgi(yol):
    h = oku(yol)
    bas = h.index('<footer class="altbilgi">')
    return h[bas:h.index("</footer>", bas)]


def test_dis_baglantilar_korundu():
    site = "".join(oku(y) for y in SAYFALAR)
    for b in DIS_BAGLANTILAR:
        assert b in site or b.replace("https://youtube.com", "https://www.youtube.com") in site, "dış bağlantı yok: " + b
    for y in SAYFALAR:
        for m in re.finditer(r"<a\b[^>]*href=\"http[^>]*>", oku(y)):
            assert 'target="_blank"' in m.group(0) and 'rel="noopener"' in m.group(0), \
                "%s: dış bağlantıda target/rel eksik: %s" % (y, m.group(0)[:80])
    a = altbilgi("index.html")
    for b in ALTBILGI_BAGLANTILARI:
        assert b in a, "altbilgide yok: " + b
    assert a.count('<span aria-hidden="true">↗</span>') == 2, "altbilgi okları aria-hidden değil"
    farkli = [y for y in SAYFALAR if altbilgi(y) != a]
    assert not farkli, "altbilgi sayfalar arasında farklı: " + ", ".join(farkli)


def test_ic_baglantilar():
    h = oku("index.html")
    for b in ["/sozluk/", "/rehber/", "/araclar/hatalar/", "/araclar/model-adi/", "/araclar/cozunurluk/"]:
        assert b in h, "iç bağlantı yok: " + b


def test_uydurma_yok():
    h = oku("index.html")
    for y in ["18:24", "12:08", "2 gün önce", "Lyda Atölye"]:
        assert y not in h, "uydurma içerik: " + y
    v = videolar()
    enbuyuk = max(b for _, b, _ in v)
    for k in re.findall(r"Bölüm (\d+) yayında", h):
        assert int(k) <= enbuyuk, "veride olmayan bölüm yayında görünüyor: " + k


def test_video_yedek():
    for y in ["index.html", "kanal/index.html"]:
        h = oku(y)
        assert h.index("/ortak/fener.js") < h.index("/ortak/veriler.js") < h.index("/ortak/videolar.js"), \
            y + ": betik sırası fener → veriler → videolar olmalı"
        assert '<script src="/ortak/fener.js" defer></script>' in h, y + ": fener.js defer değil"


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


IC_SAYFALAR = ["kanal", "prompter", "rehber", "sozluk", "araclar/cozunurluk", "araclar/model-adi", "araclar/hatalar"]
STIL_KULLANAN = ["araclar/cozunurluk", "araclar/model-adi", "araclar/hatalar"]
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
        if yol in STIL_KULLANAN:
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


def test_rehber_cerceve():
    r = oku("rehber/index.html")
    assert 'class="durak' not in r and "DURAK" not in r
    assert 'id="rehber-liste"' in r
    for b in ["/sozluk/", "/araclar/cozunurluk/", "/araclar/model-adi/", "/araclar/hatalar/"]:
        assert 'href="%s"' % b in r, "rehber: kaynak yok " + b
    for k, b, _ in videolar():
        assert k in r, "rehber: statik yedekte video yok %d" % b
    t = oku("ortak/tuval.css")
    assert ".durak" not in t and ".yol{" not in t.replace(" ", "")
    assert "/araclar/stil.css" not in r and "/ortak/sayfa.css" in r
    assert h_sira(r, ["/ortak/fener.js", "/ortak/veriler.js", "/ortak/rehber.js"]), "rehber: betik sırası"
    assert '<script src="/ortak/fener.js" defer></script>' in r


def h_sira(h, parcalar):
    yer = [h.index(p) for p in parcalar]
    return yer == sorted(yer)


def test_rehber_js():
    j = oku("ortak/rehber.js")
    assert "REHBER" in j and "rehber-liste" in j and "Rehber hazırlanıyor." in j
    assert "innerHTML" not in j and "textContent" in j

def test_altbilgi_ortak():
    t = oku("ortak/tuval.css")
    assert ".alt-satir" in t, ".alt-satir ortak CSS'te olmalı"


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


def test_karsilama():
    h = oku("index.html")
    assert h.count("<h1") == 1, "karşılama: tam bir h1 olmalı"
    assert not os.path.exists(os.path.join(KOK, "ana"))
    for k in ['id="kanal-kapi"', 'href="/kanal/"', 'href="/prompter/"', 'href="/rehber/"', "Yakında"]:
        assert k in h, "karşılama: " + k
    assert h.count('class="kapi ') == 3
    for yasak in ["/ana/", "tuval.js", "dongu.js", "omurga.js", "ORNEKLER", "/gorseller/", "20/20", "<input", "numara"]:
        assert yasak not in h, "karşılama: " + yasak
    assert "ORNEKLER" not in oku("ortak/veriler.js")


def test_js_siz_yedek():
    h = oku("index.html")
    k, b, _ = videolar()[0]
    bas = h.index('id="kanal-kapi"')
    assert k in h[bas:bas + 1500], "karşılama: statik kapak son videoyla tutarsız"
    r = oku("rehber/index.html")
    liste = r[r.index('id="rehber-liste"'):]
    kayitlar = rehber_kayitlari()
    assert kayitlar, "veriler.js içinde REHBER kaydı bulunamadı"
    for x in kayitlar:
        assert x["bag"] in liste and x["kisa"] in liste and x["baslik"] in liste, \
            "rehber: statik yedek REHBER ile tutarsız: " + x["bag"]


def test_tek_cip():
    for y in ["sozluk/index.html", "araclar/model-adi/index.html"]:
        h = oku(y)
        assert ".etiket{" not in h.replace(" ", "") and ".ornek{" not in h.replace(" ", ""), y
        assert 'class="secenek' in h or '"secenek"' in h, y
    assert ".secenek{" not in oku("araclar/stil.css").replace(" ", "")
    assert ".secenek" in oku("ortak/sayfa.css")


def test_temizle_font():
    for y in ["sozluk/index.html", "araclar/hatalar/index.html"]:
        h = oku(y).replace(" ", "")
        i = h.find("#temizle{")
        assert i >= 0 and "font:inherit" in h[i:h.index("}", i)], y


def test_hareket_azaltma_gecis():
    for y in ["index.html", "araclar/stil.css", "kanal/index.html", "prompter/index.html"]:
        h = oku(y)
        if "@view-transition" in h:
            i = h.index("@view-transition")
            assert "prefers-reduced-motion:no-preference" in h[max(0, i - 120):i].replace(" ", ""), y


def test_atla_lamba_sirasi():
    for y in SAYFALAR:
        h = oku(y)
        assert h.index('class="atla"') < h.index('class="lamba"') < h.index('<header class="gez">'), y


def test_ok_simgeleri_gizli():
    # Süs oklar ekran okuyucuya okunmasın: çıplak → / ↗ metni olmamalı
    for y in SAYFALAR:
        h = oku(y)
        govde = h[h.index("<body"):]
        govde = re.sub(r"<script.*?</script>", "", govde, flags=re.S)
        govde = re.sub(r'<(b|span)[^>]*aria-hidden="true"[^>]*>[^<]*</\1>', "", govde)
        for ok in ["\u2192", "\u2197"]:
            for m in re.finditer(ok, govde):
                bag = govde[max(0, m.start() - 80):m.start()]
                assert "<pre" in bag or "<code" in bag or "<li" in bag or "<strong" in bag or "<td" in bag, y + ": çıplak ok " + ok


def test_altbilgi_dokunma_hedefi():
    t = oku("ortak/tuval.css").replace(" ", "")
    i = t.index(".alt-satirnava{")
    assert "min-height:44px" in t[i:t.index("}", i)]


def test_model_adi_cipleri_mono():
    h = oku("araclar/model-adi/index.html").replace(" ", "")
    i = h.index("#ornekler.secenek{")
    assert "JetBrainsMono" in h[i:h.index("}", i)]


def test_icerik_odak_alir():
    for y in SAYFALAR:
        assert re.search(r'<main[^>]*id="icerik"[^>]*tabindex="-1"', oku(y)), y
    assert "#icerik:focus{outline:none}" in oku("ortak/tuval.css").replace(" ", "")


def test_kapi_kapagi_bos_alt():
    h = oku("index.html")
    m = re.search(r'class="mini-video">(.*?)</div>', h, re.S)
    assert m and 'alt=""' in m.group(1) and '<span aria-hidden="true">' in m.group(1)
    j = oku("ortak/videolar.js")
    assert "bos ? ''" in j and "kapakResmi(son, false, true)" in j


def test_gorunum_gecisi_tekrarsiz():
    assert "@view-transition" not in oku("index.html")
    assert "@view-transition" in oku("ortak/sayfa.css")


def test_videolar_js_yedekler():
    j = oku("ortak/videolar.js")
    assert "naturalWidth" in j and "hqdefault" in j and "'SECTION'" in j


def test_kullanilmayan_stil_yok():
    c = oku("araclar/stil.css")
    assert ".tek-aralik" not in c and not re.search(r"^\.panel\b", c, re.M)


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
