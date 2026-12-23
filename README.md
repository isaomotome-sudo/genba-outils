# Genba — SŪRYŌ, DANMEN, TODOKE, REPÈRE, KŌTEI et TEHAI

Six outils de chantier d'Isao Motome, servis par GitHub Pages (https://isaomotome-sudo.github.io/genba-outils/, adresse principale) et par Cloudflare Pages (https://genba-outils.pages.dev/) et installables comme applications (Chrome, Edge, Android). Une fois installés, ils se mettent à jour d'eux-mêmes : la version publiée s'ouvre au lancement suivant, et une fenêtre restée ouverte affiche « Nouvelle version installée » avec un bouton Recharger.

© 2026 Isao Motome. Tous droits réservés. TODOKE : aucune réutilisation, voir `LICENSE-TODOKE.txt`.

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

### KŌTEI
KŌTEI (工程) dit, pièce par pièce, qui doit entrer, dans quel ordre et quel jour. Trois lectures des mêmes données : le trajet des équipes, qui entre, ce qu'il reste. Rien ne se déplace sans la personne qui saisit : l'outil signale et propose.

La page publique ne contient qu'un exemple neutre. Le chantier (pièces, plans, gammes) tient dans un fichier `.json` à garder hors de ce dépôt. Le dossier commun reçoit `_kotei/chantier.json` et `_kotei/journal/`, un journal par poste ; chaque poste n'écrit que le sien, la saisie la plus récente l'emporte, et deux saisies contradictoires faites sans se voir sont signalées. Sans accès au dossier (téléphone), les saisies se transmettent par fichier. `site/kotei/` est la page d'installation et de présentation, publiée sous `kotei/bienvenue/` ; ses images montrent l'exemple neutre. Lettres : IBM Plex (OFL), 工程 d'après Noto Sans JP (OFL).

L’impression (menu « Imprimer ») sort en A4 ou A3 l’ordre des travaux sur le plan de chaque niveau, les trois lectures et un programme par équipe. Un commentaire libre par corps d’état et par niveau (clé `m/<niveau>/<métier>`) s’affiche et s’imprime.

### TEHAI
TEHAI (手配) suit les commandes sur le plan. Un objet (porte, fenêtre, bardage) se compose d'éléments que l'on divise à volonté ; chaque pastille porte l'état de chacun : à commander, commandé, livré, posé. Trois lectures : le plan, le casier par niveau, les commandes par fournisseur et par semaine. La date limite de commande est le jour de pose moins le délai.

La page publique ne contient qu'un exemple inventé ; le chantier tient dans un fichier `.json` à garder hors de ce dépôt. Le dossier commun reçoit `_tehai/`, avec la même règle que KŌTEI : un journal par poste. `site/tehai/` est la page d'installation. Lettres : IBM Plex (OFL), 手配 d'après Noto Sans JP (OFL).

### La main (REPÈRE, SŪRYŌ, DANMEN)
À plusieurs sur un dossier synchronisé, un seul poste modifie un projet et les autres lisent. Chaque poste n'écrit que `_main/<poste>.json` dans le dossier du projet ; a la main, parmi les postes vus depuis moins de huit minutes, celui qui l'a prise le premier. Avant de la prendre, on attend que les derniers fichiers annoncés soient arrivés ; avant d'écrire, on vérifie que le fichier du dossier est celui que l'on connaît, sinon la version locale est gardée à part. La pièce `LaMain` est la même dans les trois pages.

### Le site
`python3 pages/site.py` écrit `site/`, puis `python3 build.py` le publie dans `dist/` autour des applications.
- `/` : les situations de chantier (`pages/accueil.py`, dessins dans `pages/illustration/`, montés et colorés par `pages/dessin.py`)
- `/outils/` : les six outils ; `/partage/` : installer, recevoir et partager un dossier, travailler à plusieurs (`pages/outils.py`)
- `/<outil>/bienvenue/` : installer l’outil et s’en servir (`pages/contenu/<outil>.html`)

Chaque chose n’est dite que sur une page. Les captures et les noms sont inventés. Police : M PLUS 1 (licence OFL).
