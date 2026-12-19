(function(){
  var m=document.getElementById('sp-menu'); if(!m) return;
  function open(){ m.hidden=false; document.body.style.overflow='hidden'; }
  function close(){ m.hidden=true; document.body.style.overflow=''; }
  document.querySelectorAll('header button').forEach(function(b){
    var i=b.querySelector('i.icon'); if(i && i.textContent.trim()==='menu') b.addEventListener('click',open);
  });
  m.querySelectorAll('button').forEach(function(b){ b.addEventListener('click',close); });
  m.querySelectorAll('a').forEach(function(a){ a.addEventListener('click',close); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape') close(); });
})();
