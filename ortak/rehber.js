/* Rehber çizici: REHBER'den "Buradan başla" listesini kurar.
   Veri metni yalnız textContent ile yazılır. */
(function(){
  var kap = document.getElementById('rehber-liste');
  if(!kap || typeof REHBER === 'undefined') return;

  function oge(etiket, sinif, metin){
    var e = document.createElement(etiket);
    if(sinif) e.className = sinif;
    if(metin) e.textContent = metin;
    return e;
  }

  function kart(k){
    var hazir = k.durum === 'hazir' && k.bag;
    var e = oge(hazir ? 'a' : 'div', hazir ? 'kaynak' : 'kaynak soluk');
    if(hazir){
      e.href = k.bag;
      e.target = '_blank';
      e.rel = 'noopener';
    }
    e.appendChild(oge('h3', '', k.baslik));
    e.appendChild(oge('p', '', k.kisa));
    if(hazir){
      var adres = oge('span', 'adres', 'Videoyu izle');
      var ok = oge('b', '', '↗');
      ok.setAttribute('aria-hidden', 'true');
      adres.appendChild(ok);
      e.appendChild(adres);
    } else {
      var alt = oge('span', 'adres');
      alt.appendChild(oge('span', 'yakinda', 'Yakında'));
      e.appendChild(alt);
    }
    return e;
  }

  while(kap.firstChild) kap.removeChild(kap.firstChild);
  if(!REHBER.length){
    kap.appendChild(oge('p', 'bos-not', 'Rehber hazırlanıyor.'));
    return;
  }
  var izgara = oge('div', 'kaynaklar iki belir');
  for(var i = 0; i < REHBER.length; i++) izgara.appendChild(kart(REHBER[i]));
  kap.appendChild(izgara);
})();
