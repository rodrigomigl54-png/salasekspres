/* Salaš Ekspres · Food Market: jezik, cene, sneg, intro.
   Tekstovi: recnik.js · cene i podaci: podaci.js */
(function(){
  var R=window.RECNIK, P=window.PODACI, D=document, H=D.documentElement;
  var JEZICI=['sr','en','ro'], jezik;
  var bezAnimacija=matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- jezik: ?lang= → zapamćen izbor → jezik telefona ---------- */
  function izaberi(){
    var l=null;
    try{l=new URLSearchParams(location.search).get('lang')}catch(e){}
    if(JEZICI.indexOf(l)<0){try{l=localStorage.getItem('jezik')}catch(e){}}
    if(JEZICI.indexOf(l)<0){
      var n=(navigator.language||'en').slice(0,2).toLowerCase();
      l=n==='ro'?'ro':(n==='sr'||n==='hr'||n==='bs'||n==='me')?'sr':'en';
    }
    return l;
  }
  function t(k){var v=R[k];return v?v[JEZICI.indexOf(jezik)]:k}
  function cena(n){return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,'.')}
  function sati(){return P.radnoVreme.od+'–'+P.radnoVreme.do+'h'}

  function postavi(l){
    jezik=l; var i=JEZICI.indexOf(l);
    H.lang=l==='sr'?'sr-Latn':l;
    D.querySelectorAll('[data-i]').forEach(function(e){var v=R[e.getAttribute('data-i')];if(v)e.textContent=v[i]});
    D.querySelectorAll('[data-i-aria]').forEach(function(e){e.setAttribute('aria-label',t(e.getAttribute('data-i-aria')))});
    D.querySelectorAll('[data-sati]').forEach(function(e){e.textContent=sati()});
    D.querySelectorAll('[data-stavka]').forEach(function(e){
      var s=P.svedskiSto.filter(function(x){return x.id===e.getAttribute('data-stavka')})[0]; if(!s)return;
      var b=e.querySelector('b'), sm=e.querySelector('small'), c=e.querySelector('em');
      if(b)b.textContent=s.naziv[i]; if(sm&&s.opis)sm.textContent=s.opis[i];
      if(c)c.firstChild.nodeValue=cena(s.cena);
    });
    var nk=D.body.getAttribute('data-naslov'); if(nk)D.title=t(nk);
    var md=D.querySelector('meta[name=description]'); if(md)md.setAttribute('content',t('meta_desc'));
    D.querySelectorAll('.lang button').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-l')===l))});
  }
  D.querySelectorAll('.lang button').forEach(function(b){
    b.addEventListener('click',function(){
      var l=b.getAttribute('data-l'); try{localStorage.setItem('jezik',l)}catch(e){}
      postavi(l);
    });
  });
  postavi(izaberi());

  /* ---------- tema B: zaglavlje dobija pozadinu posle skrolovanja ---------- */
  var top=D.querySelector('.top');
  function skrol(){top.classList.toggle('skrol',scrollY>40)}
  addEventListener('scroll',skrol,{passive:true}); skrol();

  /* ---------- 3D mapa se učitava tek na klik ---------- */
  D.querySelectorAll('[data-ucitaj-3d]').forEach(function(btn){
    btn.addEventListener('click',function(){
      var okvir=btn.closest('.okvir'), f=D.createElement('iframe');
      f.src='/mapa-3d/'; f.title=t('btn_3d'); f.setAttribute('allowfullscreen','');
      okvir.innerHTML=''; okvir.appendChild(f);
    });
  });

  /* ---------- sneg (pahulje i tačkice) ---------- */
  var tamna=matchMedia('(prefers-color-scheme: dark)');
  function snow(cv,o){
    if(!cv||bezAnimacija)return function(){};
    o=Object.assign({n:70,color:'255,255,255',max:3.2,speed:1,seed:7},o||{});
    var c=cv.getContext('2d'),W,Hh,dpr=Math.min(2,window.devicePixelRatio||1),s=o.seed,radi=true,vidi=true;
    function R0(){return (s=(s*16807)%2147483647)/2147483647}
    function size(){W=cv.clientWidth;Hh=cv.clientHeight;cv.width=W*dpr;cv.height=Hh*dpr;c.setTransform(dpr,0,0,dpr,0,0)}
    size(); addEventListener('resize',size);
    if('IntersectionObserver' in window)new IntersectionObserver(function(e){vidi=e[0].isIntersecting}).observe(cv);
    var Pp=[];for(var i=0;i<o.n;i++)Pp.push({x:R0()*W,y:R0()*Hh,r:.8+R0()*o.max,v:.25+R0()*.7,p:R0()*6.28,f:R0()<.35});
    function flake(x,y,r,a){c.save();c.translate(x,y);c.rotate(a);c.beginPath();for(var k=0;k<6;k++){c.rotate(Math.PI/3);c.moveTo(0,0);c.lineTo(0,-r*2.2);c.moveTo(-r*.6,-r*1.6);c.lineTo(0,-r*1.2);c.lineTo(r*.6,-r*1.6)}c.stroke();c.restore()}
    var last=performance.now();
    function fr(now){
      if(!radi)return;
      var dt=Math.min(50,Math.max(0,now-last))/16.7;last=now;
      if(vidi&&!D.hidden&&W){
        c.clearRect(0,0,W,Hh);
        for(var j=0;j<Pp.length;j++){var q=Pp[j];q.y+=q.v*o.speed*dt;q.p+=.012*dt;q.x+=Math.sin(q.p)*.35*dt;if(q.y>Hh+10){q.y=-10;q.x=R0()*W}
          c.globalAlpha=.55+.45*(q.r/(o.max+.8));
          if(q.f&&q.r>1.8){c.strokeStyle='rgba('+o.color+',.95)';c.lineWidth=.9;flake(q.x,q.y,q.r*1.4,q.p*.3)}
          else{c.fillStyle='rgba('+o.color+',.95)';c.beginPath();c.arc(q.x,q.y,q.r*.75,0,6.283);c.fill()}}
      }
      requestAnimationFrame(fr);
    }
    requestAnimationFrame(fr);
    return function(){radi=false};
  }
  // isti parametri kao u prototipu (A: sn + sn2, B: gušći i sporiji sneg)
  var sn=D.getElementById('sn'), sn2=D.getElementById('sn2');
  var stopovi=[];
  function pokreniSneg(){
    stopovi.forEach(function(f){f()});
    stopovi=tamna.matches?[snow(sn,{n:90,seed:9,max:2.6,speed:.8})]
                         :[snow(sn,{n:80,seed:3}),snow(sn2,{n:30,seed:5,max:2.4})];
  }
  pokreniSneg();
  if(tamna.addEventListener)tamna.addEventListener('change',pokreniSneg);

  /* ---------- intro: samo pri prvom ulasku u sesiji ---------- */
  if(H.classList.contains('intro')){
    try{sessionStorage.setItem('intro','1')}catch(e){}
    fetch('/assets/img/salas_t.svg').then(function(r){return r.text()}).then(function(txt){
      var el=D.createElement('div'); el.id='intro'; el.setAttribute('aria-hidden','true');
      var svg=txt.slice(txt.indexOf('<svg')).replace('<svg ','<svg class="introLogo" ');
      el.innerHTML='<canvas></canvas>'+svg+'<div class="tag"></div><div class="crta"></div><button type="button" class="skip"></button>';
      el.querySelector('.tag').textContent=t('tagline');
      el.querySelector('.skip').textContent=t('skip')+' ›';
      D.body.appendChild(el); H.classList.remove('intro');
      var stop=snow(el.querySelector('canvas'),{n:60,color:'255,255,255',seed:11});
      function kraj(){stop();el.remove()}
      el.querySelector('.skip').addEventListener('click',kraj);
      el.addEventListener('animationend',function(e){if(e.animationName==='introOut')kraj()});
    }).catch(function(){H.classList.remove('intro')});
  }
})();
