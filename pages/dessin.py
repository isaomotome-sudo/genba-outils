"""La coupe du chantier et ses six gros plans : tracés tirés des illustrations (pages/illustration), colorés ici."""
import hashlib
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
D=Path(__file__).resolve().parent;ILL=D/'illustration';COM=D.parent/'site/commun';K='#14201F';P=None
PTS=dict(danmen=(664,742),suryo=(868,206),repere=(330,860),tehai=(612,476),kotei=(872,500),todoke=(1036,632))
def lettres(t,x,y,h):
    """Un mot en tracé, centré en x, de hauteur de capitale h : une image SVG ne charge pas de police."""
    global P
    if P is None: P=instantiateVariableFont(TTFont(COM/'mplus.woff2'),{'wght':900})
    c=P.getBestCmap();g=P.getGlyphSet();e=h/P['OS/2'].sCapHeight;l=sum(g[c[ord(a)]].width for a in t)*e;x-=l/2;o=''
    for a in t:
        s=SVGPathPen(g,ntos=lambda v:str(round(v)));g[c[ord(a)]].draw(TransformPen(s,(e,0,0,-e,x,y)));o+=s.getCommands();x+=g[c[ord(a)]].width*e
    return f'<path class="K" d="{o}"/>'
def vue():
    cl=''.join(f'M{x} 846V912' for x in [*range(-1500,-4,18),*range(1544,3000,18)])
    return ('<path class="T" d="M-3000 919H4500V3000H-3000z"/><path class="CL" d="M-1500 856H3M-1500 900H3M1533 856H3000M1533 900H3000'+cl+'"/><path class="K" d="M-3000 917.4H3V921.4H-3000zM1533 917.4H4500V921.4H1533z"/>'
      '<g transform="scale(.25)">'+(ILL/'vue.txt').read_text()+'</g>')
def scene(a,coul):
    n=int(coul[1:],16);k=(20,32,31);sol='#%02X%02X%02X'%tuple(round((n>>s&255)*.82+k[i]*.18) for i,s in enumerate((16,8,0)))
    plus=dict(danmen=lettres('0,90',3338,3984,128),suryo=lettres('? m³',3260,1230,330).replace('class="K"','class="W"')).get(a,'')
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 6144 4096"><style>.C{{fill:{coul}}}.T{{fill:{sol}}}.W{{fill:#fff}}.G{{fill:#DDE3E1}}.R{{fill:#E5401F}}.J{{fill:#FFC400}}.K{{fill:{K}}}</style><path class="C" d="M0 0H6144V4096H0z"/>'+(ILL/f'{a}.txt').read_text()+plus+'</svg>'
    f=f'scene-{a}-{hashlib.sha256(s.encode()).hexdigest()[:8]}.svg'
    for v in COM.glob(f'scene-{a}-*.svg'): v.unlink()
    (COM/f).write_text(s);return f
