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
YASAK_TARAMA = ["ortak", "ana"]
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


def test_belir_js_isaretine_bagli():
    css = sade(oku("ortak/tuval.css"))
    # koşulsuz .belir{ ... opacity:0 kuralı olmamalı (yalnız .js altında gizlenir)
    for m in re.finditer(r"(^|[^.\w-])\.belir\{([^}]*)\}", css):
        assert "opacity:0" not in m.group(2), "koşulsuz .belir kuralı opacity:0 içeriyor"
    assert ".js.belir{opacity:0" in css, ".js .belir gizleme kuralı yok"
    assert "classname" in sade(oku("ortak/fener.js")) and "'js'" in oku("ortak/fener.js"), \
        "fener.js documentElement'e js sınıfı eklemiyor"


def test_es5():
    for yol in dosyalar(["ortak", "ana"], (".js",)):
        with io.open(yol, encoding="utf-8") as f:
            metin = f.read()
        for y in ES5_YASAK:
            assert y not in metin, "%s içinde ES5 dışı: %r" % (yol, y)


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
