# Genba — SŪRYŌ et DANMEN

Deux outils de chantier d'Antoine, servis par Cloudflare Pages et installables comme applications (Chrome, Edge, Android). Une fois installés, ils se mettent à jour d'eux-mêmes : la version publiée s'ouvre au lancement suivant, et une fenêtre restée ouverte affiche « Nouvelle version installée » avec un bouton Recharger.

`apps/` tient les sources telles que livrées (un fichier HTML par outil). `dist/` est ce que Cloudflare publie ; on le refait par `python3 build.py` (Python 3 et `cairosvg` pour les icônes). Le script ajoute à chaque outil son manifeste, ses icônes et son service worker, sans toucher au reste du fichier.

Pour livrer une version : remplacer `apps/suryo.html` ou `apps/danmen.html`, lancer `python3 build.py`, pousser sur `main`.

Réglage Cloudflare Pages : aucune commande de build, répertoire de sortie `dist`.

Les données ne quittent pas le poste : SŪRYŌ écrit dans le dossier de travail choisi au premier lancement, ou dans la copie du navigateur.
