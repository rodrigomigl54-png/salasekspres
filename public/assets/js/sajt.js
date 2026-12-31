/* Salaš Ekspres · Food Market: jezik, cene, uvodni let, žičara, pansion, galerija, sneg, intro.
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
  var STAVKE=P.svedskiSto.concat(P.pansion,P.ponuda);
  function sati(){return P.radnoVreme.od+'–'+P.radnoVreme.do+'h'}

  function postavi(l){
    jezik=l; var i=JEZICI.indexOf(l);
    H.lang=l==='sr'?'sr-Latn':l;
    D.querySelectorAll('[data-i]').forEach(function(e){var v=R[e.getAttribute('data-i')];if(v)e.textContent=v[i]});
    D.querySelectorAll('[data-i-aria]').forEach(function(e){e.setAttribute('aria-label',t(e.getAttribute('data-i-aria')))});
    D.querySelectorAll('[data-sati]').forEach(function(e){e.textContent=sati()});
    D.querySelectorAll('[data-i-alt]').forEach(function(e){e.alt=t(e.getAttribute('data-i-alt'))});
    D.querySelectorAll('[data-stavka]').forEach(function(e){
      var s=STAVKE.filter(function(x){return x.id===e.getAttribute('data-stavka')})[0]; if(!s)return;
      var b=e.querySelector('b'), sm=e.querySelector('small'), c=e.querySelector('.cena:not(.ima)');
      if(b)b.textContent=s.naziv[i]; if(sm&&s.opis)sm.textContent=s.opis[i];
      if(c&&s.cena)c.firstChild.nodeValue=[].concat(s.cena).map(cena).join('–');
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

  D.querySelectorAll('[data-godina]').forEach(function(e){e.textContent=new Date().getFullYear()});

  var tamna=matchMedia('(prefers-color-scheme: dark)');

  /* ---------- zaglavlje i meni na telefonu ---------- */
  var top=D.querySelector('.top'), bar=D.querySelector('.bar'), let_=D.getElementById('let');
  var otvori=D.querySelector('.otvori'), fioka=D.getElementById('fioka');
  function meni(da){
    fioka.hidden=!da; otvori.setAttribute('aria-expanded',String(da));
    H.classList.toggle('fioka-otvorena',da); otvori.setAttribute('aria-label',t(da?'nav_close':'nav_open'));
    otvori.setAttribute('data-i-aria',da?'nav_close':'nav_open'); top.classList.toggle('puno',da||kraj_()); if(!da)skrol();
  }
  otvori.addEventListener('click',function(){meni(fioka.hidden)});
  addEventListener('keydown',function(e){if(e.key==='Escape'&&!fioka.hidden){meni(false);otvori.focus()}});
  function kraj_(){return let_?scrollY>let_.offsetHeight-80:scrollY>10}

  /* ---------- uvodni let: 96 kadrova drona, skrol ih pomera ---------- */
  var N=96, kadrovi=[], cv=D.getElementById('dron'), skup='', cilj=0, sad=0, crtan='', radi=false;
  var el=function(id){return D.getElementById(id)};
  var pin=el('pin'), prsten=el('prsten'), unutra=el('unutra');
  var uvod=D.querySelector('.uvod'), magla=D.querySelector('.magla'), hint=D.querySelector('.hint'), reci=[].slice.call(D.querySelectorAll('.rec'));
  // vrh oznake na poslednjem kadru (udeo širine i visine slike)
  var META={m:{w:720,h:1280,x:.212,y:.546},d:{w:1280,h:720,x:.212,y:.787}};
  function deo(p,a,b){return Math.min(1,Math.max(0,(p-a)/(b-a)))}
  function meko(x){return x*x*(3-2*x)}
  function ucitaj(){
    var novi=matchMedia('(min-aspect-ratio:1/1)').matches?'d':'m'; if(novi===skup)return;
    skup=novi; kadrovi=[]; crtan='';
    var c=navigator.connection||{}, kraj=c.saveData||/2g/.test(c.effectiveType||'')?8:1, red=[N-1], bilo={}; bilo[N-1]=1;
    for(var k=32;k>=kraj;k/=2)for(var i=0;i<N;i+=k)if(!bilo[i]){bilo[i]=1;red.push(i)}
    var moj=skup, n=0;
    function dalje(){
      if(moj!==skup||n>=red.length)return;
      var i=red[n++], im=new Image(); im.src='/assets/let/'+moj+'/'+(i<10?'0':'')+i+'.webp';
      (im.decode?im.decode():new Promise(function(a,b){im.onload=a;im.onerror=b})).then(function(){if(moj===skup){kadrovi[i]=im;crtan='';pokreni()}},function(){}).then(dalje);
    }
    for(var q=0;q<6;q++)dalje();
  }
  function najblizi(i){for(var d=0;d<N;d++){if(kadrovi[i-d])return i-d;if(kadrovi[i+d])return i+d}return -1}
  function crtaj(p){
    var W=cv.clientWidth,V=cv.clientHeight,g=Math.min(1.5,devicePixelRatio||1);
    if(cv.width!==Math.round(W*g)||cv.height!==Math.round(V*g)){cv.width=Math.round(W*g);cv.height=Math.round(V*g);crtan=''}
    var i=p<.004?-1:najblizi(Math.round(deo(p,0,.8)*(N-1)));
    var kljuc=skup+i; if(kljuc===crtan)return; crtan=kljuc;
    var x=cv.getContext('2d'); if(i<0){x.clearRect(0,0,cv.width,cv.height);return}
    var im=kadrovi[i],s=Math.max(cv.width/im.width,cv.height/im.height),w=im.width*s,h=im.height*s;
    x.drawImage(im,(cv.width-w)/2,(cv.height-h)/2,w,h);
  }
  function vidljiv(e,o,tr){e.style.opacity=o;e.style.visibility=o>.01?'visible':'hidden';if(tr!=null)e.style.transform=tr}
  function scena(p){
    crtaj(p);
    var W=cv.clientWidth,V=cv.clientHeight,m=META[skup],s=Math.max(W/m.w,V/m.h);
    var px=(W-m.w*s)/2+m.x*m.w*s, py=(V-m.h*s)/2+m.y*m.h*s;
    var u=meko(deo(p,.015,.13)); vidljiv(uvod,1-u,'translateY('+(-u*70)+'px)'); uvod.style.pointerEvents=u>.5?'none':'';
    magla.style.opacity=tamna.matches?1-u*.75:1-u; vidljiv(hint,1-deo(p,.01,.06));
    reci.forEach(function(r){
      var a=+r.dataset.od,b=+r.dataset.do,o=meko(deo(p,a,a+.05))*(1-meko(deo(p,b-.05,b)));
      vidljiv(r,o,'scale('+(.92+.16*deo(p,a,b))+')');
    });
    var k=deo(p,.755,.815), sk=k===0?0:1+Math.pow(2,-9*k)*Math.sin((k*10-.75)*2.09)*1; if(k===1)sk=1;
    vidljiv(pin,Math.min(1,k*4)*(1-deo(p,.875,.9)),'translate('+px+'px,'+(py)+'px) translateY(-100%) scale('+sk+')');
    var c=deo(p,.87,.985), glava=py-(W>=900?84:58)*.75, R=Math.hypot(Math.max(px,W-px),Math.max(glava,V-glava))+20, r=R*c*c*(3-2*c);
    unutra.style.visibility=prsten.style.visibility=c>0?'visible':'hidden';
    unutra.style.clipPath='circle('+r+'px at '+px+'px '+glava+'px)';
    prsten.style.clipPath='circle('+(r+(c>0?14*(1-c)+4:0))+'px at '+px+'px '+glava+'px)';
    unutra.firstElementChild.style.transform='scale('+(1.25-.25*meko(c))+')';
    top.classList.toggle('nebo',p>.1);
  }
  function korak(){
    var d=cilj-sad; sad+=d*.16; if(Math.abs(d)<.0004)sad=cilj;
    scena(sad);
    if(sad!==cilj)requestAnimationFrame(korak); else radi=false;
  }
  function pokreni(){if(!radi&&let_&&!bezAnimacija){radi=true;requestAnimationFrame(korak)}}
  function skrol(){
    if(fioka.hidden)top.classList.toggle('puno',kraj_());
    if(let_){
      bar.classList.toggle('krij',scrollY<innerHeight*.5&&!bezAnimacija?true:false);
      if(!bezAnimacija){
        var novi=Math.min(1,Math.max(0,scrollY/(let_.offsetHeight-innerHeight)));
        if(novi!==cilj||novi<1){cilj=novi;pokreni()}
      }
    }
  }
  addEventListener('scroll',skrol,{passive:true});

  /* ---------- 3D mapa se učitava tek na klik ---------- */
  D.querySelectorAll('[data-ucitaj-3d]').forEach(function(btn){
    btn.addEventListener('click',function(){
      var okvir=btn.closest('.okvir'), f=D.createElement('iframe');
      f.src='/mapa-3d/'; f.title=t('btn_3d'); f.setAttribute('allowfullscreen','');
      okvir.innerHTML=''; okvir.appendChild(f);
    });
  });

  /* ---------- sneg (pahulje i tačkice) ---------- */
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
  if(tamna.addEventListener)tamna.addEventListener('change',function(){pokreniSneg();pokreni()});

  if(let_&&!bezAnimacija){
    ucitaj(); addEventListener('resize',function(){ucitaj();crtan='';skrol();pokreni()});
  }
  skrol();

  /* ---------- pojavljivanje, pomeranje slika u tablama, edit video ---------- */
  var ima='IntersectionObserver' in window;
  D.querySelectorAll('.otkrij').forEach(function(e){
    if(!ima){e.classList.add('tu');return}
    var o=new IntersectionObserver(function(x){if(x[0].isIntersecting){e.classList.add('tu');o.disconnect()}},{rootMargin:'0px 0px -8% 0px'}); o.observe(e);
  });
  var slike=[].slice.call(D.querySelectorAll('.tabla .slika img'));
  if(slike.length&&!bezAnimacija){
    var pomeri=function(){slike.forEach(function(i){var b=i.parentNode.getBoundingClientRect();if(b.bottom>0&&b.top<innerHeight)i.style.transform='translateY('+(-10.7*Math.min(1,Math.max(0,1-(b.top+b.height)/(innerHeight+b.height))))+'%)'})};
    addEventListener('scroll',pomeri,{passive:true}); pomeri();
  }
  D.querySelectorAll('video[data-petlja]').forEach(function(v){
    if(bezAnimacija||!ima)return;
    new IntersectionObserver(function(x){if(x[0].isIntersecting){var q=v.play();if(q)q.catch(function(){})}else v.pause()},{threshold:.2}).observe(v);
  });

  /* ---------- pansion: cena × osobe × dani ---------- */
  var pan=D.getElementById('pansion');
  if(pan){
    var br={osobe:2,dani:P.pansionNajmanjeDana}, min={osobe:1,dani:P.pansionNajmanjeDana}, max={osobe:30,dani:30};
    var racunaj=function(){
      var id=pan.querySelector('input:checked').value, c=P.pansion.filter(function(x){return x.id===id})[0].cena;
      pan.querySelector('[data-pan-formula]').textContent=c+' € × '+br.osobe+' × '+br.dani;
      pan.querySelector('[data-pan-ukupno]').textContent=cena(c*br.osobe*br.dani);
      pan.querySelectorAll('[data-brojac]').forEach(function(b){
        var k=b.dataset.brojac; b.querySelector('output').textContent=br[k];
        b.querySelector('[data-k="-1"]').disabled=br[k]<=min[k]; b.querySelector('[data-k="1"]').disabled=br[k]>=max[k];
      });
    };
    pan.addEventListener('change',racunaj);
    pan.addEventListener('click',function(e){
      var b=e.target.closest('[data-k]'); if(!b)return; var k=b.closest('[data-brojac]').dataset.brojac;
      br[k]=Math.min(max[k],Math.max(min[k],br[k]+ +b.dataset.k)); racunaj();
    });
    racunaj();
  }

  /* ---------- žičara: kabine se njišu kad se uže pokrene ---------- */
  var staza=D.querySelector('.staza');
  if(staza&&!bezAnimacija){
    var kab=[].slice.call(staza.querySelectorAll('.visi')).map(function(e,i){return{e:e,u:0,v:0,f:1-i*.06}});
    var sx=staza.scrollLeft, sy=scrollY, gura=0, njise=false;
    var njihaj=function(){
      var zivo=false; gura*=.86;
      kab.forEach(function(k){k.v+=(-k.u*.022*k.f)+gura*.012*k.f; k.v*=.965; k.u=Math.max(-16,Math.min(16,k.u+k.v)); k.e.style.transform='rotate('+k.u.toFixed(2)+'deg)'; if(Math.abs(k.u)+Math.abs(k.v)>.03)zivo=true});
      if(zivo||Math.abs(gura)>.05)requestAnimationFrame(njihaj); else njise=false;
    };
    var gurni=function(d){gura=Math.max(-40,Math.min(40,gura+d)); if(!njise){njise=true;requestAnimationFrame(njihaj)}};
    staza.addEventListener('scroll',function(){gurni((staza.scrollLeft-sx)*.5);sx=staza.scrollLeft},{passive:true});
    addEventListener('scroll',function(){var b=staza.getBoundingClientRect(),d=scrollY-sy;sy=scrollY;if(b.top<innerHeight&&b.bottom>0)gurni(d*.1)},{passive:true});
    kab.forEach(function(k){k.e.addEventListener('pointerenter',function(){k.v+=1.1;gurni(0.1)})});
  }

  /* ---------- galerija: slika preko celog ekrana ---------- */
  var uv=D.querySelector('.uvecano');
  if(uv&&uv.showModal){
    D.querySelectorAll('[data-velika]').forEach(function(b){b.addEventListener('click',function(){
      var i=uv.querySelector('img'); i.src=b.dataset.velika; i.alt=b.querySelector('img').alt; uv.showModal();
    })});
    uv.addEventListener('click',function(e){if(e.target.tagName!=='IMG')uv.close()});
  }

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
