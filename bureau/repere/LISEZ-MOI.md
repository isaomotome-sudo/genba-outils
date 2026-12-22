# REPÈRE pour Windows

Copier `apps/repere.html` en `bureau/repere/app/repere.html`, mettre la version à jour dans `app/package.json` et `installateur.nsi`, puis :

1. `npm install --no-save electron-builder@26` et `npx electron-builder --win dir --x64` ;
2. `makensis -INPUTCHARSET UTF8 installateur.nsi` (WinShell.dll dans `plugins/`).

L'installateur dépasse les 100 Mo admis par git : on le joint à une version publiée (Releases), jamais au dépôt.
