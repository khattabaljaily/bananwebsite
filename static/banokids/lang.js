(function(){
  var r=document.documentElement,btn=document.getElementById('lang');
  function set(en){r.classList.toggle('en',en);r.lang=en?'en':'ar';r.dir=en?'ltr':'rtl';
    if(btn)btn.textContent=en?'العربية':'English';try{localStorage.setItem('lang',en?'en':'ar')}catch(e){}}
  var saved;try{saved=localStorage.getItem('lang')}catch(e){}
  var asked=(location.search.match(/[?&]lang=(ar|en)/)||[])[1];
  if(asked)saved=asked;
  set(saved?saved==='en':false);
  if(btn)btn.onclick=function(){set(!r.classList.contains('en'))};
})();
