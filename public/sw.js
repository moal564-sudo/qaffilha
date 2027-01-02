/* قفّلها without a connection, and the reminders that arrive while it is closed */
const V='qfl-1fac6a6e37',CORE=["/app/", "/config.js", "/vendor/supabase.js", "/vendor/confetti.js", "/manifest.webmanifest", "/icons/192.png", "/fonts/cairo-arabic.woff2", "/fonts/cairo-latin.woff2", "/fonts/readex-arabic.woff2", "/fonts/readex-latin.woff2"];
addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE.map(u=>new Request(u,{cache:'reload'})))).then(()=>skipWaiting()))});
addEventListener('activate',e=>{e.waitUntil((async()=>{for(const k of await caches.keys())if(/^qfl-[0-9a-f]{10}$/.test(k)&&k!==V)await caches.delete(k);await clients.claim()})())});
const late=(p,ms)=>Promise.race([p,new Promise((_,no)=>setTimeout(no,ms))]);
addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);
  if(r.method!=='GET'||u.origin!==location.origin||r.headers.has('range'))return;
  /* the app itself: newest first, and the saved one when the net is slow or gone */
  if(r.mode==='navigate'){if(u.pathname.startsWith('/app'))e.respondWith((async()=>{const c=await caches.open(V);try{const n=await late(fetch(r),4000);if(n.ok)c.put('/app/',n.clone());return n}catch{return await c.match('/app/')||fetch(r)}})());return}
  if(CORE.includes(u.pathname)){e.respondWith(caches.open(V).then(async c=>await c.match(u.pathname)||fetch(r)));return}
  /* pictures: once seen, always here */
  if(u.pathname.startsWith('/ex/'))e.respondWith(caches.open('qfl-ex').then(async c=>{const h=await c.match(r);if(h)return h;const n=await fetch(r);if(n.ok)c.put(r,n.clone());return n}));
});
addEventListener('push',e=>{
  let d={};try{d=e.data.json()}catch{}
  e.waitUntil(registration.showNotification(d.t||'قفّلها',{body:d.b||'باقي عليك شي اليوم.',tag:d.g||'qfl',icon:'/icons/192.png',badge:'/icons/badge.png',lang:'ar',dir:'rtl',renotify:true}))});
addEventListener('notificationclick',e=>{
  e.notification.close();
  e.waitUntil((async()=>{for(const c of await clients.matchAll({type:'window',includeUncontrolled:true}))if(new URL(c.url).pathname.startsWith('/app')){await c.focus();c.postMessage('open');return}await clients.openWindow('/app/')})())});
