'use strict';
const { app, BrowserWindow, Menu, dialog, shell, session } = require('electron');
const path = require('path');
const { fileURLToPath } = require('url');
const fs = require('fs');

const PAGE = path.join(__dirname, 'repere.html');
const estRepere = u => {
  try { return path.normalize(fileURLToPath(u.split(/[?#]/)[0])).toLowerCase() === path.normalize(PAGE).toLowerCase(); } catch { return false; }
};

app.commandLine.appendSwitch('lang', 'fr');
app.setAppUserModelId('fr.genba.repere');
if (!app.requestSingleInstanceLock()) app.quit();

let win = null;
const etatFichier = () => path.join(app.getPath('userData'), 'fenetre.json');
function lireEtat() { try { return JSON.parse(fs.readFileSync(etatFichier(), 'utf8')); } catch { return {}; } }
function ecrireEtat() {
  try { fs.writeFileSync(etatFichier(), JSON.stringify({ ...win.getNormalBounds(), maximisee: win.isMaximized() })); } catch {}
}
function visible(e) {
  if (!Number.isFinite(e.x) || !Number.isFinite(e.y)) return false;
  return require('electron').screen.getAllDisplays().some(({ workArea: a }) =>
    e.x + 100 < a.x + a.width && e.x + e.width > a.x + 100 && e.y >= a.y - 10 && e.y + 60 < a.y + a.height);
}

function ouvrir() {
  const e = lireEtat();
  win = new BrowserWindow({
    width: e.width || 1500, height: e.height || 950, ...(visible(e) ? { x: e.x, y: e.y } : {}),
    minWidth: 1000, minHeight: 650, show: false, title: 'REPÈRE', backgroundColor: '#ffffff',
    icon: path.join(__dirname, 'icone.png'),
    webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true, spellcheck: false }
  });
  if (e.maximisee !== false) win.maximize();
  win.setMenuBarVisibility(false);
  win.once('ready-to-show', () => win.show());
  win.on('close', ecrireEtat);
  win.on('closed', () => { win = null; });
  // La page retient la fermeture tant que des modifications ne sont pas enregistrées ; Electron ne pose pas la question de lui-même.
  win.webContents.on('will-prevent-unload', ev => {
    const r = dialog.showMessageBoxSync(win, {
      type: 'question', title: 'REPÈRE', noLink: true, defaultId: 0, cancelId: 2,
      buttons: ['Enregistrer et quitter', 'Quitter sans enregistrer', 'Annuler'],
      message: 'Ce projet a des modifications non enregistrées.'
    });
    if (r === 1) ev.preventDefault();
    if (r === 0) win.webContents.executeJavaScript('window.RepereFolderHost ? window.RepereFolderHost.flush() : false')
      .catch(() => false)
      .then(ok => {
        if (ok && win) return win.destroy();
        if (win) dialog.showMessageBox(win, { type: 'error', title: 'REPÈRE', message: "L'enregistrement a échoué ; REPÈRE reste ouvert.", detail: 'Vérifiez que le dossier du projet est accessible, puis enregistrez par Ctrl S.' });
      });
  });
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https?:/.test(url)) shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (ev, url) => { if (!estRepere(url)) { ev.preventDefault(); if (/^https?:/.test(url)) shell.openExternal(url); } });
  win.loadFile(PAGE);
}

const menu = Menu.buildFromTemplate([
  { label: 'Affichage', submenu: [
    { label: 'Plein écran', role: 'togglefullscreen', accelerator: 'F11' },
    { label: 'Outils de diagnostic', role: 'toggleDevTools', accelerator: 'F12' }
  ] }
]);

app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });
app.whenReady().then(() => {
  Menu.setApplicationMenu(menu);
  // Seule la page REPÈRE peut lire et écrire le dossier que l'utilisateur a choisi ; tout le reste est refusé.
  const permis = new Set(['fileSystem', 'clipboard-read', 'clipboard-sanitized-write', 'fullscreen', 'persistent-storage']);
  const s = session.defaultSession;
  s.setPermissionRequestHandler((wc, p, cb) => cb(permis.has(p) && estRepere(wc.getURL())));
  s.setPermissionCheckHandler((wc, p, origine) => permis.has(p) && (wc && wc.getURL() ? estRepere(wc.getURL()) : /^file:/.test(origine)));
  s.on('will-download', (ev, item) => item.setSaveDialogOptions({ defaultPath: path.join(app.getPath('downloads'), item.getFilename()) }));
  ouvrir();
});
app.on('window-all-closed', () => app.quit());
