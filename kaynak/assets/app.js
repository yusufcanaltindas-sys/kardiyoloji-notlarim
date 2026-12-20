/*AV3*/
'use strict';
var $=function(i){return document.getElementById(i)},N=window.Native,IMG='img/';
function loadRemote(){if(!N||!N.remote)return false;try{var s=N.remote();if(!s)return false;var bv=CVER;(0,eval)(s);if(CVER<bv){(0,eval)(N.bundled());IMG='img/';return false}IMG=N.remoteDir()+'img/';return true}catch(e){return false}}
loadRemote();
var store={save:function(k,v){v=JSON.stringify(v);var ok=true;if(N)ok=N.save(k,v);else try{localStorage.setItem(k,v)}catch(e){ok=false}if(!ok)toast('Kaydedilemedi. Cihazda yer açmayı dene.')},
load:function(k){try{var v=N?N.load(k):localStorage.getItem(k);return v?JSON.parse(v):null}catch(e){return null}}};
var S=Object.assign({fs:17,dark:false,topic:TOPICS[0].id,pos:{},penOnly:false,hc:'y',uc:'r',pc:'#e0303a',pw:3},store.load('settings')||{});
var A={},T,tool='read',undo=[],blocks=[],bmap={},uid=function(){return Date.now().toString(36)+Math.random().toString(36).slice(2,6)};
var sc=$('sc'),art=$('art');
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function toast(m){var t=$('toast');t.textContent=m;t.classList.add('on');clearTimeout(toast.t);toast.t=setTimeout(function(){t.classList.remove('on')},2400)}
function saveS(){store.save('settings',S)}
function ann(id){if(!A[id])A[id]=Object.assign({hl:[],ink:[],notes:[],free:''},store.load('ann_'+id)||{});return A[id]}
function saveA(){store.save('ann_'+T.id,ann(T.id))}
function snap(){undo.push(JSON.stringify(ann(T.id)));if(undo.length>40)undo.shift()}
function textOf(html){var d=document.createElement('div');d.innerHTML=html;return d}

/* içerik güncellenince eski işaretleri en yakın paragrafa taşı */
function grams(s){var o={},n=0;s=s.toLowerCase();for(var i=0;i<s.length-1;i++){o[s.substr(i,2)]=1}for(var k in o)n++;return{o:o,n:n}}
function sim(a,b){var A1=grams(a),B1=grams(b),c=0;for(var k in A1.o)if(B1.o[k])c++;return 2*c/((A1.n+B1.n)||1)}
function remap(){var a=ann(T.id),ch=false,cache={};function find(x){if(bmap[x.b]||!x.q)return;if(!(x.b in cache)){var best=null,bs=.6;blocks.forEach(function(b){var s=sim(x.q,b.txt);if(s>bs){bs=s;best=b}});cache[x.b]=best}
 var n=cache[x.b];if(!n)return;if(x.s!=null){var q=x.q.slice(x.s,x.e),i=n.txt.indexOf(q);if(i<0)return;x.s=i;x.e=i+q.length}x.b=n.id;x.q=n.txt;ch=true}
 a.hl.forEach(find);a.ink.forEach(find);a.notes.forEach(find);if(ch)saveA()}

