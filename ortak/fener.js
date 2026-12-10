/* Ortak fener ve belirme. Sayfada #lamba ve .belir öğelerini kendisi bulur. */
(function(){
  if((' ' + document.documentElement.className + ' ').indexOf(' js ') < 0) document.documentElement.className += (document.documentElement.className ? ' ' : '') + 'js';
  var lamba = document.getElementById('lamba');
  if(lamba){
    addEventListener('pointermove', function(e){
      if(e.pointerType !== 'mouse') return;
      lamba.classList.remove('sonuk');
      lamba.style.setProperty('--mx', e.clientX + 'px');
      lamba.style.setProperty('--my', e.clientY + 'px');
    });
    document.addEventListener('pointerleave', function(){ lamba.classList.add('sonuk'); });
  }

  var belirler = document.querySelectorAll('.belir');
  var i;
  if(!('IntersectionObserver' in window)){
    for(i = 0; i < belirler.length; i++) belirler[i].classList.add('gorundu');
    return;
  }
  var gozlemci = new IntersectionObserver(function(kayitlar){
    for(var k = 0; k < kayitlar.length; k++){
      if(kayitlar[k].isIntersecting){
        kayitlar[k].target.classList.add('gorundu');
        gozlemci.unobserve(kayitlar[k].target);
      }
    }
  }, {threshold: .15});
  for(i = 0; i < belirler.length; i++) gozlemci.observe(belirler[i]);
})();
