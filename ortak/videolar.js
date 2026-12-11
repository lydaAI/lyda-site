/* Video çizici: VIDEOLAR'dan, sayfada hangi kap varsa onu doldurur.
   Veri metni yalnız textContent ile yazılır. */
(function(){
  if(typeof VIDEOLAR === 'undefined') return;

  function oge(etiket, sinif, metin){
    var e = document.createElement(etiket);
    if(sinif) e.className = sinif;
    if(metin) e.textContent = metin;
    return e;
  }

  function bosalt(kap){
    while(kap.firstChild) kap.removeChild(kap.firstChild);
  }

  function kapakResmi(v, tembel, bos){
    var img = document.createElement('img');
    img.src = 'https://i.ytimg.com/vi/' + v.kimlik + '/maxresdefault.jpg';
    img.alt = bos ? '' : v.baslik;
    img.width = 1280;
    img.height = 720;
    if(tembel) img.loading = 'lazy';
    img.onload = function(){
      if(img.naturalWidth <= 120 && img.src.indexOf('maxresdefault') > -1){
        img.src = img.src.replace('maxresdefault', 'hqdefault');
      }
    };
    img.onerror = function(){
      img.hidden = true;
      if(img.parentNode) img.parentNode.className += ' kirik';
    };
    return img;
  }

  function baglanti(v, sinif){
    var a = oge('a', sinif);
    a.href = 'https://www.youtube.com/watch?v=' + v.kimlik;
    a.target = '_blank';
    a.rel = 'noopener';
    return a;
  }

  function kart(v, sira){
    var a = baglanti(v, 'vid' + (sira === 0 ? ' buyuk' : ''));
    var kapak = oge('div', 'kapak');
    kapak.appendChild(kapakResmi(v, sira > 0));
    kapak.appendChild(oge('span', 'sure', v.sure));
    a.appendChild(kapak);
    var bilgi = oge('div', 'bilgi');
    bilgi.appendChild(oge('small', '', 'BÖLÜM ' + v.bolum + ' · ' + v.tarih + (sira === 0 ? ' · YENİ' : '')));
    bilgi.appendChild(oge('h3', '', v.baslik));
    a.appendChild(bilgi);
    return a;
  }

  var son = VIDEOLAR.length ? VIDEOLAR[0] : null;

  /* Kanal kapısındaki mini kapak */
  var kapi = document.getElementById('kanal-kapi');
  var mini = kapi ? kapi.querySelector('.mini-video') : null;
  if(mini){
    bosalt(mini);
    if(!son){
      mini.className += ' bos';
    } else {
      mini.appendChild(kapakResmi(son, false, true));
      var et = oge('span', 'etiket');
      var ok = oge('span', '', '▶');
      ok.setAttribute('aria-hidden', 'true');
      et.appendChild(ok);
      et.appendChild(document.createTextNode(' SON BÖLÜM · ' + son.sure));
      mini.appendChild(et);
    }
  }

  /* Büyük son video kartı */
  var sonKap = document.getElementById('son-video');
  if(sonKap){
    bosalt(sonKap);
    if(!son){
      sonKap.hidden = true;
      var ata = sonKap.parentNode;
      while(ata && ata.nodeName !== 'SECTION') ata = ata.parentNode;
      if(ata) ata.hidden = true;
    } else {
      sonKap.hidden = false;
      var ata2 = sonKap.parentNode;
      while(ata2 && ata2.nodeName !== 'SECTION') ata2 = ata2.parentNode;
      if(ata2) ata2.hidden = false;
      var a = baglanti(son, 'son-kart');
      var kapak = oge('div', 'kapak');
      kapak.appendChild(kapakResmi(son, false));
      a.appendChild(kapak);
      a.appendChild(oge('small', '', 'BÖLÜM ' + son.bolum + ' · ' + son.tarih));
      a.appendChild(oge('h3', '', son.baslik));
      sonKap.appendChild(a);
    }
  }

  /* Bütün videolar */
  var izgaraKap = document.getElementById('video-izgara');
  if(izgaraKap){
    bosalt(izgaraKap);
    if(!VIDEOLAR.length){
      izgaraKap.appendChild(oge('p', 'bos-not', 'İlk bölüm hazırlanıyor.'));
    } else {
      var izgara = oge('div', 'videolar belir');
      for(var i = 0; i < VIDEOLAR.length; i++) izgara.appendChild(kart(VIDEOLAR[i], i));
      izgaraKap.appendChild(izgara);
    }
  }
})();
