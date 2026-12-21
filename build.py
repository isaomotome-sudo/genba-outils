#!/usr/bin/env python3
"""Fabrique dist/ : chaque outil devient une application installable (PWA)
qui se met à jour d'elle-même à chaque publication.

Pour livrer une nouvelle version : remplacer apps/<outil>.html, lancer
`python3 build.py`, puis pousser. Cloudflare publie dist/ tel quel.
"""
import hashlib, io, json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"

OUTILS = {
    "suryo": {
        "nom": "SŪRYŌ",
        "description": "Plans et métrés de gros œuvre",
        "couleur": "#286B59",
        "papier": "#F6F3EC",
        "logo": '<g fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="square"><rect x="7" y="7" width="50" height="50"/><path d="M24 7V57M7 41H57M24 10A31 31 0 0 1 55 41"/></g><g stroke="currentColor" stroke-width="2" stroke-linecap="square"><path d="M34 57L50 41"/><path d="M42 57L57 42"/><path d="M50 57L57 50"/></g><rect x="12" y="46" width="8" height="8" fill="#D6402B"/>',
    },
    "danmen": {
        "nom": "DANMEN",
        "description": "Coupes de l'existant et détails d'exécution",
        "couleur": "#304C78",
        "papier": "#F6F3EC",
        "logo": '<defs><clipPath id="dmT"><path d="M7 9H57V21H38V55H26V21H7Z"/></clipPath></defs><g clip-path="url(#dmT)" stroke="currentColor" stroke-width="2" fill="none"><path d="M-10 30L30 -10M-4 36L36 -4M2 42L42 2M8 48L48 8M14 54L54 14M20 60L60 20M26 66L66 26M32 72L72 32M38 78L78 38"/></g><path d="M7 9H57V21H38V55H26V21H7Z" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linejoin="miter"/>',
    },
}

SW = """// Service worker de __NOM__ __VERSION__ (empreinte __EMPREINTE__)
const CACHE = '__ID__-__EMPREINTE__';
const COQUILLE = ['./', './manifest.webmanifest', './icon-192.png', './icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(COQUILLE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(cles => Promise.all(cles.filter(k => k.startsWith('__ID__-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  if (req.mode === 'navigate') {
    // Réseau d'abord : la dernière version publiée s'ouvre dès qu'on est en ligne.
    e.respondWith(fetch(req, { cache: 'no-store' })
      .then(r => { const copie = r.clone(); caches.open(CACHE).then(c => c.put('./', copie)); return r; })
      .catch(() => caches.match('./')));
    return;
  }
  e.respondWith(caches.match(req).then(r => r || fetch(req)));
});
"""

INSCRIPTION = """
<script>
/* Genba : installation et mise à jour automatique */
(function(){
  if (!('serviceWorker' in navigator) || (location.protocol !== 'https:' && location.hostname !== 'localhost')) return;
  var avaitControleur = !!navigator.serviceWorker.controller;
  navigator.serviceWorker.register('./sw.js').then(function(reg){
    setInterval(function(){ reg.update(); }, 30 * 60 * 1000);
    document.addEventListener('visibilitychange', function(){ if (document.visibilityState === 'visible') reg.update(); });
  });
  navigator.serviceWorker.addEventListener('controllerchange', function(){
    if (!avaitControleur) { avaitControleur = true; return; }
    if (document.getElementById('genba-maj')) return;
    var b = document.createElement('div');
    b.id = 'genba-maj';
    b.setAttribute('role', 'status');
    b.style.cssText = 'position:fixed;right:16px;bottom:16px;z-index:2147483647;background:__COULEUR__;color:#F6F3EC;font:14px/1.4 system-ui,sans-serif;padding:10px 12px 10px 14px;display:flex;gap:12px;align-items:center;box-shadow:0 2px 10px rgba(0,0,0,.25)';
    b.innerHTML = '<span>Nouvelle version de __NOM__ installée.</span>';
    var ok = document.createElement('button');
    ok.textContent = 'Recharger';
    ok.style.cssText = 'font:inherit;background:#F6F3EC;color:__COULEUR__;border:0;padding:4px 10px;cursor:pointer';
    ok.onclick = function(){ location.reload(); };
    var plus = document.createElement('button');
    plus.textContent = 'Plus tard';
    plus.style.cssText = 'font:inherit;background:none;color:#F6F3EC;border:0;padding:4px 6px;cursor:pointer;text-decoration:underline';
    plus.onclick = function(){ b.remove(); };
    b.appendChild(ok); b.appendChild(plus);
    document.body.appendChild(b);
  });
})();
</script>
"""


def icone_png(outil, taille, masquable=False):
    import cairosvg
    o = OUTILS[outil]
    if masquable:
        fond = f'<rect width="64" height="64" fill="{o["couleur"]}"/>'
        echelle, marge = 0.52, 15.36
    else:
        fond = f'<rect x="1" y="1" width="62" height="62" rx="11" fill="{o["couleur"]}"/>'
        echelle, marge = 0.7, 9.6
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{taille}" height="{taille}" color="{o["papier"]}">'
           f'{fond}<g transform="translate({marge} {marge}) scale({echelle})">{o["logo"]}</g></svg>')
    return cairosvg.svg2png(bytestring=svg.encode())


def construire():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for outil, o in OUTILS.items():
        src = (ROOT / "apps" / f"{outil}.html").read_text(encoding="utf-8")
        m = re.search(r'<meta name="application-version" content="([^"]+)"', src)
        version = m.group(1) if m else "?"
        empreinte = hashlib.sha256(src.encode()).hexdigest()[:12]
        d = DIST / outil
        d.mkdir()
        tete = ('<link rel="manifest" href="./manifest.webmanifest">'
                f'<meta name="theme-color" content="{o["couleur"]}">'
                '<link rel="icon" href="./icon-192.png">')
        html = src.replace("</head>", tete + "</head>", 1)
        i = html.rfind("</body>")
        corps = INSCRIPTION.replace("__COULEUR__", o["couleur"]).replace("__NOM__", o["nom"])
        html = html[:i] + corps + html[i:] if i >= 0 else html + corps
        (d / "index.html").write_text(html, encoding="utf-8")
        (d / "sw.js").write_text(SW.replace("__NOM__", o["nom"]).replace("__VERSION__", version)
                                 .replace("__EMPREINTE__", empreinte).replace("__ID__", outil), encoding="utf-8")
        (d / "icon-192.png").write_bytes(icone_png(outil, 192))
        (d / "icon-512.png").write_bytes(icone_png(outil, 512))
        (d / "icon-maskable-512.png").write_bytes(icone_png(outil, 512, True))
        manifeste = {
            "id": f"/{outil}/", "name": o["nom"], "short_name": o["nom"],
            "description": o["description"], "lang": "fr",
            "start_url": f"/{outil}/", "scope": f"/{outil}/", "display": "standalone",
            "background_color": o["papier"], "theme_color": o["couleur"],
            "icons": [
                {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
                {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
                {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
            ],
        }
        (d / "manifest.webmanifest").write_text(json.dumps(manifeste, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"{o['nom']} {version} ({empreinte}) -> dist/{outil}/")
    shutil.copy(ROOT / "site" / "index.html", DIST / "index.html")
    shutil.copy(ROOT / "site" / "_headers", DIST / "_headers")


if __name__ == "__main__":
    construire()
