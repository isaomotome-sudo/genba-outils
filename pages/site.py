#!/usr/bin/env python3
"""Écrit site/ : l'accueil, les outils, le partage et une page par outil, sous une même navigation."""
import hashlib,re,sys
from pathlib import Path
ICI=Path(__file__).resolve().parent;sys.path[:0]=[str(ICI),str(ICI.parent)]
import build,accueil
S=ICI.parent/'site';O=build.OUTILS
ORDRE=['danmen','suryo','repere','tehai','kotei','todoke']
COUL={a:O[a]['couleur'] for a in ORDRE}|{'tehai':'#2B3836'}
nb=lambda t:re.sub(r' ([:;?!»])','\u00a0\\1',t).replace('« ','«\u00a0')
css=(ICI/'commun.css').read_text();(S/'commun').mkdir(exist_ok=True);(S/'commun/site.css').write_text(css);VC=hashlib.sha256(css.encode()).hexdigest()[:8]
def page(chemin,titre,desc,corps,css='',js='',ici='',tc='#FFFFFF',tete='',nav=''):
    r='../'*chemin.count('/')
    lien=lambda h,t,k:f'<a href="{r}{h}"'+(' aria-current="page"' if ici==k else '')+f'>{t}</a>'
    n=f'<a class="saut" href="#contenu">Aller au contenu</a><header class="nav"><nav class="in" aria-label="Navigation principale"><a class="mq" href="{r or "./"}">Genba</a>{lien("","Le chantier","c") if r else "<a href=./ aria-current=page>Le chantier</a>"}{lien("outils/","Les outils","o")}{lien("partage/","Installer<span class=pl> et partager</span>","p")}</nav></header>'
    lapp=''.join(f'<li><a href="{r}{a}/bienvenue/">{O[a]["nom"]}</a></li>' for a in ORDRE)
    f=f'<footer class="pied"><div class="in"><div><ul>{lapp}</ul><p>Les chantiers, les entreprises et les personnes montrés sur ce site sont inventés. Les signes de sécurité viennent de Wikimedia Commons.</p></div></div></footer>'
    h=f'<!doctype html>\n<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{titre}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex"><meta name="theme-color" content="{tc}">{tete}<link rel="preload" href="{r}commun/mplus.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{r}commun/site.css?v={VC}">'+(f'<style>{css}</style>' if css else '')+f'</head><body>{nb(n+nav+corps+f)}'+(f'<script>{js}</script>' if js else '')+'</body></html>\n'
    p=S/chemin;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(h);print(chemin,len(h)//1024,'Ko')
if __name__=='__main__':
    page('index.html','Genba, le chantier et ses outils','Six situations de chantier où l’on apprend les choses trop tard, et les outils qui y répondent.',accueil.corps(O,COUL),accueil.CSS,accueil.JS,'c','#FFC400',tete='<link rel="icon" href="danmen/icon-192.png">')
    import outils;outils.ecrire(page,S,O,ORDRE,COUL)
