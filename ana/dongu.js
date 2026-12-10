/* Giriş tuvali çalışma döngüsü: ComfyUI kuyruğu taklidi.
   Video -> Prompter (fikir yazılır, prompt çıkar) -> Görsel (netleşir). Tek zamanlayıcı zinciri. */
var LydaDongu = (function(){
  var tuval = document.getElementById('tuval');
  var bos = {baslat: function(){}, durdur: function(){}};
  if(!tuval || typeof ORNEKLER === 'undefined' || !ORNEKLER.length) return bos;

  var yazi = document.getElementById('p-yazi');
  var cikti = document.getElementById('p-cikti');
  var bar = document.getElementById('p-ilerleme');
  var img = document.getElementById('g-img');
  var adim = document.getElementById('g-adim');
  var dV = document.getElementById('d-video');
  var dP = document.getElementById('d-prompter');
  var dG = document.getElementById('d-gorsel');
  if(!yazi || !cikti || !bar || !img || !adim || !dV || !dP || !dG) return bos;

  var EGRI = 'cubic-bezier(.23,1,.32,1)';
  var zamanlayici = null;
  var kosuyor = false;
  var sira = 0;
  var ornek = ORNEKLER[0];
  var azHareket = !!(window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches);

  function bekle(ms, fn){ zamanlayici = setTimeout(fn, ms); }
  function calis(d, ac){
    if(ac) d.classList.add('calisiyor'); else d.classList.remove('calisiyor');
  }
  function akis(i, ac){
    var k = window.LydaTuval && LydaTuval.kablo(i);
    if(!k || !k.akis) return;
    if(ac) k.akis.classList.add('aktif'); else k.akis.classList.remove('aktif');
  }
  function animasyonlariIptal(){
    if(img.getAnimations){
      var a = img.getAnimations();
      for(var i = 0; i < a.length; i++) a[i].cancel();
    }
  }
  function sifirla(){
    animasyonlariIptal();
    yazi.textContent = '';
    cikti.innerHTML = '';
    bar.style.transition = 'none';
    bar.style.transform = 'scaleX(0)';
    img.style.transition = 'opacity .5s ' + EGRI;
    img.style.opacity = '0';
    adim.textContent = 'bekliyor';
  }
  function temizle(){
    var s = document.querySelectorAll('.calisiyor, .aktif'), i;
    for(i = 0; i < s.length; i++){
      s[i].classList.remove('calisiyor');
      s[i].classList.remove('aktif');
    }
  }

  /* Hareket azaltma: döngü yok, ilk örnek son hâliyle durur */
  function sonHal(){
    yazi.textContent = ornek.fikir;
    cikti.innerHTML = ornek.prompt;
    bar.style.transition = 'none';
    bar.style.transform = 'scaleX(1)';
    img.src = ornek.gorsel;
    img.style.transition = 'none';
    img.style.opacity = '1';
    img.style.filter = 'none';
    img.style.transform = 'none';
    adim.textContent = '20/20 · bitti';
  }

  function tur(){
    var o = ORNEKLER[sira % ORNEKLER.length];
    sira++;
    sifirla();
    calis(dV, true);
    bekle(700, function(){
      akis(0, true);
      bekle(700, function(){
        calis(dV, false);
        akis(0, false);
        calis(dP, true);
        yaz(o, 0);
      });
    });
  }
  function yaz(o, i){
    if(i >= o.fikir.length){ bekle(350, function(){ istem(o); }); return; }
    yazi.textContent = o.fikir.slice(0, i + 1);
    bekle(34, function(){ yaz(o, i + 1); });
  }
  function istem(o){
    var kelimeler = o.prompt.split(' ');
    bar.offsetWidth;
    bar.style.transition = 'transform 1.4s linear';
    bar.style.transform = 'scaleX(1)';
    kelime(o, kelimeler, 0);
  }
  function kelime(o, kelimeler, k){
    if(k >= kelimeler.length){
      bekle(300, function(){
        calis(dP, false);
        akis(1, true);
        bekle(800, function(){
          akis(1, false);
          gorsel(o);
        });
      });
      return;
    }
    cikti.innerHTML = kelimeler.slice(0, k + 1).join(' ');
    bekle(55, function(){ kelime(o, kelimeler, k + 1); });
  }
  function gorsel(o){
    calis(dG, true);
    img.src = o.gorsel;
    img.style.transition = 'none';
    img.style.opacity = '1';
    animasyonlariIptal();
    if(img.animate){
      img.animate(
        [{filter: 'blur(22px) saturate(.2) brightness(.7)', transform: 'scale(1.15)'},
         {filter: 'blur(0px) saturate(1) brightness(1)', transform: 'scale(1)'}],
        {duration: 2600, easing: EGRI, fill: 'forwards'}
      );
    }
    sayac(1);
  }
  function sayac(s){
    adim.textContent = s + '/20';
    bekle(120, function(){
      if(s < 20){ sayac(s + 1); return; }
      adim.textContent = '20/20 · bitti';
      calis(dG, false);
      bekle(3200, tur);
    });
  }

  function baslat(){
    if(kosuyor) return;
    if(azHareket){ sonHal(); return; }
    kosuyor = true;
    tur();
  }
  function durdur(){
    if(zamanlayici !== null){ clearTimeout(zamanlayici); zamanlayici = null; }
    kosuyor = false;
    animasyonlariIptal();
    temizle();
    if(!azHareket) sifirla();
  }

  var gorunur = false;
  function denetle(){
    if(gorunur && !document.hidden) baslat(); else durdur();
  }

  if(azHareket){
    sonHal();
  } else {
    document.addEventListener('visibilitychange', denetle);
    if('IntersectionObserver' in window){
      new IntersectionObserver(function(es){
        gorunur = es[es.length - 1].isIntersecting;
        denetle();
      }, {threshold: 0.2}).observe(tuval);
    } else {
      gorunur = true;
      denetle();
    }
  }

  return {baslat: baslat, durdur: durdur};
})();
