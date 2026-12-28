const V='jihawi-v1',P='jihawi-pdf',F='jihawi-font';
const CORE=['./','manifest.webmanifest','icons/192.png','icons/512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('jihawi-')&&![V,P,F].includes(n)).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
const keep=async(n,r,s)=>{if(s.ok&&s.status===200){try{await (await caches.open(n)).put(r,s.clone())}catch{}}return s};
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET')return;
// PDF: once opened or downloaded, it stays available offline
if(u.origin===self.location.origin&&u.pathname.endsWith('.pdf')){if(r.headers.has('range'))return;e.respondWith(caches.match(u.href).then(m=>m||fetch(r).then(s=>keep(P,u.href,s))));return}
if(/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname)){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(s=>keep(F,r,s))));return}
if(u.origin!==self.location.origin)return;
if(r.mode==='navigate'){e.respondWith(fetch(r).then(s=>keep(V,'./',s)).catch(()=>caches.match('./')));return}
e.respondWith(caches.match(r).then(m=>m||fetch(r)))});
