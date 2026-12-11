/* Site verileri. En yeni video başta. */
var VIDEOLAR = [
  {kimlik:'BmQpvZtgzoY', bolum:2, baslik:'Sıfırdan workflow kurmak ve KSampler ayarları', kisa:'Sıfırdan workflow ve KSampler', sure:'29:48', tarih:'3 Aralık'},
  {kimlik:'hUWbsawwKic', bolum:1, baslik:'Sıfırdan kurulum ve ilk görsel', kisa:'Kurulum ve ilk görsel', sure:'30:37', tarih:'21 Ekim'}
];

/* Rehber yolu: hazır durum yalnız videosu yayında olan bölümler. */
var REHBER = [
  {baslik:'Kurulum ve ilk görsel', kisa:'ComfyUI\'ı kur, ilk görselini üret.', bag:'https://www.youtube.com/watch?v=hUWbsawwKic', durum:'hazir'},
  {baslik:'Sıfırdan workflow ve KSampler', kisa:'Boş tuvalden çalışan akışa, KSampler ayarları.', bag:'https://www.youtube.com/watch?v=BmQpvZtgzoY', durum:'hazir'}
];

/* Prompter düğümünün örnekleri (örnek içerik, gerçek çıktı değil) */
var ORNEKLER = [
  {fikir:'Fırtınada kalenin tepesinde dev bir ejderha',
   prompt:'<em>positive:</em> colossal dragon coiled around a stone watchtower, storm, lightning, molten orange glow, cinematic, ultra detailed',
   gorsel:'/gorseller/05.jpg'},
  {fikir:'Gün batımında, kayalıkta dövüşe hazır anime karakteri',
   prompt:'<em>positive:</em> 90s anime fighter in orange gi, fighting stance on a sea cliff, sunset, storm clouds, cel shading',
   gorsel:'/gorseller/07.jpg'},
  {fikir:'60\'lar çizgi romanı, neon tabelalı şehirde bir kadın',
   prompt:'<em>positive:</em> 1960s comic book illustration, woman in black dress, neon signs, retro city street, flat colors, bold ink',
   gorsel:'/gorseller/02.jpg'}
];
