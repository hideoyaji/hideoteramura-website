/* Studio と同じ「画面に入ったら浮かび上がる」動き。
   動く部品には class="appear" が付いている (見た目の指定はページ内の style にある)。
   画面に入ったら appear を外し、appear-active の間だけ動きの時間の指定を効かせる。 */
(function(){
  var els=[].slice.call(document.querySelectorAll('.appear')).filter(function(e){return !e.closest('#sp-menu');});
  function show(e){
    e.classList.add('appear-active');
    requestAnimationFrame(function(){ requestAnimationFrame(function(){
      e.classList.remove('appear');
      setTimeout(function(){ e.classList.remove('appear-active'); }, 4000);
    });});
  }
  if(!('IntersectionObserver' in window)){ els.forEach(show); return; }
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){ if(en.isIntersecting){ io.unobserve(en.target); show(en.target); } });
  });
  els.forEach(function(e){ io.observe(e); });
})();