function open(id,jump){T=TOPICS.filter(function(t){return t.id==id})[0]||TOPICS[0];S.topic=T.id;undo=[];$('ttl').textContent=T.t;
 var h='<div class="title">'+esc(T.t)+'</div>';T.s.forEach(function(s){h+='<section id="'+s.id+'"'+(s.exam?' class="exam"':'')+'>'+s.html.replace(/src="img\//g,'src="'+IMG)+'<svg class="ink"></svg></section>'});
 h+='<div class="free"><label for="free">Bu konuyla ilgili kendi notum</label><textarea id="free" placeholder="Hocanın sorduğu sorular, ek bilgiler..."></textarea></div>';
 art.innerHTML=h;blocks=[];bmap={};art.querySelectorAll('[data-b]').forEach(function(e,i){var b={id:e.dataset.b,el:e,html:e.innerHTML,txt:e.textContent,i:i,svg:e.closest('section').querySelector('svg.ink')};e._b=b;blocks.push(b);bmap[b.id]=b});
 remap();var f=$('free');f.value=ann(T.id).free;grow(f);f.oninput=function(){ann(T.id).free=f.value;grow(f);clearTimeout(f.t);var t=T.id;f.t=setTimeout(function(){store.save('ann_'+t,ann(t))},300)};
 f.onblur=function(){saveA()};
 renderAll();saveS();drawList();if(jump)requestAnimationFrame(function(){go(jump)});else sc.scrollTop=S.pos[T.id]||0}
function grow(f){f.style.height='auto';f.style.height=Math.max(130,f.scrollHeight+4)+'px'}
function go(id){var e=bmap[id]?bmap[id].el:$(id);if(!e)return;sc.scrollTop+=e.getBoundingClientRect().top-sc.getBoundingClientRect().top-12;if(bmap[id]){e.classList.remove('flash');void e.offsetWidth;e.classList.add('flash')}}

function paintBlock(b,extra){var l=ann(T.id).hl.filter(function(x){return x.b==b.id});if(extra)l=l.concat(extra);b.el.innerHTML=b.html;
 l.forEach(function(h){var w=document.createTreeWalker(b.el,4),n,p=0,list=[];while(n=w.nextNode()){list.push([n,p]);p+=n.length}
  list.forEach(function(x){var n=x[0],a=Math.max(h.s,x[1])-x[1],z=Math.min(h.e,x[1]+n.length)-x[1];if(a>=z)return;if(z<n.length)n.splitText(z);if(a)n=n.splitText(a);var m=document.createElement('mark');m.className=h.t+' '+h.c;m.dataset.id=h.id;n.parentNode.insertBefore(m,n);m.appendChild(n)})})}
function paintNotes(){art.querySelectorAll('.note').forEach(function(n){n.remove()});ann(T.id).notes.forEach(function(n){var b=bmap[n.b];if(!b)return;var d=document.createElement('button');d.className='note';d.textContent=n.text;d.onclick=function(){if(tool=='read'||tool=='note')editNote(b,n)};b.el.insertAdjacentElement('afterend',d)})}
function path(pts,b,br,sr,w,h){var kx=w?br.width/w:1,ky=h?br.height/h:1,ox=br.left-sr.left,oy=br.top-sr.top,d='';
 var P=pts.map(function(p){return[ox+p[0]*kx,oy+p[1]*ky]});d='M'+P[0][0].toFixed(1)+' '+P[0][1].toFixed(1);if(P.length==1)return d+'l.1 .1';
 for(var i=1;i<P.length-1;i++)d+='Q'+P[i][0].toFixed(1)+' '+P[i][1].toFixed(1)+' '+((P[i][0]+P[i+1][0])/2).toFixed(1)+' '+((P[i][1]+P[i+1][1])/2).toFixed(1);var z=P[P.length-1];return d+'L'+z[0].toFixed(1)+' '+z[1].toFixed(1)}
var NS='http://www.w3.org/2000/svg';
function mk(svg,d,c,w){var p=document.createElementNS(NS,'path');p.setAttribute('d',d);p.setAttribute('fill','none');p.setAttribute('stroke',c=='tx'?'var(--tx)':c);p.setAttribute('stroke-width',w);p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-linejoin','round');svg.appendChild(p);return p}
function paintInk(){art.querySelectorAll('svg.ink').forEach(function(s){s.textContent=''});ann(T.id).ink.forEach(function(k){var b=bmap[k.b];if(!b)return;mk(b.svg,path(k.p,b,b.el.getBoundingClientRect(),b.svg.getBoundingClientRect(),k.w,k.h),k.c,k.sw)})}
function renderAll(){blocks.forEach(function(b){paintBlock(b)});paintNotes();paintInk()}
var lw=0;new ResizeObserver(function(){if(art.clientWidth!=lw){lw=art.clientWidth;paintInk()}}).observe(art);

/* araçlar */
var IC={read:'<path d="M4 5c3-1.500 6-1 8 1 2-2 5-2.500 8-1v13c-3-1.500-6-1-8 1-2-2-5-2.500-8-1zM12 6v13"/>',hl:'<path d="M9 15l-3 3 1 2H4M9 15l8-11 4 3-8 11zM9 15l4 3"/>',ul:'<path d="M7 4v7a5 5 0 0010 0V4M5 20h14"/>',pen:'<path d="M4 20l1-5L16 4l4 4L9 19z"/>',er:'<path d="M8 20l-5-5L14 4l7 7-9 9zM9 9l7 7M8 20h12"/>',note:'<path d="M5 4h14v11l-5 5H5zM14 20v-5h5M8 9h8M8 13h4"/>',undo:'<path d="M8 5L4 9l4 4M4 9h10a5 5 0 010 10h-4"/>'};
[['read','Oku'],['hl','Fosforlu'],['ul','Altını çiz'],['pen','Kalem'],['er','Silgi'],['note','Not'],['undo','Geri al']].forEach(function(t){var b=document.createElement('button');b.id='t_'+t[0];b.innerHTML='<svg class="i">'+IC[t[0]]+'</svg>'+t[1];b.onclick=function(){if(t[0]=='undo')doUndo();else setTool(t[0])};$('tools').appendChild(b)});
function doUndo(){if(!undo.length)return toast('Geri alınacak bir şey yok');var free=ann(T.id).free;A[T.id]=JSON.parse(undo.pop());A[T.id].free=free;saveA();renderAll()}
var HC=[['y','Sarı','#ffe34d'],['g','Yeşil','#a8ec9a'],['p','Pembe','#ffb3d4'],['b','Mavi','#a5d8ff']],UC=[['r','Kırmızı','#e0303a'],['n','Mavi','#3563d6'],['t','Yeşil','#16915a'],['k','Siyah','var(--tx)']],PC=[['#e0303a','Kırmızı'],['#3563d6','Mavi'],['#16915a','Yeşil'],['tx','Siyah']];
function setTool(t){tool=t;['read','hl','ul','pen','er','note'].forEach(function(x){$('t_'+x).classList.toggle('on',x==t);$('t_'+x).setAttribute('aria-pressed',x==t)});
 sc.classList.toggle('tool',t=='hl'||t=='ul'||t=='pen'||t=='er');var o=$('opt');o.innerHTML='';o.classList.toggle('on',t!='read');
 function sw(c,n,on,f,cls,st){var b=document.createElement('button');b.className='sw '+(cls||'')+(on?' on':'');b.setAttribute('aria-label',n);b.innerHTML='<i style="'+(st||'background:'+c)+'"></i>';b.onclick=function(){f();saveS();setTool(t)};o.appendChild(b)}
 function sep(){var d=document.createElement('div');d.className='sep';o.appendChild(d)}function txt(s){var d=document.createElement('span');d.textContent=s;o.appendChild(d)}
 if(t=='hl')HC.forEach(function(c){sw(c[2],c[1],S.hc==c[0],function(){S.hc=c[0]})});
 if(t=='ul')UC.forEach(function(c){sw(c[2],c[1],S.uc==c[0],function(){S.uc=c[0]})});
 if(t=='pen'){PC.forEach(function(c){sw(c[0]=='tx'?'var(--tx)':c[0],c[1],S.pc==c[0],function(){S.pc=c[0]})});sep();[2,3,6].forEach(function(w,i){sw('',['İnce','Orta','Kalın'][i],S.pw==w,function(){S.pw=w},'w','width:'+(w*2+3)+'px;height:'+(w*2+3)+'px')})}
 if(t=='note')txt('Not eklemek istediğin satıra dokun');if(t=='er')txt('Silmek istediğin çizginin üstünden geç');
 if(t!='read'&&t!='note'){sep();var b=document.createElement('button');b.className='chip'+(S.penOnly?' on':'');b.textContent='Yalnız kalemle çiz';b.setAttribute('aria-pressed',S.penOnly);b.onclick=function(){S.penOnly=!S.penOnly;saveS();setTool(t);toast(S.penOnly?'Tablet kalemi çizer, parmak kaydırır':'Tek parmak çizer, iki parmak kaydırır')};o.appendChild(b)}
 if(sc.classList.contains('tool')&&!S.hint){S.hint=1;saveS();toast('Tek parmakla çiz, iki parmakla kaydır')}}

/* dokunma */
var ptr={},act=null,vel=0,raf=0;
function caret(x,y){var r=document.caretRangeFromPoint(x,y);if(!r)return null;var n=r.startContainer,e=n.nodeType==3?n.parentElement:n,b=e&&e.closest&&e.closest('[data-b]');if(!b||!b._b)return null;b=b._b;if(n.nodeType!=3)return null;var w=document.createTreeWalker(b.el,4),m,p=0;while(m=w.nextNode()){if(m==n)break;p+=m.length}return{b:b,o:p+r.startOffset}}
function ranges(a,z){if(a.b.i>z.b.i||(a.b==z.b&&a.o>z.o)){var t=a;a=z;z=t}var L=[];for(var i=a.b.i;i<=z.b.i;i++){var b=blocks[i],t=b.txt,s=i==a.b.i?a.o:0,e=i==z.b.i?z.o:t.length;while(s>0&&/\S/.test(t[s-1]||' '))s--;while(e<t.length&&/\S/.test(t[e]))e++;while(s<e&&/\s/.test(t[s]))s++;while(e>s&&/\s/.test(t[e-1]))e--;if(e>s)L.push({b:b,s:s,e:e})}return L}
function nearest(y){var best=null,d=1e9;blocks.forEach(function(b){var r=b.el.getBoundingClientRect(),q=y<r.top?r.top-y:y>r.bottom?y-r.bottom:0;if(q<d){d=q;best=b}});return best}
function previewClear(){(act.L||[]).forEach(function(r){paintBlock(r.b)})}
function erase(x,y){var a=ann(T.id),hit=false,e=document.elementFromPoint(x,y),m=e&&e.closest('mark');if(m){a.hl=a.hl.filter(function(h){return h.id!=m.dataset.id});hit=true}
 var n=a.ink.length;a.ink=a.ink.filter(function(k){var b=bmap[k.b];if(!b)return true;var r=b.el.getBoundingClientRect(),kx=k.w?r.width/k.w:1,ky=k.h?r.height/k.h:1;for(var i=0;i<k.p.length;i++){var px=r.left+k.p[i][0]*kx,py=r.top+k.p[i][1]*ky,dx=px-x,dy=py-y;if(dx*dx+dy*dy<196)return false;if(i){var qx=r.left+k.p[i-1][0]*kx,qy=r.top+k.p[i-1][1]*ky,vx=px-qx,vy=py-qy,l=vx*vx+vy*vy,t=l?Math.max(0,Math.min(1,((x-qx)*vx+(y-qy)*vy)/l)):0;dx=qx+t*vx-x;dy=qy+t*vy-y;if(dx*dx+dy*dy<196)return false}}return true});
 if(hit)renderAll();else if(n!=a.ink.length)paintInk();if(hit||n!=a.ink.length)act.ch=true}
function cancel(){if(!act)return;if(act.live)act.live.remove();previewClear();if(act.k=='er'){if(act.ch)saveA();else undo.pop()}act=null}
sc.addEventListener('pointerdown',function(e){if(!sc.classList.contains('tool')||e.target.closest('.free'))return;cancelAnimationFrame(raf);
 var ns=false;try{ns=!!(N&&N.side&&N.side())}catch(_){}var side=e.pointerType=='pen'&&(e.button==2||e.button==5||(e.buttons&34)>0||ns);
 if(e.pointerType=='pen'&&!S.penOnly&&!S.penSeen){S.penOnly=true;S.penSeen=1;saveS();setTool(tool);toast('Tablet kalemi algılandı: kalem çizer, parmak kaydırır')}
 if(e.pointerType!='pen'&&act&&act.type=='pen')return;
 ptr[e.pointerId]={x:e.clientX,y:e.clientY,type:e.pointerType};try{sc.setPointerCapture(e.pointerId)}catch(_){}
 var ids=Object.keys(ptr);if(e.pointerType!='pen'&&(ids.length>1||S.penOnly&&e.pointerType=='touch')){cancel();vel=0;return}
 if(e.button>0&&!side)return;
 act={id:e.pointerId,k:side?'er':tool,type:e.pointerType,x:e.clientX,y:e.clientY};
 if(act.k=='hl'||act.k=='ul')act.a=caret(e.clientX,e.clientY);
 if(act.k=='pen'){var b=nearest(e.clientY),r=b.el.getBoundingClientRect();act.b=b;act.p=[[+(e.clientX-r.left).toFixed(1),+(e.clientY-r.top).toFixed(1)]];act.live=mk(b.svg,'M0 0',S.pc,S.pw);draw()}
 if(act.k=='er'){snap();erase(e.clientX,e.clientY)}});
sc.addEventListener('contextmenu',function(e){if(sc.classList.contains('tool')&&(e.pointerType=='pen'||Object.keys(ptr).some(function(k){return ptr[k].type=='pen'})))e.preventDefault()});
function draw(){act.live.setAttribute('d',path(act.p,act.b,act.b.el.getBoundingClientRect(),act.b.svg.getBoundingClientRect()))}
sc.addEventListener('pointermove',function(e){var q=ptr[e.pointerId];if(!q)return;
 if(act&&act.id==e.pointerId){
  if(act.k=='pen'){var r=act.b.el.getBoundingClientRect(),ev=e.getCoalescedEvents?e.getCoalescedEvents():[e];if(!ev.length)ev=[e];ev.forEach(function(v){var l=act.p[act.p.length-1],x=v.clientX-r.left,y=v.clientY-r.top;if(Math.abs(x-l[0])+Math.abs(y-l[1])>1.5)act.p.push([+x.toFixed(1),+y.toFixed(1)])});draw()}
  else if(act.k=='er')erase(e.clientX,e.clientY);
  else{if(!act.a)act.a=caret(e.clientX,e.clientY);var z=caret(e.clientX,e.clientY);if(act.a&&z&&Math.abs(e.clientX-act.x)+Math.abs(e.clientY-act.y)>6){previewClear();act.L=ranges(act.a,z);act.L.forEach(function(r){paintBlock(r.b,[{id:'x',s:r.s,e:r.e,t:act.k=='hl'?'h':'u',c:act.k=='hl'?S.hc:S.uc}])})}}
 }else if(!act&&q.type!='pen'){var n=Object.keys(ptr).length,dy=(q.y-e.clientY)/n;sc.scrollTop+=dy;vel=dy*.7+vel*.3}
 q.x=e.clientX;q.y=e.clientY});
function up(e){var q=ptr[e.pointerId];if(!q)return;delete ptr[e.pointerId];
 if(act&&act.id==e.pointerId){if(e.type=='pointercancel'){cancel();return}var a=ann(T.id),c=act;
  if(c.k=='pen'){var r=c.b.el.getBoundingClientRect();snap();a.ink.push({id:uid(),b:c.b.id,q:c.b.txt,w:+r.width.toFixed(1),h:+r.height.toFixed(1),p:c.p,c:S.pc,sw:S.pw});saveA()}
  else if(c.k=='er'){if(c.ch)saveA();else undo.pop()}
  else if(c.L&&c.L.length){snap();var t=c.k=='hl'?'h':'u',col=c.k=='hl'?S.hc:S.uc;c.L.forEach(function(r){var s=r.s,z=r.e,rest=[];
    a.hl.forEach(function(h){if(h.b!=r.b.id||h.t!=t||h.e<=s||h.s>=z){rest.push(h);return}if(h.c==col){s=Math.min(s,h.s);z=Math.max(z,h.e);return}
     if(h.s<s)rest.push(Object.assign({},h,{id:uid(),e:s}));if(h.e>z)rest.push(Object.assign({},h,{id:uid(),s:z}))});
    rest.push({id:uid(),b:r.b.id,q:r.b.txt,s:s,e:z,t:t,c:col,at:Date.now()});a.hl=rest;paintBlock(r.b)});saveA()}
  act=null;return}
 if(!act&&!Object.keys(ptr).length&&Math.abs(vel)>1.5){(function f(){sc.scrollTop+=vel;vel*=.95;if(Math.abs(vel)>.4)raf=requestAnimationFrame(f)})()}}
sc.addEventListener('pointerup',up);sc.addEventListener('pointercancel',up);
art.addEventListener('click',function(e){if(tool!='note'||e.target.closest('.note,.free'))return;var b=e.target.closest('[data-b]');b=b?b._b:nearest(e.clientY);if(b){e.preventDefault();editNote(b,ann(T.id).notes.filter(function(n){return n.b==b.id})[0])}});
sc.addEventListener('scroll',function(){S.pos[T.id]=sc.scrollTop;clearTimeout(sc.t);sc.t=setTimeout(saveS,500)});

/* not penceresi */
var cur;function editNote(b,n){cur={b:b,n:n};$('nq').textContent=b.txt;$('nt').value=n?n.text:'';$('nDel').style.display=n?'':'none';$('dNote').classList.add('on');$('nt').focus()}
function closeN(){$('dNote').classList.remove('on');document.activeElement&&document.activeElement.blur()}
$('nX').onclick=closeN;
$('nOk').onclick=function(){var v=$('nt').value.trim(),a=ann(T.id);if(v||cur.n){snap();if(!v)a.notes=a.notes.filter(function(x){return x.id!=cur.n.id});else if(cur.n){a.notes.forEach(function(x){if(x.id==cur.n.id)x.text=v})}else a.notes.push({id:uid(),b:cur.b.id,q:cur.b.txt,text:v,at:Date.now()});saveA();paintNotes();paintInk()}closeN()};
$('nDel').onclick=function(){snap();var a=ann(T.id);a.notes=a.notes.filter(function(x){return x.id!=cur.n.id});saveA();paintNotes();paintInk();closeN();toast('Not silindi. Geri al ile döndürebilirsin')};

/* menü ve arama */
var opened={};
function drawList(){var q=$('q').value.trim(),L=$('list');L.innerHTML='';var low=function(s){return s.toLocaleLowerCase('tr')};
 if(q.length>1){var n=0;TOPICS.forEach(function(t){t.s.forEach(function(s){textOf(s.html).querySelectorAll('[data-b]').forEach(function(e){var x=e.textContent,i=low(x).indexOf(low(q));if(i<0||n>=80)return;n++;var b=document.createElement('button');b.className='hit';var a=Math.max(0,i-50);b.innerHTML='<small>'+esc(t.t+', '+s.t)+'</small>'+(a?'…':'')+esc(x.slice(a,i))+'<b>'+esc(x.substr(i,q.length))+'</b>'+esc(x.substr(i+q.length,90));b.onclick=function(){jump(t.id,e.dataset.b)};L.appendChild(b)})})});if(!n)L.innerHTML='<div class="empty">Sonuç yok. Daha kısa bir kelime dene.</div>';return}
 var g='';TOPICS.forEach(function(t){if(t.g!=g){g=t.g;var d=document.createElement('div');d.className='grp';d.textContent=g;L.appendChild(d)}
  var o=!!opened[t.id],b=document.createElement('button');b.className='tp'+(o?' open':'')+(T&&t.id==T.id?' cur':'');b.setAttribute('aria-expanded',!!o);b.innerHTML='<span>'+esc(t.t)+'</span><svg class="i"><path d="M7 4l7 6-7 6"/></svg>';b.onclick=function(){opened={};opened[t.id]=!o;drawList()};L.appendChild(b);
  var u=document.createElement('div');u.className='sub'+(o?' open':'');t.s.forEach(function(s){var c=document.createElement('button');c.textContent=s.t;c.onclick=function(){jump(t.id,s.id)};u.appendChild(c)});L.appendChild(u)})}
function jump(t,id){closeAll();if(t==T.id)go(id);else open(t,id)}
$('q').oninput=drawList;
function closeAll(){$('dr').classList.remove('on');$('shade').classList.remove('on');document.querySelectorAll('.dlg').forEach(function(d){d.classList.remove('on')});$('q').blur()}
$('menu').onclick=function(){opened={};$('q').value='';drawList();$('dr').classList.add('on');$('shade').classList.add('on')};$('shade').onclick=closeAll;
$('aX').onclick=$('sX').onclick=closeAll;
$('bAll').onclick=function(){var L=$('all');L.innerHTML='';TOPICS.forEach(function(t){var a=ann(t.id),I=a.notes.map(function(n){return{b:n.b,h:'<mark class="h y">'+esc(n.text)+'</mark><br>'+esc(n.q.slice(0,90)),k:'Not'}}).concat(a.hl.map(function(h){return{b:h.b,h:'<mark class="'+h.t+' '+h.c+'">'+esc(h.q.slice(h.s,h.e))+'</mark>',k:h.t=='h'?'Fosforlu':'Altı çizili'}}));if(a.free.trim())I.push({b:'free',h:esc(a.free.slice(0,200)),k:'Kendi notum'});
  if(!I.length)return;var d=document.createElement('div');d.className='grp';d.textContent=t.t;L.appendChild(d);I.forEach(function(i){var b=document.createElement('button');b.className='hit';b.innerHTML='<small>'+i.k+'</small>'+i.h;b.onclick=function(){jump(t.id,i.b)};L.appendChild(b)})});
 if(!L.children.length)L.innerHTML='<div class="empty">Henüz not yok. Alttaki Fosforlu, Altını çiz veya Not düğmesiyle başla; işaretlediklerin burada toplanır.</div>';$('dAll').classList.add('on')};

/* ayarlar */
function apply(){document.documentElement.style.setProperty('--fs',S.fs+'px');document.body.classList.toggle('dark',S.dark);$('dk').textContent=S.dark?'Açık':'Kapalı';$('dk').classList.toggle('on',S.dark);$('dk').setAttribute('aria-pressed',S.dark);$('bDark').setAttribute('aria-pressed',S.dark);$('bDark').innerHTML='<svg class="i">'+(S.dark?'<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6L7 7M17 17l1.400 1.400M5.600 18.400L7 17M17 7l1.400-1.400"/>':'<path d="M20 14.500A8.500 8.500 0 019.500 4 8.500 8.500 0 1020 14.500z"/>')+'</svg>'}
function font(d){S.fs=Math.max(14,Math.min(26,S.fs+d));apply();saveS();paintInk()}
$('fm').onclick=function(){font(-1)};$('fp').onclick=function(){font(1)};$('dk').onclick=$('bDark').onclick=function(){S.dark=!S.dark;apply();saveS()};
$('bSet').onclick=function(){$('dSet').classList.add('on')};
$('ex').onclick=function(){var o={app:'kardiyonotlarim',v:1,ann:{}};TOPICS.forEach(function(t){o.ann[t.id]=ann(t.id)});var s=JSON.stringify(o);if(N)N.exportFile('kardiyoloji-notlarim-yedek.json',s);else toast('Yedekleme telefonda çalışır')};
$('up').onclick=function(){if(N&&N.sync){N.sync(true);toast('Denetleniyor…')}else toast('Telefonda çalışır')};
$('im').onclick=function(){if(N)N.importFile();else toast('Geri yükleme telefonda çalışır')};
window.App={side:function(ph,x,y){var d=window.devicePixelRatio||1;x/=d;y/=d;if(ph==0){if(!sc.classList.contains('tool')||act)return;snap();act={id:-9,k:'er',type:'pen',x:x,y:y};erase(x,y);return}if(!act||act.id!=-9)return;if(ph==1){erase(x,y);return}if(act.ch)saveA();else undo.pop();act=null},updated:function(){var y=sc.scrollTop;loadRemote();open(TOPICS.some(function(t){return t.id==T.id})?T.id:TOPICS[0].id);sc.scrollTop=y;drawList();toast('Yeni notlar indirildi')},syncResult:function(m){if(m)toast(m)},importData:function(s){try{var o=JSON.parse(s);if(o.app!='kardiyonotlarim')throw 0;Object.keys(o.ann).forEach(function(k){var a=ann(k),n=o.ann[k];['hl','ink','notes'].forEach(function(p){var ids={};a[p].forEach(function(x){ids[x.id]=1});(n[p]||[]).forEach(function(x){if(!ids[x.id])a[p].push(x)})});if(n.free&&a.free.indexOf(n.free)<0)a.free=(a.free?a.free+'\n\n':'')+n.free;store.save('ann_'+k,a)});open(T.id);toast('Yedek geri yüklendi')}catch(e){toast('Bu dosya bir not yedeği değil')}},
back:function(){if(document.querySelector('.dlg.on')||$('dr').classList.contains('on'))closeAll();else if(tool!='read')setTool('read');else if(N)N.exit()}};
window.addEventListener('pagehide',saveS);document.addEventListener('visibilitychange',function(){if(document.hidden){saveS();saveA()}});
apply();open(S.topic);setTool('read');if(N&&N.sync)setTimeout(function(){N.sync(false)},800);
