(()=>{const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
document.documentElement.classList.add('js');
/* intro: once per session */
const intro=$('.intro');if(intro){let seen=false;try{seen=sessionStorage.getItem('sm-intro')}catch(e){}
if(seen||RM){intro.remove()}else{try{sessionStorage.setItem('sm-intro','1')}catch(e){}const end=()=>{intro.classList.add('gone');setTimeout(()=>intro.remove(),700);document.removeEventListener('keydown',k)};const k=e=>{if(e.key==='Escape'||e.key==='Enter'||e.key===' ')end()};intro.addEventListener('click',end);document.addEventListener('keydown',k);setTimeout(end,3300)}}
/* header + meter */
const hdr=$('.hdr'),meter=$('.meter');const onS=()=>{const y=scrollY;hdr&&hdr.classList.toggle('solid',y>30);if(meter){const h=document.documentElement.scrollHeight-innerHeight;meter.style.setProperty('--p',h>0?Math.min(1,y/h):0)}tl()};
/* mobile nav */
const bg=$('.burger'),mn=$('.mnav');if(bg&&mn){const close=()=>{mn.classList.remove('open');bg.setAttribute('aria-expanded','false');document.body.style.overflow=''};bg.addEventListener('click',()=>{const o=!mn.classList.contains('open');mn.classList.toggle('open',o);bg.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':'';if(o)$('a',mn).focus()});$('.x',mn).addEventListener('click',()=>{close();bg.focus()});$$('a',mn).forEach(a=>a.addEventListener('click',close));document.addEventListener('keydown',e=>{if(e.key==='Escape'&&mn.classList.contains('open')){close();bg.focus()}})}
/* split headings */
$$('.split-h').forEach(h=>{let i=0;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const f=document.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.append(t);return}const w=document.createElement('span');w.className='w';const s=document.createElement('span');s.style.setProperty('--i',i++);s.textContent=t;w.append(s);f.append(w)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('sr'))walk(c)})};walk(h)});
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);if(e.target.dataset.odo!==undefined)odo(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.08});
$$('[data-r],.split-h,.pass,[data-odo]').forEach(el=>RM?(el.classList.add('in'),el.dataset.odo!==undefined&&odo(el)):io.observe(el));
/* odometer */
function odo(el){$$('.col',el).forEach(c=>{const v=+c.dataset.v;c.style.transform=`translateY(-${(v+10)*5}%)`})}
$$('[data-odo] .col').forEach(c=>{let h='';for(let k=0;k<2;k++)for(let n=0;n<10;n++)h+=`<span>${n}</span>`;c.innerHTML=h;c.setAttribute('aria-hidden','true')});
/* timeline rail */
const rails=$$('.tl');function tl(){rails.forEach(t=>{const r=t.getBoundingClientRect(),v=Math.min(1,Math.max(0,(innerHeight*.75-r.top)/r.height));t.querySelector('.rail').style.setProperty('--t',RM?1:v)})}
addEventListener('scroll',onS,{passive:true});addEventListener('resize',onS);onS();
/* magnetic buttons */
if(!RM&&matchMedia('(hover:hover) and (pointer:fine)').matches)$$('.btn.mag').forEach(b=>{b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.22}px,${(e.clientY-r.top-r.height/2)*.3}px)`});b.addEventListener('pointerleave',()=>b.style.transform='')});
/* parallax */
const par=$$('[data-par]');if(!RM&&par.length){const f=()=>{par.forEach(p=>{const r=p.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;p.style.transform=`translateY(${(r.top+r.height/2-innerHeight/2)*-(+p.dataset.par||.08)}px)`});requestAnimationFrame(f)};requestAnimationFrame(f)}
/* rig hotspots */
$$('[data-rig]').forEach(rig=>{const pins=$$('.pin',rig),items=$$('.riglist button',rig),cap=$('.rigcap',rig);let auto=null,cur=-1;const set=(i,user)=>{cur=i;pins.forEach((p,k)=>p.setAttribute('aria-pressed',k===i));items.forEach((p,k)=>p.setAttribute('aria-pressed',k===i));if(cap)cap.textContent=items[i].querySelector('b').textContent;if(user&&auto){clearInterval(auto);auto=null}};
pins.forEach((p,i)=>p.addEventListener('click',()=>set(i,1)));items.forEach((p,i)=>p.addEventListener('click',()=>set(i,1)));set(0);
if(!RM){const vio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&!auto&&cur!==-2)auto=setInterval(()=>set((cur+1)%items.length),3200);else if(!e.isIntersecting&&auto){clearInterval(auto);auto=null}}));vio.observe(rig);rig.addEventListener('pointerdown',()=>{cur=cur;if(auto){clearInterval(auto);auto=null}cur>=0&&(rig.dataset.user=1)})}});
/* lawn game */
const box=$('.lawnbox');if(box){const cv=$('canvas',box),cx=cv.getContext('2d'),mw=$('.mw',box),bar=$('.gauge .bar i'),pct=$('.gauge b'),done=$('.lawn-done'),auto=$('#automow');let W,H,dpr,G=24,cells,cut=0,last=null,running=false,raf;
const tall=document.createElement('canvas');
function grass(){tall.width=W;tall.height=H;const t=tall.getContext('2d');t.fillStyle='#2d5c1c';t.fillRect(0,0,W,H);let s=1;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;const n=Math.round(W*H/90);for(let i=0;i<n;i++){const x=rnd()*W,y=rnd()*H,l=(10+rnd()*18)*dpr;t.strokeStyle=`hsl(${95+rnd()*25},${45+rnd()*20}%,${18+rnd()*22}%)`;t.lineWidth=(1+rnd()*1.4)*dpr;t.beginPath();t.moveTo(x,y);t.quadraticCurveTo(x+(rnd()-.5)*8*dpr,y-l*.6,x+(rnd()-.5)*12*dpr,y-l);t.stroke()}
for(let i=0;i<14;i++){const x=rnd()*W,y=rnd()*H;t.fillStyle=rnd()>.5?'rgba(246,195,91,.85)':'rgba(255,255,255,.8)';t.beginPath();t.arc(x,y,2.6*dpr,0,7);t.fill()}}
function size(){const r=box.getBoundingClientRect();dpr=Math.min(2,devicePixelRatio||1);W=cv.width=Math.round(r.width*dpr);H=cv.height=Math.round(r.height*dpr);grass();cx.drawImage(tall,0,0);cells=new Uint8Array(G*G);cut=0;upd();if(RM)mowAll(true)}
function upd(){const v=Math.round(cut/(G*G)*100);bar.parentElement.style.setProperty('--v',v+'%');bar.style.width=v+'%';pct.textContent=v+'%';if(v>=55&&!done.dataset.shown){done.dataset.shown=1;done.textContent='Looking sharp. Now picture the whole yard \u2014 that\u2019s Doug\u2019s job.'}}
const deck=()=>Math.max(30,W/11);
function stroke(a,b){const dx=b.x-a.x,dy=b.y-a.y;if(!dx&&!dy)return;const hz=Math.abs(dx)>=Math.abs(dy),light=hz?dx>0:dy>0;const w=deck();cx.save();cx.lineCap='square';cx.lineWidth=w;cx.strokeStyle=light?'#86C447':'#5B9A2E';cx.beginPath();cx.moveTo(a.x,a.y);cx.lineTo(b.x,b.y);cx.stroke();cx.lineCap='butt';cx.globalAlpha=.09;cx.lineWidth=w*.08;cx.strokeStyle='#fff';const nx=hz?0:1,ny=hz?1:0;for(const o of[-.32,0,.32]){cx.beginPath();cx.moveTo(a.x+nx*w*o,a.y+ny*w*o);cx.lineTo(b.x+nx*w*o,b.y+ny*w*o);cx.stroke()}cx.restore();
const steps=Math.ceil(Math.hypot(dx,dy)/(W/G/2))+1;for(let i=0;i<=steps;i++){const x=a.x+dx*i/steps,y=a.y+dy*i/steps;for(const o of[-.4,0,.4]){const px=x+(hz?0:w*o),py=y+(hz?w*o:0),gx=Math.floor(px/W*G),gy=Math.floor(py/H*G);if(gx>=0&&gy>=0&&gx<G&&gy<G&&!cells[gy*G+gx]){cells[gy*G+gx]=1;cut++}}}upd()}
const pos=e=>{const r=cv.getBoundingClientRect();return{x:(e.clientX-r.left)*dpr,y:(e.clientY-r.top)*dpr,cx:e.clientX-r.left,cy:e.clientY-r.top}};
cv.addEventListener('pointerdown',e=>{if(running)return;cv.setPointerCapture(e.pointerId);last=pos(e);box.classList.add('used','drag');mw.style.transform=`translate(${last.cx}px,${last.cy}px)`});
cv.addEventListener('pointermove',e=>{if(!last)return;const p=pos(e);stroke(last,p);const ang=Math.atan2(p.y-last.y,p.x-last.x);mw.style.transform=`translate(${p.cx}px,${p.cy}px) rotate(${ang}rad)`;last=p});
const up=()=>{last=null;box.classList.remove('drag')};cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
function mowAll(instant){const w=deck();const rows=[];for(let y=w/2;y<H+w/2;y+=w)rows.push(y);box.classList.add('used');if(instant){rows.forEach((y,i)=>stroke(i%2?{x:W+10,y}:{x:-10,y},i%2?{x:-10,y}:{x:W+10,y}));cells.fill(1);cut=G*G;upd();return}running=true;let i=0,x=-10;const sp=W/26;const f=()=>{const y=rows[i],dir=i%2?-1:1;const nx=x+sp*dir;stroke({x,y},{x:nx,y});x=nx;if((dir>0&&x>W+10)||(dir<0&&x<-10)){i++;x=i%2?W+10:-10}if(i<rows.length)raf=requestAnimationFrame(f);else{running=false;cells.fill(1);cut=G*G;upd()}};f()}
auto&&auto.addEventListener('click',()=>{if(running)return;cx.drawImage(tall,0,0);cells.fill(0);cut=0;mowAll(RM)});
$('#resetmow')&&$('#resetmow').addEventListener('click',()=>{cancelAnimationFrame(raf);running=false;cx.drawImage(tall,0,0);cells.fill(0);cut=0;done.textContent='';delete done.dataset.shown;box.classList.remove('used');upd()});
size();let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{if(Math.abs(box.getBoundingClientRect().width*dpr-W)>4)size()},200)})}
/* yard ticket form */
const form=$('#ticket');if(form){const pv=$('.preview',form);const build=()=>{const fd=new FormData(form);const sv=fd.getAll('service'),part=fd.get('yard')||'';const L=[`Hi Doug,`,``,`I'd like a quote from Simple Man Lawn Care.`,``,`Services: ${sv.length?sv.join(', '):'(not sure yet)'}`,`Yard: ${part||'(not sure)'}`,`Name: ${fd.get('name')||''}`,`Phone: ${fd.get('phone')||''}`,`Address: ${fd.get('address')||''}`];const n=(fd.get('notes')||'').trim();if(n)L.push('',`Notes: ${n}`);L.push('','Thanks!');return L.join('\n')};const up=()=>{pv.textContent=build()};form.addEventListener('input',up);form.addEventListener('change',up);up();
const q=new URLSearchParams(location.search).get('service');if(q)$$('input[name=service]',form).forEach(i=>{if(i.dataset.k===q){i.checked=true;up()}});
form.addEventListener('submit',e=>{e.preventDefault();const fd=new FormData(form);location.href=`mailto:simplemanlawncarellc@gmail.com?subject=${encodeURIComponent('Yard quote request'+(fd.get('address')?' \u2013 '+fd.get('address'):''))}&body=${encodeURIComponent(build())}`})}
/* demo pill */
const pill=$('.pill');if(pill){try{if(sessionStorage.getItem('sm-pill'))pill.remove()}catch(e){}$('button',pill)&&$('button',pill).addEventListener('click',()=>{pill.remove();try{sessionStorage.setItem('sm-pill','1')}catch(e){}})}
/* easter egg: type "mow" */
let buf='';addEventListener('keydown',e=>{if(e.target.closest('input,textarea'))return;buf=(buf+e.key.toLowerCase()).slice(-3);if(buf==='mow'&&!RM){const s=document.createElement('div');s.className='eggstripe';const m=document.createElement('div');m.className='egg';m.innerHTML=$('#mowersvg')?$('#mowersvg').innerHTML:'';document.body.append(s,m);requestAnimationFrame(()=>{s.classList.add('go');m.classList.add('go')});setTimeout(()=>{s.remove();m.remove()},6200)}});
})();
document.querySelectorAll('.edgecmp').forEach(c=>{const r=c.querySelector('input');const f=()=>c.style.setProperty('--x',r.value+'%');r.addEventListener('input',f);f()});
