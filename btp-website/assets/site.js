/* B. Thanu Pillai & Co. — shared site script.
   init() wires up the current page and can be called again after the page content is swapped. */
(function(){
  var d=document, root=d.documentElement;
  root.classList.add('js');
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- guilloche (banknote engraving) generator ---------- */
  function ring(cx,cy,R,A,k,phase,steps){
    var s='',t,r,x,y;
    for(var i=0;i<=steps;i++){
      t=i/steps*Math.PI*2;
      r=R+A*Math.sin(k*t+phase);
      x=cx+r*Math.cos(t); y=cy+r*Math.sin(t);
      s+=(i?'L':'M')+x.toFixed(1)+' '+y.toFixed(1);
    }
    return s+'Z';
  }
  var presets={
    hero:[{R:272,A:9,k:42,n:12,w:1.1},{R:246,A:6,k:60,n:8,w:.8}],
    big:[{R:262,A:16,k:30,n:12,w:1.2},{R:196,A:12,k:24,n:10,w:1.1},{R:120,A:10,k:16,n:8,w:1}],
    medal:[{R:268,A:16,k:26,n:8,w:3}]
  };
  var NS='http://www.w3.org/2000/svg', cache={};
  function guilloche(svg){
    if(svg.getAttribute('data-done')) return;
    var name=svg.getAttribute('data-guilloche'), p=presets[name]||presets.big;
    if(!cache[name]) cache[name]=p.map(function(b){
      var dd='';   // one <path> per band keeps the DOM tiny
      for(var j=0;j<b.n;j++) dd+=ring(300,300,b.R,b.A,b.k,j/b.n*Math.PI*2,b.k*8);
      return dd;
    });
    p.forEach(function(b,i){
      var path=d.createElementNS(NS,'path');
      path.setAttribute('d',cache[name][i]); path.setAttribute('fill','none'); path.setAttribute('stroke','currentColor'); path.setAttribute('stroke-width',b.w);
      svg.appendChild(path);
    });
    svg.setAttribute('data-done','1');
  }

  /* ---------- per-page state ---------- */
  var hdr=d.querySelector('.hdr'), lastY=0, ticking=false;
  var P={}, J={len:0,offs:[]}, observers=[];

  function layoutTrack(){
    var steps=P.steps, journey=P.journey, track=P.track;
    var a=steps[0].getBoundingClientRect(), z=steps[steps.length-1].getBoundingClientRect(), jr=journey.getBoundingClientRect();
    J.vertical=Math.abs(z.top-a.top)>Math.abs(z.left-a.left);
    J.offs=[].map.call(steps,function(li){var b=li.getBoundingClientRect();return J.vertical?b.top-a.top:b.left-a.left;});
    J.len=J.offs[J.offs.length-1]||1;
    var st=track.style;
    st.left=(a.left-jr.left+9)+'px'; st.top=(a.top-jr.top+9)+'px';
    st.width=J.vertical?'1px':J.len+'px'; st.height=J.vertical?J.len+'px':'1px';
  }
  function onScroll(){
    var y=window.scrollY;
    if(hdr){
      hdr.classList.toggle('scrolled',y>20);
      hdr.classList.toggle('hide',y>lastY&&y>480&&!root.classList.contains('menu-open'));
    }
    lastY=y;
    if(!reduce&&P.parallax&&y<window.innerHeight*1.2){P.parallax.style.transform='translate3d(0,'+(y*.12).toFixed(1)+'px,0)';}
    if(P.journey){
      var vh=window.innerHeight, fill, steps=P.steps;
      if(!J.len) layoutTrack();
      var f0=steps[0].getBoundingClientRect();
      if(J.vertical) fill=vh*.62-(f0.top+9);                       // fills as each dot passes the reading line
      else fill=(vh*.85-f0.top)/(vh*.5)*J.len;                       // fills over half a screen of scrolling
      fill=Math.min(J.len,Math.max(0,fill));
      P.track.style.setProperty('--p',(fill/J.len).toFixed(4));
      steps.forEach(function(li,i){li.classList.toggle('on',fill>0&&J.offs[i]<=fill+1);});
    }
    if(P.words&&P.words.length){
      var sr=P.stmt.getBoundingClientRect(), vh2=window.innerHeight, words=P.words;
      var k=Math.round(Math.min(1,Math.max(0,(vh2*.85-sr.top)/(vh2*.6)))*words.length);
      if(k!==P.litN){for(var w=0;w<words.length;w++) words[w].classList.toggle('lit',w<k); P.litN=k;}
    }
    ticking=false;
  }
  window.addEventListener('scroll',function(){if(!ticking){requestAnimationFrame(onScroll);ticking=true;}},{passive:true});
  window.addEventListener('resize',function(){J.len=0;requestAnimationFrame(onScroll);});
  if(d.fonts&&d.fonts.ready) d.fonts.ready.then(function(){J.len=0;onScroll();});

  /* ---------- mobile menu (header is shared by every page) ---------- */
  var btn=d.querySelector('.menu-btn');
  function setMenu(open){
    if(!btn) return;
    root.classList.toggle('menu-open',open);btn.setAttribute('aria-expanded',open);btn.setAttribute('aria-label',open?'Close menu':'Open menu');d.body.style.overflow=open?'hidden':'';
  }
  if(btn) btn.addEventListener('click',function(){setMenu(!root.classList.contains('menu-open'));});
  d.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('.nav a'))setMenu(false);});
  d.addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false);});

  /* ---------- services accordion ---------- */
  function setItem(item,open){
    item.classList.toggle('open',open);
    item.querySelector('.svc-btn').setAttribute('aria-expanded',open);
    item.querySelectorAll('li').forEach(function(li,i){li.style.transitionDelay=open?(i*28+120)+'ms':'0ms';});
  }
  function openHash(){
    if(!location.hash) return;
    var t; try{t=d.querySelector('.svc'+location.hash);}catch(e){}
    if(t) setItem(t,true);
  }
  window.addEventListener('hashchange',openHash);

  /* ---------- compliance calendar ---------- */
  var M=['JAN','FEB','MAR','APR','MAY','JUN','JUL','AUG','SEP','OCT','NOV','DEC'];
  function rules(y){
    var out=[];
    for(var m=0;m<12;m++){
      if(m!==3) out.push([y,m,7,'TDS / TCS deposit','Tax deducted or collected in the previous month']);
      out.push([y,m,11,'GSTR-1','Outward supplies, monthly filers']);
      out.push([y,m,15,'PF & ESI contributions','Contributions for the previous month']);
      out.push([y,m,20,'GSTR-3B','Summary return and tax payment, monthly filers']);
      if(m%3===0){
        out.push([y,m,13,'GSTR-1 (QRMP)','Outward supplies, quarterly filers']);
        out.push([y,m,18,'CMP-08','Composition dealers: quarterly statement and payment']);
        out.push([y,m,22,'GSTR-3B (QRMP)','Quarterly filers in Tamil Nadu and other Category X states']);
      }
    }
    out.push([y,3,30,'TDS deposit for March','Tax deducted in March of the previous year'],
      [y,3,30,'GSTR-4','Annual return for composition dealers'],
      [y,4,30,'LLP Form 11','Annual return of LLPs'],
      [y,4,31,'TDS / TCS returns: Q4','January to March quarter'],
      [y,5,15,'Advance tax: 1st instalment','15% of estimated tax. Also the due date for issuing Form 16'],
      [y,6,31,'ITR: individuals & HUFs','Returns not involving business or profession (ITR-1 / ITR-2), and TDS / TCS returns for Q1'],
      [y,7,31,'ITR: business, non-audit','Business or professional income not subject to tax audit'],
      [y,8,15,'Advance tax: 2nd instalment','45% of estimated tax, cumulative'],
      [y,8,30,'Tax audit report','Accounts subject to tax audit'],
      [y,9,30,'LLP Form 8','Statement of account and solvency'],
      [y,9,31,'ITR: audit cases','Returns of assessees subject to audit, and TDS / TCS returns for Q2'],
      [y,11,15,'Advance tax: 3rd instalment','75% of estimated tax, cumulative'],
      [y,11,31,'GSTR-9 / 9C · Belated ITR','GST annual return and reconciliation; last date for belated or revised income-tax returns'],
      [y,0,31,'TDS / TCS returns: Q3','October to December quarter'],
      [y,2,15,'Advance tax: final instalment','100% of estimated tax. Also the last date for presumptive-scheme taxpayers']);
    return out;
  }
  function calendar(){
  var list=d.getElementById('cal-list');
  if(list){
    var now=new Date(); now.setHours(0,0,0,0);
    var all=rules(now.getFullYear()).concat(rules(now.getFullYear()+1)).map(function(r){return {date:new Date(r[0],r[1],r[2]),t:r[3],s:r[4]};})
      .filter(function(e){return e.date>=now;}).sort(function(a,b){return a.date-b.date;}).slice(0,6);
    list.innerHTML=all.map(function(e){
      var days=Math.round((e.date-now)/864e5);
      var label=days===0?'Today':days===1?'Tomorrow':'In '+days+' days';
      return '<li><div class="cal-date"><b>'+e.date.getDate()+'</b><span>'+M[e.date.getMonth()]+' '+String(e.date.getFullYear()).slice(2)+'</span></div><div><h3>'+e.t.replace(/&/g,'&amp;')+'</h3><p>'+e.s+'</p></div><span class="cal-in'+(days<=5?' soon':'')+'">'+label+'</span></li>';
    }).join('');
  }
  }

  function init(){
    observers.forEach(function(o){o.disconnect();}); observers=[];
    P={litN:-1}; J={len:0,offs:[]};

    d.querySelectorAll('[data-guilloche]').forEach(guilloche);

    P.parallax=d.querySelector('[data-parallax]');
    P.journey=d.querySelector('[data-journey]');
    if(P.journey){P.steps=P.journey.querySelectorAll('li');P.track=P.journey.querySelector('.track');}
    P.stmt=d.querySelector('[data-words]');
    if(P.stmt){
      if(reduce) P.stmt.querySelectorAll('span').forEach(function(w){w.classList.add('lit');});
      else P.words=P.stmt.querySelectorAll('span');
    }

    /* reveal on scroll */
    var rev=d.querySelectorAll('[data-reveal]:not(.in)');
    if('IntersectionObserver' in window&&!reduce){
      var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px',threshold:.08});
      rev.forEach(function(el){io.observe(el);}); observers.push(io);
    } else rev.forEach(function(el){el.classList.add('in');});

    /* decorative motion runs only while on screen */
    var gls=d.querySelectorAll('.gl'), mq=d.querySelector('.marquee');
    if('IntersectionObserver' in window){
      var vio=new IntersectionObserver(function(es){es.forEach(function(e){
        if(e.target===mq){mq.classList.toggle('off',!e.isIntersecting);return;}
        e.target.classList.add('seen');
        e.target.classList.toggle('run',e.isIntersecting&&!reduce);
      });});
      gls.forEach(function(el){vio.observe(el);}); if(mq) vio.observe(mq); observers.push(vio);
    } else gls.forEach(function(el){el.classList.add('seen');});

    /* accordion */
    var items=d.querySelectorAll('.svc');
    items.forEach(function(item){
      setItem(item,item.classList.contains('open'));
      item.querySelector('.svc-btn').addEventListener('click',function(){setItem(item,!item.classList.contains('open'));});
    });
    d.querySelectorAll('[data-expand]').forEach(function(b){
      b.addEventListener('click',function(){var all=b.getAttribute('data-expand')==='all';items.forEach(function(it){setItem(it,all);});});
    });
    openHash();

    /* forms tabs */
    var ftabs=d.querySelectorAll('[data-ftab]');
    ftabs.forEach(function(t){t.addEventListener('click',function(){
      ftabs.forEach(function(x){var on=x===t;x.classList.toggle('on',on);x.setAttribute('aria-selected',on);});
      d.querySelectorAll('[data-fpanel]').forEach(function(pn){pn.classList.toggle('on',pn.getAttribute('data-fpanel')===t.getAttribute('data-ftab'));});
    });});

    /* figures count up once, when first seen */
    var nums=d.querySelectorAll('[data-count]');
    if(nums.length&&'IntersectionObserver' in window&&!reduce){
      var cio=new IntersectionObserver(function(es){es.forEach(function(en){
        if(!en.isIntersecting) return; cio.unobserve(en.target);
        var el=en.target, to=+el.getAttribute('data-count'), t0=null, dur=1400+Math.min(to,200)*4;
        function step(t){ if(!t0) t0=t; var k=Math.min(1,(t-t0)/dur); k=1-Math.pow(1-k,4); el.textContent=Math.round(to*k); if(k<1) requestAnimationFrame(step); }
        el.textContent='0'; requestAnimationFrame(step);
      });},{threshold:.6});
      nums.forEach(function(el){cio.observe(el);}); observers.push(cio);
    }

    calendar();
    d.querySelectorAll('[data-year]').forEach(function(el){el.textContent=new Date().getFullYear();});
    lastY=window.scrollY; onScroll();
  }
  window.BTP={init:init};
  init();
})();
