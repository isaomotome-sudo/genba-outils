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
        "logo": '<defs><clipPath id="lgh"><rect x="180" y="196" width="282" height="358"/></clipPath></defs><rect x="520" y="424" width="130" height="168" fill="#d07652"/><g fill="currentColor"><rect x="120" y="35" width="28" height="920"/><rect x="824" y="35" width="26" height="920"/><rect x="33" y="128" width="905" height="30"/><rect x="33" y="836" width="905" height="28"/><rect x="492" y="143" width="28" height="707"/><rect x="506" y="396" width="331" height="28"/><rect x="134" y="592" width="703" height="28"/><rect x="650" y="410" width="28" height="196"/></g><path clip-path="url(#lgh)" fill="none" stroke="currentColor" stroke-width="15.5" d="M180 214L198 196M180 276L260 196M180 338L322 196M180 400L384 196M180 462L446 196M180 524L462 242M212 554L462 304M274 554L462 366M336 554L462 428M398 554L462 490"/>',
        "vue": "28 30 915 930",
    },
    "todoke": {
        "nom": "TODOKE",
        "description": "Les papiers du chantier, remplis d'avance et prêts à signer",
        "couleur": "#C8381F",
        "papier": "#F6F3EC",
        "logo": '<g fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="square" stroke-linejoin="miter"><path d="M32 12V55M6 12H58V52H6z"/><path d="M39 21H51M39 28H51"/></g><rect x="41" y="35" width="10" height="10" fill="#242C2B"/><path d="M9.5 20.6L14.6 15.5M9.5 27.0L21.0 15.5M9.5 33.4L27.4 15.5M9.5 39.8L28.5 20.8M9.5 46.2L28.5 27.2M13.6 48.5L28.5 33.6M20.0 48.5L28.5 40.0M26.4 48.5L28.5 46.4" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="butt"/>',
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
"""

INSCRIPTION = """
<script>
/* Genba : installation et mise à jour automatique */
(function(){
  if (!('serviceWorker' in navigator) || (location.protocol !== 'https:' && location.hostname !== 'localhost')) return;
  var avaitControleur = !!navigator.serviceWorker.controller;
  function inscrire(essai){
    navigator.serviceWorker.register('./sw.js').then(function(reg){
      setInterval(function(){ reg.update(); }, 30 * 60 * 1000);
      document.addEventListener('visibilitychange', function(){ if (document.visibilityState === 'visible') reg.update(); });
    }).catch(function(){ if (essai < 5) setTimeout(function(){ inscrire(essai + 1); }, 15000 * essai); });
  }
  inscrire(1);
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
        cote = 33
    else:
        fond = f'<rect x="1" y="1" width="62" height="62" rx="11" fill="{o["couleur"]}"/>'
        cote = 44.8
    m = (64 - cote) / 2
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{taille}" height="{taille}" color="{o["papier"]}">'
           f'{fond}<svg x="{m}" y="{m}" width="{cote}" height="{cote}" viewBox="{o.get("vue", "0 0 64 64")}">{o["logo"]}</svg></svg>')
    return cairosvg.svg2png(bytestring=svg.encode())


def construire():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    for outil, o in OUTILS.items():
        src = (ROOT / "apps" / f"{outil}.html").read_text(encoding="utf-8")
        m = re.search(r'<meta name="application-version" content="([^"]+)"', src)
        version = m.group(1) if m else "?"
        d = DIST / outil
        d.mkdir()
        icones = {
            "icon-192.png": icone_png(outil, 192),
            "icon-512.png": icone_png(outil, 512),
            "icon-maskable-512.png": icone_png(outil, 512, True),
        }
        manifeste = {
            "id": f"genba-{outil}", "name": o["nom"], "short_name": o["nom"],
            "description": o["description"], "lang": "fr",
            "start_url": "./", "scope": "./", "display": "standalone",
            "background_color": o["papier"], "theme_color": o["couleur"],
            "icons": [
                {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
                {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
                {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
            ],
        }
        texte_manifeste = json.dumps(manifeste, ensure_ascii=False, indent=2)
        h_man = hashlib.sha256(texte_manifeste.encode() + b"".join(icones.values())).hexdigest()[:10]
        tete = (f'<link rel="manifest" href="./manifest.webmanifest?v={h_man}">'
                f'<meta name="theme-color" content="{o["couleur"]}">'
                f'<link rel="icon" href="./icon-192.png?v={h_man}">')
        html = src.replace("</head>", tete + "</head>", 1)
        i = html.rfind("</body>")
        corps = INSCRIPTION.replace("__COULEUR__", o["couleur"]).replace("__NOM__", o["nom"])
        html = html[:i] + corps + html[i:] if i >= 0 else html + corps
        # L'empreinte couvre tout ce qui est publié : une icône ou un manifeste changé suffit à renouveler le cache.
        empreinte = hashlib.sha256(html.encode() + texte_manifeste.encode() + b"".join(icones.values()) + SW.encode()).hexdigest()[:12]
        (d / "index.html").write_text(html, encoding="utf-8")
        (d / "manifest.webmanifest").write_text(texte_manifeste, encoding="utf-8")
        for nom, octets in icones.items():
            (d / nom).write_bytes(octets)
        (d / "sw.js").write_text(SW.replace("__NOM__", o["nom"]).replace("__VERSION__", version)
                                 .replace("__EMPREINTE__", empreinte).replace("__ID__", outil), encoding="utf-8")
        print(f"{o['nom']} {version} ({empreinte}) -> dist/{outil}/")
    for p in (ROOT / "site").iterdir():  # site/<outil>/ : page d'accueil de l'outil
        if p.is_dir() and p.name in OUTILS:
            shutil.copytree(p, DIST / p.name / "bienvenue")
    shutil.copy(ROOT / "site" / "index.html", DIST / "index.html")
    shutil.copy(ROOT / "site" / "_headers", DIST / "_headers")
    (DIST / ".nojekyll").write_text("")


if __name__ == "__main__":
    construire()
