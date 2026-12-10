/* Giriş tuvali: düğüm yerleşimi, kablo çizimi, sürükleme. Döngü: dongu.js */
var LydaTuval = (function(){
  var kok = document.documentElement;
  if((' ' + kok.className + ' ').indexOf(' js ') < 0) kok.className = (kok.className + ' js').replace(/^\s+/, '');
  var tuval = document.getElementById('tuval');
  if(!tuval) return {ciz:function(){}, kablo:function(){return null;}};
  var svg = tuval.querySelector('svg.kablolar');
  var NS = 'http://www.w3.org/2000/svg';
  var KANAL = 'https://www.youtube.com/@lydaai';
  var tasindi = {};

  var baglar = [
    {a:'video-o', b:'prompter-i', renk:'#FF5A4E'},
    {a:'prompter-o', b:'gorsel-i', renk:'#FFC857'},
    {a:'video-o', b:'topluluk-i', renk:'#F3F1EE', soluk:true}
  ];
  for(var i = 0; i < baglar.length; i++){
    var k = baglar[i];
    k.taban = document.createElementNS(NS, 'path');
    k.taban.setAttribute('class', 'kablo-taban');
    k.taban.setAttribute('stroke', k.renk);
    if(k.soluk){
      k.taban.setAttribute('class', 'kablo-taban soluk');
      k.taban.setAttribute('stroke-dasharray', '2 8');
    }
    k.akis = document.createElementNS(NS, 'path');
    k.akis.setAttribute('class', 'kablo-akis');
    svg.appendChild(k.taban);
    svg.appendChild(k.akis);
  }

  function dugumlar(){
    return tuval.querySelectorAll('.dugum');
  }
  function yigin(){
    var d = document.getElementById('d-video');
    return !!d && window.getComputedStyle(d).position !== 'absolute';
  }
  function portXY(ad){
    var p = tuval.querySelector('[data-port="' + ad + '"]');
    if(!p) return null;
    var pr = p.getBoundingClientRect(), tr = tuval.getBoundingClientRect();
    return {x: pr.left - tr.left + pr.width / 2, y: pr.top - tr.top + pr.height / 2};
  }

  function ciz(){
    if(yigin()) return;
    for(var i = 0; i < baglar.length; i++){
      var k = baglar[i], a = portXY(k.a), b = portXY(k.b);
      if(!a || !b) continue;
      var dx = Math.max(60, Math.abs(b.x - a.x) * 0.5);
      var d = 'M' + a.x + ' ' + a.y + ' C' + (a.x + dx) + ' ' + a.y + ' ' +
              (b.x - dx) + ' ' + b.y + ' ' + b.x + ' ' + b.y;
      k.taban.setAttribute('d', d);
      k.akis.setAttribute('d', d);
    }
  }

  function yerlestir(){
    var ds = dugumlar(), i, d;
    if(yigin()){
      for(i = 0; i < ds.length; i++){ ds[i].style.left = ''; ds[i].style.top = ''; }
      return;
    }
    var W = tuval.clientWidth, H = tuval.clientHeight;
    for(i = 0; i < ds.length; i++){
      d = ds[i];
      var en = W - d.offsetWidth - 4;
      if(tasindi[d.id]){
        d.style.left = Math.max(0, Math.min(d.offsetLeft, en)) + 'px';
        continue;
      }
      var x = parseFloat(d.getAttribute('data-x')) * W;
      var y = parseFloat(d.getAttribute('data-y')) * H;
      d.style.left = Math.max(0, Math.min(x, en)) + 'px';
      d.style.top = Math.max(0, y) + 'px';
    }
    ciz();
  }

  /* Kahraman alanı: rozet, CTA ve sayaç VIDEOLAR'dan; boşsa kanala yönlendir */
  function kahramanDoldur(){
    if(typeof VIDEOLAR === 'undefined') return;
    var etiket = document.getElementById('h-etiket');
    var yazi = document.getElementById('h-etiket-yazi');
    var cta = document.getElementById('h-cta');
    var sayi = document.getElementById('h-sayi');
    var v = VIDEOLAR[0];
    if(!v){
      if(etiket) etiket.style.display = 'none';
      if(sayi) sayi.style.display = 'none';
      if(cta){ cta.href = KANAL; cta.textContent = 'Kanala git \u25B6'; }
      return;
    }
    if(etiket) etiket.style.display = '';
    if(sayi) sayi.style.display = '';
    if(yazi) yazi.textContent = 'Bölüm ' + v.bolum + ' yayında: ' + v.kisa;
    if(cta){ cta.href = 'https://www.youtube.com/watch?v=' + v.kimlik; cta.textContent = 'Son videoyu izle \u25B6'; }
    if(sayi){ var b = sayi.querySelector('b'); if(b) b.textContent = VIDEOLAR.length; }
  }

  /* Son Video düğümünü VIDEOLAR'dan tazele; boşsa Kanal düğümü yap */
  function videoDoldur(){
    var d = document.getElementById('d-video');
    if(!d || typeof VIDEOLAR === 'undefined') return;
    var v = VIDEOLAR[0], bas = d.querySelector('.dugum-bas');
    if(!v){
      if(!d.querySelector('.video-bag')) return;
      d.querySelector('.video-bag').outerHTML =
        '<div class="kanal-icerik"><div class="video-baslik">Lyda AI</div>' +
        '<a class="dugme kirmizi" href="' + KANAL + '" target="_blank" rel="noopener">Abone ol</a></div>';
      bas.firstChild.nextSibling.nodeValue = 'Kanal';
      return;
    }
    var bag = d.querySelector('.video-bag');
    bag.href = 'https://www.youtube.com/watch?v=' + v.kimlik;
    var img = bag.querySelector('img');
    img.src = 'https://i.ytimg.com/vi/' + v.kimlik + '/maxresdefault.jpg';
    img.alt = v.baslik;
    bag.querySelector('.video-baslik').textContent = v.kisa;
    var alt = bag.querySelectorAll('.video-alt span');
    alt[0].textContent = 'Bölüm ' + v.bolum + ' · ' + v.sure;
    alt[1].textContent = v.tarih;
  }

  /* Sürükleme: yalnız geniş ekran + hassas işaretçi */
  function surukle(d){
    var bas = d.querySelector('.dugum-bas');
    var sx, sy, ox, oy;
    function hareket(e){
      var W = tuval.clientWidth, H = tuval.clientHeight;
      var x = ox + e.clientX - sx, y = oy + e.clientY - sy;
      d.style.left = Math.max(0, Math.min(x, W - d.offsetWidth)) + 'px';
      d.style.top = Math.max(0, Math.min(y, H - d.offsetHeight)) + 'px';
      ciz();
    }
    function birak(e){
      bas.removeEventListener('pointermove', hareket);
      bas.removeEventListener('pointerup', birak);
      bas.removeEventListener('pointercancel', birak);
      if(bas.releasePointerCapture){
        try{ bas.releasePointerCapture(e.pointerId); }catch(x){}
      }
    }
    bas.addEventListener('pointerdown', function(e){
      if(e.button > 0) return;
      bas.setPointerCapture(e.pointerId);
      sx = e.clientX; sy = e.clientY; ox = d.offsetLeft; oy = d.offsetTop;
      d.style.zIndex = ++z;
      tasindi[d.id] = true;
      bas.addEventListener('pointermove', hareket);
      bas.addEventListener('pointerup', birak);
      bas.addEventListener('pointercancel', birak);
    });
  }
  var z = 10;
  if(window.matchMedia && matchMedia('(min-width:1080px) and (pointer:fine)').matches){
    var ds = dugumlar();
    for(var j = 0; j < ds.length; j++) surukle(ds[j]);
  }

  videoDoldur();
  kahramanDoldur();
  window.addEventListener('resize', yerlestir);
  if(document.fonts && document.fonts.ready) document.fonts.ready.then(yerlestir);
  var resimler = tuval.querySelectorAll('img');
  for(var r = 0; r < resimler.length; r++) resimler[r].addEventListener('load', ciz);
  yerlestir();

  return {
    ciz: ciz,
    tazele: function(){ videoDoldur(); kahramanDoldur(); },
    kablo: function(i){ return baglar[i] ? {taban: baglar[i].taban, akis: baglar[i].akis} : null; }
  };
})();
