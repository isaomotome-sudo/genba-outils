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

LOGO_REPERE = (
    '<path fill="#1E2326" fill-rule="evenodd" d="M274 1209C257 1208 249 1208 245 1207C242 1206 235 1204 230 1203C226 1202 217 1200 212 1199C183 1192 159 1176 126 1140C103 1115 97 1104 79 1052C68 1021 68 1020 67 983C66 949 66 948 63 934C59 917 58 874 62 841C64 822 65 757 63 738C62 724 62 718 63 702C65 678 65 670 63 649C62 634 62 632 64 617C65 601 65 583 63 562C62 550 62 478 63 458C64 445 64 439 63 433C61 416 60 404 61 392C62 386 62 367 63 350C63 326 63 314 64 304C65 297 67 283 67 274C68 264 68 254 69 253C73 236 80 220 100 181C112 157 121 145 156 111C176 91 210 73 232 70C235 70 242 68 246 67C263 61 266 60 308 58C344 56 350 56 370 57C388 58 396 58 411 57C426 56 432 56 448 57C490 61 517 61 541 60C553 59 570 59 578 59C587 59 603 59 614 59C655 59 665 59 678 60C685 61 695 62 703 61C710 61 735 61 760 62C794 63 807 62 821 61C835 60 842 60 853 61C864 62 869 62 882 60C899 58 943 58 962 60C985 62 1005 63 1034 64C1071 65 1080 67 1116 81C1139 90 1157 103 1172 122C1176 127 1183 135 1187 140C1191 144 1197 151 1200 156C1210 172 1226 212 1227 228C1228 232 1229 239 1231 244C1233 252 1233 254 1233 285C1233 302 1234 324 1234 333C1235 341 1235 354 1235 361C1235 418 1234 547 1234 610C1234 617 1234 653 1233 692C1232 746 1232 767 1233 778C1235 799 1234 864 1232 948C1231 958 1230 971 1226 996C1225 1003 1223 1015 1223 1022C1221 1035 1220 1038 1212 1056C1211 1058 1209 1063 1207 1068C1201 1080 1184 1112 1181 1118C1143 1174 1083 1205 1011 1205C1000 1206 987 1206 982 1206C977 1207 967 1207 958 1206C924 1204 913 1204 900 1206C884 1208 863 1208 851 1206C846 1205 839 1205 833 1205C826 1206 813 1205 799 1204C774 1203 769 1203 744 1206C739 1207 731 1207 718 1206C703 1205 691 1205 669 1206C653 1206 621 1208 598 1208C560 1210 554 1210 528 1208C502 1207 498 1207 476 1209C454 1210 447 1210 412 1209C387 1209 366 1208 356 1209C338 1210 311 1210 274 1209ZM430 1133C462 1133 499 1131 512 1131C541 1129 547 1129 588 1131C620 1133 675 1132 685 1130C687 1130 696 1130 705 1131C721 1132 723 1132 738 1130C762 1127 782 1126 808 1129C835 1132 842 1132 860 1129C876 1127 919 1126 942 1128C972 1131 985 1130 1011 1123C1013 1123 1020 1122 1027 1121C1079 1117 1138 1064 1148 1012C1150 1006 1151 998 1151 994C1152 991 1153 983 1155 976C1161 949 1162 941 1163 878C1164 799 1163 707 1162 690C1161 681 1161 673 1162 665C1164 644 1165 593 1165 467C1165 439 1164 356 1163 350C1163 344 1160 328 1156 310C1153 292 1152 288 1151 274C1150 245 1144 224 1129 200C1119 185 1115 181 1101 169C1096 165 1088 159 1085 155C1069 141 1056 136 1032 135C1023 134 1011 133 1006 132C982 129 925 128 908 131C893 134 869 135 849 134C830 133 790 134 765 137C757 138 751 138 741 137C734 136 718 136 706 135C666 135 618 133 612 132C599 128 586 128 560 129C542 130 526 130 508 129C493 129 474 129 466 129C390 129 365 130 355 131C347 132 340 132 331 131C314 129 300 131 281 137C279 138 271 140 264 141C228 147 212 155 191 176C172 195 158 215 154 230C153 233 150 242 148 248C143 263 137 283 136 293C135 297 134 303 133 306C130 315 129 332 130 361C130 375 131 413 130 446C129 520 130 535 132 549C134 568 134 581 133 594C131 614 131 638 132 655C133 666 133 671 132 677C131 682 131 714 131 779C130 831 130 877 130 882C129 891 131 923 133 931C134 934 134 946 135 958C136 982 137 990 145 1005C147 1008 149 1015 151 1020C156 1032 169 1060 171 1064C176 1072 200 1097 207 1101C233 1118 245 1123 263 1124C272 1125 281 1126 291 1128C301 1130 310 1131 326 1133C338 1133 348 1134 350 1134C351 1135 356 1135 362 1135C367 1134 398 1134 430 1133ZM397 908C385 904 384 903 384 860C383 817 383 817 368 816C357 815 357 816 357 796C357 776 357 777 368 776C383 774 383 774 383 750C382 701 383 692 388 687C395 681 410 682 417 687C421 691 421 693 422 726C422 764 422 767 428 770C433 773 511 773 538 771C558 770 580 770 591 771C597 772 602 772 608 771C615 770 638 770 680 769C714 769 747 769 752 769C756 769 787 769 818 769C876 770 876 770 879 767C882 765 882 765 882 730C882 691 882 689 889 686C897 682 910 682 915 687C922 692 922 694 922 731C922 774 921 773 936 775C947 777 947 776 946 796C946 815 946 815 936 816C929 816 925 818 923 821C923 822 922 839 922 860C922 897 922 897 919 900C911 912 889 912 884 901C882 897 882 894 882 862C882 826 882 824 878 821C875 820 765 819 737 820C730 820 706 820 682 820C659 820 634 820 627 820C619 820 603 820 590 820C573 819 553 819 524 820C502 820 472 820 457 820C429 819 425 820 423 824C422 825 422 838 422 860C422 891 422 895 420 899C417 906 406 911 397 908ZM877 597C872 594 866 588 865 583C864 577 862 532 863 498C863 487 863 478 862 474C861 468 860 430 860 391C859 364 860 362 867 355C873 349 888 345 910 343C914 343 921 342 924 341C934 339 966 338 974 340C978 341 985 343 990 344C1023 350 1045 371 1045 399C1045 417 1041 428 1030 440C1020 449 1021 453 1032 458C1072 475 1081 528 1050 561C1023 589 991 598 914 599C882 599 881 599 877 597ZM240 591C223 582 222 569 235 542C241 531 245 523 258 496C261 489 266 477 271 468C279 452 288 432 291 424C292 421 297 412 301 403C305 395 312 381 315 374C326 352 333 345 350 342C364 340 375 342 384 348C388 351 400 367 404 377C406 382 414 399 434 440C438 448 444 460 446 465C447 470 453 483 458 492C463 502 469 514 470 517C484 551 486 556 485 564C482 586 460 597 439 587C430 582 427 579 420 558C405 516 410 519 366 520C347 520 331 520 325 519C310 517 304 520 299 531C293 546 278 578 275 582C266 591 250 595 240 591ZM980 543C1003 534 1013 523 1009 508C1007 499 1000 494 987 489C979 487 978 487 953 487C917 487 917 486 920 526C922 548 920 547 948 547C970 546 970 546 980 543ZM363 471C387 469 387 469 382 455C363 408 358 403 349 421C345 429 330 462 330 463C329 471 334 473 363 471ZM940 439C963 437 980 428 986 416C990 409 990 408 987 401C980 388 964 382 939 384C915 386 915 387 917 421C918 441 918 441 940 439Z"/><path fill="#E4503F" fill-rule="evenodd" d="M269 879C256 877 246 874 240 871C179 843 181 750 243 724C279 709 326 723 345 753C355 769 357 777 356 798C356 822 353 831 339 850C325 869 290 883 269 879ZM1001 874C969 865 948 839 946 804C945 779 950 762 963 745C973 733 994 721 1012 718C1068 709 1115 755 1105 809C1099 841 1083 861 1054 872C1043 876 1014 877 1001 874Z"/>'
)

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
    "repere": {
        "nom": "REPÈRE",
        "description": "Plan d'installation de chantier, phase par phase",
        "couleur": "#23333D",
        "plaque": "#FDFCF6",
        "papier": "#F6F3EC",
        "logo": LOGO_REPERE,
        "vue": "0 0 1296 1266",
        # Cloudflare refuse les fichiers de plus de 25 Mo : le plus gros script de la page part dans son propre fichier.
        "scinder": True,
        # Page de près de 30 Mo : elle s'ouvre depuis le cache, et la nouvelle version se charge en arrière-plan.
        "cache_d_abord": True,
    },
    "kotei": {
        "nom": "KŌTEI",
        "description": "Qui entre, dans quelle pièce, et quel jour",
        "couleur": "#5E3A73",
        "papier": "#FFFFFF",
        "logo": '<path d="M1 3h28M1 27h28" stroke="currentColor" stroke-width="2.2"/><path d="M2 8h11v4H2zM9 13h11v4H9zM17 18h11v4H17z" fill="currentColor"/>',
        "vue": "0 0 30 30",
    },
    "tehai": {
        "nom": "TEHAI",
        "description": "Ce qu'il faut commander, où, et avant quand",
        "couleur": "#242C2B",
        "papier": "#FFFFFF",
        "logo": '<circle cx="15" cy="15" r="13" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15 2A13 13 0 0 1 26.3 21.5L18.5 17A4 4 0 0 0 15 11Z" fill="currentColor"/><circle cx="15" cy="15" r="4" fill="none" stroke="currentColor" stroke-width="2.2"/>',
        "vue": "0 0 30 30",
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

# Pour les pages lourdes : le cache d'abord, la mise à jour par le service worker (son empreinte change à chaque version).
SW_CACHE = SW.replace("c.addAll(COQUILLE)", "c.addAll(COQUILLE.map(u => new Request(u, { cache: 'reload' })))")
_i, _j = SW_CACHE.index("    // Réseau d'abord"), SW_CACHE.index("    return;\n  }\n  // Le reste")
SW_CACHE = SW_CACHE[:_i] + "    e.respondWith(caches.open(CACHE).then(c => c.match('./')).then(r => r || fetch(req)));\n" + SW_CACHE[_j:]
SW_CACHE = SW_CACHE.replace("e.respondWith(fetch(req).then(", "e.respondWith(caches.open(CACHE).then(c => c.match(req)).then(r => r || fetch(req)).then(").replace("réseau d'abord, cache si hors ligne", "cache d'abord")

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
        fond = f'<rect width="64" height="64" fill="{o.get("plaque", o["couleur"])}"/>'
        cote = 33
    else:
        fond = f'<rect x="1" y="1" width="62" height="62" rx="11" fill="{o.get("plaque", o["couleur"])}"/>'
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
        annexes = {}
        if o.get("scinder"):
            a, b = max(((m.end(), html.index("</script>", m.end())) for m in re.finditer(r"<script>", html)), key=lambda x: x[1] - x[0])
            code = html[a:b]
            nom_js = f"app-{hashlib.sha256(code.encode()).hexdigest()[:10]}.js"
            annexes[nom_js] = code.encode()
            html = html[:a - len("<script>")] + f'<script src="./{nom_js}">' + html[b:]
        i = html.rfind("</body>")
        corps = INSCRIPTION.replace("__COULEUR__", o["couleur"]).replace("__NOM__", o["nom"])
        html = html[:i] + corps + html[i:] if i >= 0 else html + corps
        # L'empreinte couvre tout ce qui est publié : une icône ou un manifeste changé suffit à renouveler le cache.
        sw = SW_CACHE if o.get("cache_d_abord") else SW
        for nom in annexes:
            sw = sw.replace("'./icon-512.png']", f"'./icon-512.png', './{nom}']")
        empreinte = hashlib.sha256(html.encode() + texte_manifeste.encode() + b"".join(icones.values()) + sw.encode()).hexdigest()[:12]
        (d / "index.html").write_text(html, encoding="utf-8")
        for nom, octets in annexes.items():
            (d / nom).write_bytes(octets)
        for f in d.iterdir():
            assert f.stat().st_size < 25 * 1024 * 1024, f"{f} dépasse les 25 Mo admis par Cloudflare Pages"
        (d / "manifest.webmanifest").write_text(texte_manifeste, encoding="utf-8")
        for nom, octets in icones.items():
            (d / nom).write_bytes(octets)
        (d / "sw.js").write_text(sw.replace("__NOM__", o["nom"]).replace("__VERSION__", version)
                                 .replace("__EMPREINTE__", empreinte).replace("__ID__", outil), encoding="utf-8")
        print(f"{o['nom']} {version} ({empreinte}) -> dist/{outil}/")
    for p in (ROOT / "site").iterdir():  # site/<outil>/ : page d'accueil de l'outil
        if p.is_dir() and p.name in OUTILS:
            shutil.copytree(p, DIST / p.name / "bienvenue")
    shutil.copytree(ROOT / "site" / "vitrine", DIST / "vitrine")  # captures de la page qui présente les outils
    shutil.copy(ROOT / "site" / "index.html", DIST / "index.html")
    shutil.copy(ROOT / "site" / "_headers", DIST / "_headers")
    (DIST / ".nojekyll").write_text("")


if __name__ == "__main__":
    construire()
