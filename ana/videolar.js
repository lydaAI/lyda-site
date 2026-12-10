/* Video ızgarası: VIDEOLAR'dan kurulur. Veri metni yalnız textContent ile yazılır. */
(function(){
  var kap = document.getElementById('video-izgara');
  var bolum = document.getElementById('videolar');
  if(!kap || typeof VIDEOLAR === 'undefined') return;
  if(!VIDEOLAR.length){ if(bolum) bolum.hidden = true; return; }

  function oge(etiket, sinif, metin){
    var e = document.createElement(etiket);
    if(sinif) e.className = sinif;
    if(metin) e.textContent = metin;
    return e;
  }

  function kart(v, sira){
    var a = oge('a', 'vid' + (sira === 0 ? ' buyuk' : ''));
    a.href = 'https://www.youtube.com/watch?v=' + v.kimlik;
    a.target = '_blank';
    a.rel = 'noopener';

    var kapak = oge('div', 'kapak');
    var img = document.createElement('img');
    img.src = 'https://i.ytimg.com/vi/' + v.kimlik + '/maxresdefault.jpg';
    img.alt = v.baslik;
    img.width = 1280;
    img.height = 720;
    if(sira > 0) img.loading = 'lazy';
    kapak.appendChild(img);
    kapak.appendChild(oge('span', 'sure', v.sure));
    a.appendChild(kapak);

    var bilgi = oge('div', 'bilgi');
    bilgi.appendChild(oge('small', '', 'BÖLÜM ' + v.bolum + ' · ' + v.tarih + (sira === 0 ? ' · YENİ' : '')));
    bilgi.appendChild(oge('h3', '', v.baslik));
    a.appendChild(bilgi);
    return a;
  }

  var enBuyuk = 0, i;
  for(i = 0; i < VIDEOLAR.length; i++){
    if(VIDEOLAR[i].bolum > enBuyuk) enBuyuk = VIDEOLAR[i].bolum;
  }

  var izgara = oge('div', 'videolar belir');
  for(i = 0; i < VIDEOLAR.length && i < 4; i++) izgara.appendChild(kart(VIDEOLAR[i], i));

  var sonraki = oge('div', 'vid sonraki');
  var bilgi = oge('div', 'bilgi');
  bilgi.appendChild(oge('small', '', 'YOLDA'));
  bilgi.appendChild(oge('h3', '', 'Bölüm ' + (enBuyuk + 1) + ' hazırlanıyor'));
  var abone = oge('a', 'mini-abone', 'Kanala abone ol ↗');
  abone.href = 'https://www.youtube.com/@lydaai?sub_confirmation=1';
  abone.target = '_blank';
  abone.rel = 'noopener';
  bilgi.appendChild(abone);
  sonraki.appendChild(bilgi);
  izgara.appendChild(sonraki);

  kap.appendChild(izgara);
})();
