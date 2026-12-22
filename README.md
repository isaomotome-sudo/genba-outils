# Genba — SŪRYŌ, DANMEN, TODOKE et REPÈRE

Quatre outils de chantier d'Antoine, servis par GitHub Pages (https://isaomotome-sudo.github.io/genba-outils/, joignable depuis le poste de travail Legendre) et par Cloudflare Pages (https://genba-outils.pages.dev/, bloqué chez Legendre) et installables comme applications (Chrome, Edge, Android). Une fois installés, ils se mettent à jour d'eux-mêmes : la version publiée s'ouvre au lancement suivant, et une fenêtre restée ouverte affiche « Nouvelle version installée » avec un bouton Recharger.

`apps/` tient les sources telles que livrées (un fichier HTML par outil). `dist/` est ce que Cloudflare publie ; on le refait par `python3 build.py` (Python 3 et `cairosvg` pour les icônes). Le script ajoute à chaque outil son manifeste, ses icônes et son service worker, sans toucher au reste du fichier.

Pour livrer une version : remplacer `apps/suryo.html` ou `apps/danmen.html`, lancer `python3 build.py`, pousser sur `main`.

Réglage Cloudflare Pages : aucune commande de build, répertoire de sortie `dist`. GitHub Pages publie le même `dist/` par l'action `.github/workflows/pages.yml`.

Les données ne quittent pas le poste : SŪRYŌ écrit dans le dossier de travail choisi au premier lancement, ou dans la copie du navigateur.

TODOKE (届) remplit les papiers du chantier. Ce dépôt est public : la page n'y porte ni formulaire, ni logo, ni nom d'entreprise. Tout cela tient dans une « trousse » (.json) que l'on ouvre dans l'application, et qu'il ne faut jamais déposer ici, pas plus que les documents signés.

### TODOKE à plusieurs
Le dossier commun se choisit dans l'application (serveur ou SharePoint synchronisé). `_commun/` y contient la trousse, un fichier par pièce (`registre/`) et un journal par poste (`reglages/`, `presences/AAAA-Snn/`). Chaque poste n'écrit que son journal ; l'état se recompose à la lecture, la saisie la plus récente l'emporte, et deux saisies faites sans se voir sont signalées. Pictogrammes : Material Design Icons (Apache 2.0) et dessins propres. Lettres : Anton, Barlow, IBM Plex Mono (OFL).

Liaison directe à SharePoint (facultative) : `graph.js` présente un dossier SharePoint avec la même interface qu'un dossier local. Connexion OAuth 2.0 avec PKCE (application monopage, sans secret), droit délégué `Files.ReadWrite.All` : l'application n'a jamais plus de droits que la personne connectée. L'identifiant de l'application, l'annuaire et le lien du dossier se saisissent dans TODOKE et ne figurent pas dans ce dépôt.

### REPÈRE
REPÈRE dessine le plan d'installation de chantier. Ce dépôt est public : `apps/repere.html` ne porte ni plan, ni nom de chantier ; chacun importe ses fonds, qui restent dans le dossier de travail choisi au premier lancement. La page pèse près de 30 Mo, donc elle s'ouvre depuis le cache et se met à jour en arrière-plan (`cache_d_abord` dans `build.py`).

`bureau/repere/` contient l'application Windows (Electron et installateur NSIS) ; l'installateur compilé dépasse la taille admise par git et se joint à une version publiée (Releases). Il ne se met pas à jour seul.
