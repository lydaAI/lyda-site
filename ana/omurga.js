/* Omurga: kaydırdıkça dolan kablo ve bölüm durumları (bekliyor / çalıştı).
   Konum offsetTop zinciriyle hesaplanır; .belir öğeleri dönüşümlü olduğundan
   ekran dikdörtgeni ölçümü yanlış konum verir. */
(function () {
  var omurga = document.getElementById('omurga');
  var bloklar = document.querySelectorAll('section.blok');
  if (!omurga || !bloklar.length) return;

  var dolu = document.createElement('div');
  dolu.className = 'dolu';
  var uc = document.createElement('div');
  uc.className = 'uc';
  omurga.appendChild(dolu);
  omurga.appendChild(uc);

  var isaretler = [];
  var azaltma = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var bekleyen = false;
  var omurgaUst = 0;
  var omurgaBoy = 0;

  function belgeY(el) {
    var y = 0;
    while (el) { y += el.offsetTop; el = el.offsetParent; }
    return y;
  }

  function omurgaKur() {
    var i, n, y;
    for (i = 0; i < isaretler.length; i++) omurga.removeChild(isaretler[i].el);
    isaretler = [];
    if (getComputedStyle(omurga).display === 'none') return;

    var ilk = bloklar[0].querySelector('.numara');
    var son = bloklar[bloklar.length - 1];
    var kok = belgeY(omurga.offsetParent);
    var bas = (ilk ? belgeY(ilk) + ilk.offsetHeight / 2 : belgeY(bloklar[0])) - 9;
    var bit = belgeY(son) + son.offsetHeight - 120;
    omurga.style.top = (bas - kok) + 'px';
    omurga.style.height = Math.max(0, bit - bas) + 'px';
    omurgaUst = bas;
    omurgaBoy = Math.max(0, bit - bas);

    for (i = 0; i < bloklar.length; i++) {
      n = bloklar[i].querySelector('.numara');
      if (!n) continue;
      y = belgeY(n) + n.offsetHeight / 2 - omurgaUst;
      var el = document.createElement('div');
      el.className = 'isaret';
      el.style.top = (y - 9) + 'px';
      omurga.appendChild(el);
      isaretler.push({ el: el, y: y, n: n });
    }
    omurgaGuncelle();
  }

  function omurgaGuncelle() {
    bekleyen = false;
    var d = azaltma ? omurgaBoy : Math.max(0, Math.min(omurgaBoy, window.pageYOffset + window.innerHeight * 0.55 - omurgaUst));
    var oran = omurgaBoy ? d / omurgaBoy : 0;
    dolu.style.transform = 'scaleY(' + oran + ')';
    uc.style.transform = 'translateY(' + d + 'px)';
    for (var i = 0; i < isaretler.length; i++) {
      var acik = azaltma || d >= isaretler[i].y;
      isaretler[i].el.classList.toggle('calisti', acik);
      isaretler[i].n.classList.toggle('calisti', acik);
    }
  }

  function kareIste() {
    if (bekleyen) return;
    bekleyen = true;
    requestAnimationFrame(omurgaGuncelle);
  }

  var yenidenBekleyen = false;
  function yenidenKur() {
    if (yenidenBekleyen) return;
    yenidenBekleyen = true;
    requestAnimationFrame(function () { yenidenBekleyen = false; omurgaKur(); });
  }

  if (!azaltma) window.addEventListener('scroll', kareIste, { passive: true });
  window.addEventListener('resize', yenidenKur);
  window.addEventListener('load', omurgaKur);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(omurgaKur);
  omurgaKur();
})();
