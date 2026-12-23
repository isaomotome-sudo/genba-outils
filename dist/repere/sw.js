// Service worker de REPÈRE 1.15 (empreinte 936b855ea9c7)
const CACHE = 'repere-936b855ea9c7';
const COQUILLE = ['./', './manifest.webmanifest', './icon-192.png', './icon-512.png', './app-23f0df1b6c.js'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(COQUILLE.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(cles => Promise.all(cles.filter(k => k.startsWith('repere-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  if (req.mode === 'navigate') {
    // Seule la page de l'outil va dans le cache : les pages voisines (mode d'emploi) ne doivent pas la remplacer.
    const base = new URL('./', location).pathname, ici = new URL(req.url).pathname;
    if (ici !== base && ici !== base + 'index.html') return;
    e.respondWith(caches.open(CACHE).then(c => c.match('./')).then(r => r || fetch(req)));
    return;
  }
  // Le reste (manifeste, icônes) : cache d'abord.
  e.respondWith(caches.open(CACHE).then(c => c.match(req)).then(r => r || fetch(req)).then(r => { const copie = r.clone(); caches.open(CACHE).then(c => c.put(req, copie)); return r; })
    .catch(() => caches.match(req, { ignoreSearch: true })));
});
