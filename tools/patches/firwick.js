/* The Last Letter · Iris School 2027. The gift is a private learning activity inside a student's home. */
;(function () {
'use strict';
const core = window.__irisCore, home = document.getElementById('screen-home'), gate = document.querySelector('.access-gate');
if (!core || !home || !gate || document.getElementById('iris-firwick-style')) return;
const release = Date.parse('2027-01-01T00:00:00+03:00'), endpoint = 'api/firwick-2027.php';
const enc = new TextEncoder();
const style = document.createElement('style');
style.id = 'iris-firwick-style';
style.textContent = [
'#screen-home .fw27-mail{position:relative;display:grid;grid-template-columns:68px minmax(0,1fr) auto;gap:20px;align-items:center;margin:16px 0 24px;padding:22px 26px;background:radial-gradient(ellipse at 12% 130%,#77455a,transparent 58%),#40162d;color:#fff8ee;border-radius:22px;isolation:isolate;text-align:left;overflow:hidden;font-family:inherit}',
'#screen-home .fw27-mail::before{content:"";position:absolute;inset:0;pointer-events:none;z-index:-1;background:radial-gradient(#fff4d977 1px,transparent 1.4px) 0 0/47px 59px,radial-gradient(#fff4d942 1px,transparent 1.5px) 20px 10px/61px 71px;mask-image:linear-gradient(100deg,#000,transparent 32%,#000)}',
'#screen-home .fw27-mail svg{width:100%;height:auto;transform:rotate(-9deg);color:#fcf8f2;display:block}',
'#screen-home .fw27-mail strong{display:block;color:#fff8ee;font:normal clamp(23px,2.1vw,30px)/1.14 Georgia,serif;letter-spacing:-.03em;overflow-wrap:anywhere}',
'#screen-home .fw27-mail small{display:block;color:#f1ccdc;font:600 12px/1.35 system-ui,sans-serif;letter-spacing:.11em;text-transform:uppercase;margin-bottom:6px}',
'#screen-home .fw27-mail button,#fw27-modal button{border:0;min-height:44px;background:#fcf8f2;color:#561935;font:600 16px/1.25 system-ui,sans-serif;padding:13px 20px;border-radius:40px;cursor:pointer;touch-action:manipulation;box-shadow:none}',
'#screen-home .fw27-mail button:is(:hover,:focus-visible){background:#f6d8e6}#screen-home .fw27-mail button:focus-visible,#fw27-modal button:focus-visible{outline:2px solid #f1ccdc;outline-offset:3px}',
'#screen-home .fw27-mail [role=status]:not(:empty){display:block;font:normal 15px/1.4 system-ui,sans-serif;margin-top:8px;color:#fff8ee}',
'body #fw27-modal{box-sizing:border-box;position:fixed;inset:0;width:100%;height:100vh;height:100dvh;max-height:none;max-width:none;padding:0;margin:0;border:0;border-radius:0;background:#252439;color:#fff8ee;overflow:hidden;overscroll-behavior:contain;z-index:2147483645}',
'body #fw27-modal[open]{display:flex;flex-direction:column}#fw27-modal::backdrop{background:#252439}body:has(#fw27-modal[open]){overflow:hidden}',
'#fw27-modal .fw27-head{flex:0 0 auto;display:flex;align-items:center;justify-content:space-between;padding:max(3px,env(safe-area-inset-top)) max(16px,env(safe-area-inset-right)) 3px max(16px,env(safe-area-inset-left));border-bottom:1px solid #ffffff30;color:#f2dce7;font:italic 17px/1.1 Georgia,serif}',
'#fw27-modal button{color:#fff8ee;background:transparent;padding:4px 8px;font-size:15px}#fw27-modal iframe{box-sizing:border-box;flex:1 1 0;min-height:0;width:100%;border:0;display:block;background:#fcf8f2}',
'@media(max-width:680px){#screen-home .fw27-mail{grid-template-columns:46px minmax(0,1fr);padding:20px;gap:16px 13px}#screen-home .fw27-mail button{grid-column:1/-1;width:100%;padding:12px}#screen-home .fw27-mail small{font-size:11px}}'
].join('\n');
document.head.appendChild(style);
const decode = s => Uint8Array.from(atob(s.replace(/-/g,'+').replace(/_/g,'/').padEnd(Math.ceil(s.length/4)*4,'=')), c=>c.charCodeAt(0));
function encode(d) {return btoa(String.fromCharCode(...new Uint8Array(d))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');}
function hash(v) {return crypto.subtle.digest('SHA-256', enc.encode(v));}
const aes = bytes => crypto.subtle.importKey('raw',bytes,'AES-GCM',false,['decrypt']);
const read = (key,iv,data,tag) => crypto.subtle.decrypt({name:'AES-GCM',iv,additionalData:enc.encode('iris:firwick:2027:'+tag)},key,data);
let available=false, clockBusy=false, clockTimer, queued=false, busy=false, active=null, card, button, status, owner, cache=null;
function session() {
const st=core.state();
if(!st || st.role!=='student' || !st.profile || st.profile==='teacher' || !gate.hidden || document.body.classList.contains('teacher-access') || !document.body.classList.contains('locked'))return null;
const name=(document.getElementById('access-name')?.textContent||'').trim();
if(!name)return null;
let t=new URLSearchParams(location.search).get('k');
if(!t)try{t=(JSON.parse(localStorage.getItem('iris-access-v1')||'null')||{}).t;}catch(_){}
if(!t)return null;
return {t,profile:st.profile,name};
}
function same(a,b) {return !!(a&&b&&a.t===b.t&&a.profile===b.profile&&a.name===b.name);}
async function request(method) {
const c=new AbortController(), timer=setTimeout(()=>c.abort(),15000);
try{
const r=await fetch(endpoint,{method,signal:c.signal,cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer',redirect:'error'});
if(!r.ok)throw Error('offline');
const seconds=r.headers.get('X-Iris-Until'), stamp=Date.parse(r.headers.get('Date'));
const wait=seconds!==null?Number(seconds)*1000:release-(Number.isFinite(stamp)?stamp:Date.now());
if(!Number.isFinite(wait))throw Error('clock');
if(method==='HEAD'||wait>0||r.status===204)return {wait:r.status===204?Math.max(wait,1200):wait};
const body=await r.text();
return {payload:JSON.parse(body.startsWith('<?php')?body.slice(body.indexOf('?>')+2):body)};
}finally{clearTimeout(timer);}
}
function later(ms){clearTimeout(clockTimer);clockTimer=setTimeout(checkClock,Math.min(2147000000,Math.max(ms,500)));}
async function checkClock(){
if(available||clockBusy||!session()||document.hidden)return;
clockBusy=true;
try{
const x=await request('HEAD');
if(x.wait<=0){available=true;clearTimeout(clockTimer);update();}
else later(x.wait+150);
}catch(_){later(60000);}
finally{clockBusy=false;}
}
function currentStats(){
const rows=[];
for(const box of home.querySelectorAll('.stat-row .stat-box')){
const n=box.querySelector('strong')?.textContent.trim(), label=box.querySelector('span')?.textContent.trim();
const names={'этапов завершено':'Пройдено этапов','верных ответов':'Верных ответов','слов в словаре':'Слов в словаре'};
if(names[label]&&/^\d{1,6}$/.test(n)&&Number(n)>0)rows.push([n,names[label]]);
}
return rows.slice(0,3);
}
async function unwrap(user) {
const id=encode(await hash('iris-kid:'+user.t)).slice(0,16);
if(cache&&cache.id===id)return cache;
const x=await request('GET');
if(!x.payload){available=false;later(x.wait+200);update();throw Error('early');}
const box=x.payload;
if(box.v!==1||!box.boxes[id])throw Error('recipient');
const item=decode(box.boxes[id]);
const k=await aes(await hash('iris-content:'+user.t));
const ck=await read(k,item.slice(0,12),item.slice(12),'recipient');
const plain=await read(await aes(ck),decode(box.iv),decode(box.game),'game');
return {id,html:new TextDecoder().decode(plain)};
}
function close(){
if(!active)return;
const old=active;active=null;
window.removeEventListener('message',old.loaded);
clearTimeout(old.timer);old.pipe?.close();
if(old.modal.open)old.modal.close();
old.modal.remove();button?.focus({preventScroll:true});
}
function finish(){busy=false;if(button){button.disabled=false;button.textContent='Открыть подарок';}}
function launch(payload,user) {
const modal=document.createElement('dialog');
modal.id='fw27-modal';modal.setAttribute('aria-label','Подарок от Иры');
modal.innerHTML='<div class="fw27-head"><span>The Last Letter</span><button type="button">В кабинет</button></div>';
const frame=document.createElement('iframe');
frame.title='Новогоднее письмо и игра на английском';
frame.setAttribute('sandbox','allow-scripts allow-downloads');
frame.setAttribute('referrerpolicy','no-referrer');
const prefix='iris-firwick27:'+payload.id+':';
const saved={};
const allowed=new Set(['play:guest','recap:guest']);
for(const key of allowed)try{const val=JSON.parse(localStorage.getItem(prefix+key)||'null');if(val&&typeof val==='object')saved[key]=val;}catch(_){}
const name=user.name.replace(/\s*\(.*\)$/,'').replace(/\s+[А-ЯЁA-Z]\.$/,'').trim().slice(0,45);
function loaded(e){
if(e.source!==frame.contentWindow||e.data!=='firwick-ready'||active?.modal!==modal||!same(user,session()))return;
window.removeEventListener('message',loaded);
const link=new MessageChannel();
active.pipe=link.port1;
link.port1.onmessage=event=>{
if(active?.modal!==modal||!same(user,session()))return;
const d=event.data||{};
if(d.ready){clearTimeout(active.timer);return;}
if(d.close){close();return;}
if(!allowed.has(d.key)||!d.val||typeof d.val!=='object')return;
try{const v=JSON.stringify(d.val);if(v.length<24000)localStorage.setItem(prefix+d.key,v);}catch(_){}
};
frame.contentWindow.postMessage({type:'firwick-start',name,summary:currentStats(),saved},'*',[link.port2]);
}
active={modal,loaded,user};
active.timer=setTimeout(()=>{if(active?.modal===modal){close();status.textContent='Браузер не открыл подарок. Попробуй ещё раз в Safari или Chrome.';}},12000);
window.addEventListener('message',loaded);
modal.querySelector('button').onclick=close;
modal.onclose=()=>{if(active?.modal===modal)close();};
frame.srcdoc=payload.html;modal.append(frame);document.body.append(modal);modal.showModal();
}
async function open(){
const user=session();
if(!available||!same(user,owner)||busy||active||home.hidden)return;
button.disabled=true;busy=true;button.textContent='Открываем…';status.textContent='';
try{
const payload=await unwrap(user);
if(!same(session(),user)||home.hidden||!card.isConnected)return;
cache=payload;launch(payload,user);
}catch(err){
close();
if(status&&same(session(),user))status.textContent=err.message==='recipient'?'Открой кабинет по своей личной ссылке.':'Не удалось открыть подарок. Проверь интернет и попробуй ещё раз.';
}finally{finish();}
}
function update(){
const current=session();
if(!current||!same(current,owner)||home.hidden||!available){
close();card?.remove();card=null;button=null;status=null;
if(!current||!same(current,owner)){owner=current;cache=null;}
if(!current){clearTimeout(clockTimer);clockTimer=null;}
if(!available&&current&&!clockTimer)checkClock();else if(available&&current&&!home.hidden)tick();
return;
}
if(card?.isConnected)return;
const intro=home.querySelector('.home-intro');
if(!intro)return;
card=document.createElement('section');card.className='fw27-mail';card.setAttribute('aria-label','Новогодний подарок');
card.innerHTML='<svg aria-hidden="true" viewBox="0 0 78 66"><g fill="#f3cddd"><path d="M37 0l1 5 5 1-5 1-1 5-1-5-5-1 5-1zM68 5l1 4 4 1-4 1-1 4-1-4-4-1 4-1z"/></g><rect x="3" y="16" width="70" height="46" rx="3" fill="#fcf8f2"/><path d="M4 61L35 35h6l31 26M4 17l34 25 34-25" stroke="#b37a80" fill="none"/><circle cx="38" cy="40" r="10" fill="#772b49"/><path d="M34 47c5-3 3-4 1-6-4-5 1-9 5-7 6 3 2 11-6 13" fill="#fcf8f2"/></svg><div><small>1 января · 2027</small><strong>Тебе письмо от Иры</strong><span role="status"></span></div><button type="button" aria-haspopup="dialog">Открыть подарок</button>';
status=card.querySelector('[role=status]');button=card.querySelector('button');button.onclick=open;
intro.after(card);
}
function tick(){if(queued)return;queued=true;queueMicrotask(()=>{queued=false;update();});}
const obs=new MutationObserver(tick);
obs.observe(home,{childList:true,attributes:true,attributeFilter:['hidden']});
obs.observe(gate,{attributes:true,attributeFilter:['hidden']});
obs.observe(document.body,{attributes:true,attributeFilter:['class']});
const tag=document.getElementById('access-name');
if(tag)obs.observe(tag,{childList:true,characterData:true,subtree:true});
window.addEventListener('storage',e=>{if(!e.key||e.key==='iris-access-v1'){close();cache=null;tick();}});
window.addEventListener('pagehide',()=>{close();cache=null;});
function wake(){if(!document.hidden){update();if(!available)checkClock();}}
document.addEventListener('visibilitychange',wake);
window.addEventListener('pageshow',wake);window.addEventListener('online',wake);
update();
})();
