(function(){
  var root=document.documentElement;
  var q=new URLSearchParams(location.search).get('lang');
  var saved=null; try{saved=localStorage.getItem('lang')}catch(e){}
  var lang=root.hasAttribute('data-en-only')?'en':((q==='vi'||q==='en')?q:(saved||'en'));
  function apply(l){
    root.setAttribute('data-lang',l); root.lang=l;
    try{localStorage.setItem('lang',l)}catch(e){}
    document.querySelectorAll('[data-title-'+l+']').forEach(function(el){document.title=el.getAttribute('data-title-'+l)});
  }
  apply(lang);
  document.addEventListener('DOMContentLoaded',function(){
    apply(root.hasAttribute('data-en-only')?'en':root.getAttribute('data-lang'));
    document.querySelectorAll('.lang-btn').forEach(function(b){
      b.addEventListener('click',function(){apply(root.getAttribute('data-lang')==='en'?'vi':'en')});
    });
  });
})();
