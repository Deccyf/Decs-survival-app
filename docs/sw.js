// Keeps the whole app on the device. The version changes with each new build.
const V='survival-899503eb',F=["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "First aid cards.pdf", "No help coming cards.pdf", "Survival cards.pdf", "Home cards.pdf"];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(f=>new Request(f,{cache:'reload'})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('survival-')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;e.respondWith(caches.open(V).then(c=>c.match(e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)).catch(()=>caches.match('index.html')))});
