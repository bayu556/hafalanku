// Selalu ambil versi terbaru dari internet, pakai simpanan hanya saat offline
const C='hafalanku';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);
 const ours=u.origin===location.origin,lib=/cdnjs\.cloudflare\.com|fonts\.(googleapis|gstatic)\.com/.test(u.host);
 if(e.request.method!=='GET'||(!ours&&!lib))return;
 e.respondWith(fetch(e.request,ours?{cache:'no-cache'}:{}).then(r=>{if(r.ok||r.type==='opaque'){const c=r.clone();caches.open(C).then(x=>x.put(e.request,c))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:ours})))});
