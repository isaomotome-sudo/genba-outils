/* TODOKE — © 2026 Isao Motome. Tous droits réservés. Réutilisation interdite : voir LICENSE-TODOKE.txt */
// Service worker de TODOKE 0.15.2 (empreinte b8ec856cba5b)
const CACHE = 'todoke-b8ec856cba5b';
const COQUILLE = ['./', './manifest.webmanifest', './icon-192.png', './icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(COQUILLE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(cles => Promise.all(cles.filter(k => k.startsWith('todoke-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  if (req.mode === 'navigate') {
    // Seule la page de l'outil va dans le cache : les pages voisines (mode d'emploi) ne doivent pas la remplacer.
    const base = new URL('./', location).pathname, ici = new URL(req.url).pathname;
    if (ici !== base && ici !== base + 'index.html') return;
    // Réseau d'abord : la dernière version publiée s'ouvre dès qu'on est en ligne.
    e.respondWith(fetch(req, { cache: 'no-store' })
      .then(r => { const copie = r.clone(); caches.open(CACHE).then(c => c.put('./', copie)); return r; })
      .catch(() => caches.match('./')));
    return;
  }
  // Le reste (manifeste, icônes) : réseau d'abord, cache si hors ligne.
  e.respondWith(fetch(req).then(r => { const copie = r.clone(); caches.open(CACHE).then(c => c.put(req, copie)); return r; })
    .catch(() => caches.match(req, { ignoreSearch: true })));
});
