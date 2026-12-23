"""La coupe du chantier et ses six gros plans : tracés tirés des illustrations (pages/illustration), colorés ici."""
import hashlib,json
from pathlib import Path
D=Path(__file__).resolve().parent;ILL=D/'illustration';COM=D.parent/'site/commun';K='#14201F';PI=json.loads((ILL/'pieces.json').read_text())
PTS=dict(danmen=(664,742),suryo=(868,206),repere=(330,860),tehai=(612,476),kotei=(872,500),todoke=(1036,632))
def vue():
    cl=''.join(f'M{x} 846V912' for x in [*range(-1500,-4,18),*range(1544,3000,18)])
    return ('<path class="T" d="M-3000 919H4500V3000H-3000z"/><path class="CL" d="M-1500 856H3M-1500 900H3M1533 856H3000M1533 900H3000'+cl+'"/><path class="K" d="M-3000 917.4H3V921.4H-3000zM1533 917.4H4500V921.4H1533z"/>'
      '<g transform="scale(.25)">'+(ILL/'vue.txt').read_text()+'</g>')
ST='<style>.C{fill:%s}.T{fill:%s}.W{fill:#fff}.G{fill:#DDE3E1}.R{fill:#E5401F}.J{fill:#FFC400}.K{fill:'+K+'}</style>'
def ecrire(nom,s):
    f=f'{nom}-{hashlib.sha256(s.encode()).hexdigest()[:8]}.svg'
    for v in COM.glob(f'{nom}-*.svg'): v.unlink()
    (COM/f).write_text(s);return f
def piece(n,ciel='#fff'):
    """Une partie mobile du dessin, posée à sa place exacte par-dessus la scène."""
    x,y,w,h=PI[n]['v'];f=ecrire('piece-'+n,f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}">'+ST%(ciel,ciel)+PI[n]['d']+'</svg>')
    return f'<img class="mo {n}" src="commun/{f}" alt="" style="left:{x/61.44:.3f}%;top:{y/40.96:.3f}%;width:{w/61.44:.3f}%;height:{h/40.96:.3f}%">'
def scene(a,coul):
    n=int(coul[1:],16);k=(20,32,31);sol='#%02X%02X%02X'%tuple(round((n>>s&255)*.82+k[i]*.18) for i,s in enumerate((16,8,0)))
    return ecrire('scene-'+a,'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 6144 4096">'+ST%(coul,sol)+'<path class="C" d="M0 0H6144V4096H0z"/>'+(ILL/f'{a}.txt').read_text()+'</svg>')
