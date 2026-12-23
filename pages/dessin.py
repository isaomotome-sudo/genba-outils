"""La coupe du chantier et ses six gros plans : tracés tirés des illustrations (pages/illustration), colorés ici."""
import hashlib,json
from pathlib import Path
D=Path(__file__).resolve().parent;ILL=D/'illustration';COM=D.parent/'site/commun';K='#14201F';PI=json.loads((ILL/'pieces.json').read_text())
PTS=dict(danmen=(727,640),suryo=(835,190),repere=(262,842),tehai=(524,447),kotei=(868,500),todoke=(905,652))
CA=json.loads((ILL/'cadres.json').read_text()) # v : cadre dans le dessin de la scène ; m : place dans le monde (x, y, largeur, hauteur)
ST='<style>path{fill-rule:evenodd}.T{fill:#14201F;fill-opacity:.12}.W{fill:#fff}.G{fill:#DDE3E1}.R{fill:#E5401F}.J{fill:#FFC400}.X{fill:%s}.K{fill:#14201F}</style>'
FAIT={}
def ecrire(nom,s):
    f=f'{nom}-{hashlib.sha256(s.encode()).hexdigest()[:8]}.svg'
    for v in COM.glob(f'{nom}-*.svg'): v.unlink()
    (COM/f).write_text(s);return f
def boite(a,n):
    """Place d'une partie mobile dans le cadre de sa scène, en fractions."""
    X,Y,W,H=CA[a]['v'];x,y,w,h=PI[n]['v'];return (x-X)/W,(y-Y)/H,w/W,h/H
def piece(a,n):
    """Une partie mobile du dessin, posée à sa place exacte par-dessus la scène."""
    x,y,w,h=boite(a,n);FAIT[a,n]=f=ecrire('piece-'+n,f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str,PI[n]["v"]))}">'+ST%K+PI[n]['d']+'</svg>')
    return f'<img class="mo {n}" src="commun/{f}" alt="" style="left:{x*100:.3f}%;top:{y*100:.3f}%;width:{w*100:.3f}%;height:{h*100:.3f}%">'
def scene(a,coul):
    FAIT[a,'']=f=ecrire('scene-'+a,f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str,CA[a]["v"]))}">'+ST%coul+(ILL/f'{a}.txt').read_text()+'</svg>');return f
def vue(vert):
    """Le monde : l'immeuble, et dans ses pièces les six scènes elles-mêmes. À appeler après scene() et piece()."""
    cl=''.join(f'M{x} 846V912' for x in [*range(-1500,-34,18),*range(1544,3000,18)])
    im=lambda f,x,y,w,h:f'<image href="commun/{f}" x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" preserveAspectRatio="none"/>'
    o=''
    for a in ('suryo','repere','tehai','kotei','todoke','danmen'):
        X,Y,W,H=CA[a]['m'];o+=im(FAIT[a,''],X,Y,W,H)
        for (b,n),f in FAIT.items():
            if b==a and n: x,y,w,h=boite(a,n);o+=im(f,X+x*W,Y+y*H,w*W,h*H)
    return ('<path class="CL" d="M-1500 856H-29M-1500 900H-29M1533 856H3000M1533 900H3000'+cl+'"/><path class="K" d="M-3000 917.6H0V922.6H-3000zM1533 917.6H4500V922.6H1533z"/><path class="T" d="M-3000 922.4H0V3000H-3000zM1536 922.4H4500V3000H1536zM0 1024H1536V3000H0z"/>'
      f'<g transform="scale(.25)" style="--x:{vert}">'+(ILL/'vue.txt').read_text()+'</g>'+o)
