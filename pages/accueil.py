from dessin import dessin,PTS
E=[('danmen','On a ouvert le plancher. Personne n’a noté ce qu’on a vu.','Sur le croquis, une cote mesurée et une cote devinée se ressemblent. Trois semaines plus tard, le bureau d’études calcule, et nul ne sait plus laquelle croire.','DANMEN garde la trace du relevé',(700,712,250)),
('suryo','Le total est là. Ce qu’il recouvre a disparu.','Le métré est passé du crayon au tableur. Au moment de commander le béton, on ne sait plus si la trémie est déduite, ni quel voile on a compté deux fois.','SŪRYŌ laisse le chiffre sur le plan',(1010,300,440)),
('repere','Le camion est arrivé. La grue est devant.','Le plan d’installation date de la phase précédente. Le livreur cherche l’entrée, un piéton passe sous la charge, et tout le monde téléphone.','REPÈRE suit les phases du chantier',(230,600,850)),
('tehai','La pièce est prête. La fenêtre n’est pas commandée.','Il manquait une cote, ou une validation, que chacun croyait demandée. Le délai du fournisseur, lui, ne commence qu’à la commande.','TEHAI montre ce qui reste à commander',(622,522,250)),
('kotei','Le peintre entre. Le carreleur n’a pas fini.','Le planning disait l’étage et la semaine ; il ne disait ni la pièce, ni le jour. Deux équipes se retrouvent au même endroit, et une troisième attend ailleurs.','KŌTEI suit les équipes, pièce par pièce',(862,522,300)),
('todoke','Il soude déjà. Le permis de feu est au bureau.','La feuille est à remplir, à imprimer, à faire signer, puis à retrouver. Un jour chargé, on la remet à plus tard ; et c’est elle qu’on demande la première.','TODOKE prépare la feuille',(1084,656,230))]
CSS='''
@property --bg{syntax:'<color>';inherits:true;initial-value:#FFC400}@property --tr{syntax:'<color>';inherits:true;initial-value:#14201F}@property --pap{syntax:'<color>';inherits:true;initial-value:#FFFFFF}@property --acc{syntax:'<color>';inherits:true;initial-value:#E5401F}
.film{--bg:#FFC400;--tr:#14201F;--pap:#FFFFFF;--acc:#E5401F;position:relative;background:var(--bg);color:var(--tr);transition:--bg .55s,--tr .55s,--pap .55s,--acc .55s}
.film.n{--tr:#FFFFFF;--acc:#FFC400;--pap:color-mix(in srgb,var(--bg) 82%,#fff)}
.nav{position:fixed;left:0;right:0;background:none;color:#14201F;transition:color .55s}.nav.n{color:#fff}.nav.f{background:#fff;color:#14201F}
.sc{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden}.sc svg{position:absolute;inset:0;width:100%;height:100%;display:block;clip-path:inset(0);transition:clip-path .6s cubic-bezier(.6,0,.2,1)}.n .sc svg{clip-path:inset(76px 0 0 47%)}
.sc .L,.sc .J,.sc .V,.sc .B{fill:none;stroke:var(--tr);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}.sc .J{stroke-width:6.4}.sc .V{stroke:var(--acc);stroke-width:17}.sc .B{stroke:var(--pap);stroke-width:2.6;stroke-linecap:butt}
.sc .P{fill:var(--pap);stroke:var(--tr);stroke-width:2.2;stroke-linejoin:round}.sc .A,.sc .H{fill:var(--acc);stroke:var(--tr);stroke-width:2.2;stroke-linejoin:round}.sc .H{fill:var(--tr)}.sc .S{fill:var(--tr)}.sc .BG,.sc .BG2{fill:var(--bg)}.sc .SOL{fill:color-mix(in srgb,var(--bg) 88%,var(--tr))}
.sc .PE{fill:var(--acc);opacity:.45}.sc .F{fill:var(--acc);stroke:var(--tr);stroke-width:1.4;stroke-linejoin:round}.sc .M,.sc .MS{fill:none;stroke:var(--acc);stroke-width:2.6;stroke-dasharray:7 5}.sc .MS{stroke-width:1.6;stroke-dasharray:3 2}.sc .BL{fill:#fff;stroke:var(--tr);stroke-width:1.4}.sc .LB{stroke:#14201F;fill:none}
.sc text{font-family:'M PLUS 1',sans-serif;font-weight:900;fill:var(--tr)}.sc .TA{fill:var(--acc)}
.pt{cursor:pointer}.pt circle{fill:var(--acc);stroke:#fff;stroke-width:5;vector-effect:non-scaling-stroke}.pt .z{fill:transparent;stroke:none}.pt:hover circle:last-child,.pt:focus-visible circle:last-child{fill:#14201F}.pt:focus-visible{outline:none}.pts{transition:opacity .3s}.n .pts{opacity:0;pointer-events:none}
.feu{transform-box:fill-box;transform-origin:35% 55%;animation:feu .5s steps(2) infinite}@keyframes feu{to{transform:rotate(38deg) scale(.86)}}
.et{position:relative;margin-top:-100vh;margin-top:-100svh;pointer-events:none}.et>section{min-height:100vh;min-height:100svh;display:flex;align-items:center}.et>section+section{margin-top:45vh}.et>section>div>*{pointer-events:auto}
.et .in{width:100%}.et #haut .in{margin-top:0}.et .in>*{max-width:min(560px,40vw)}.et h1{font-size:clamp(46px,min(7vw,12.6vh),118px);line-height:.94;letter-spacing:-.05em;max-width:7.2em!important}.et h2{font-size:clamp(34px,4.1vw,64px);line-height:1.02;letter-spacing:-.035em}
.et p{font-size:clamp(17px,1.35vw,21px);line-height:1.55;margin-top:24px;font-weight:500}.et>#haut{align-items:flex-start;padding-top:clamp(92px,12vh,140px)}#haut p{max-width:22em!important}
.lien{display:inline-block;margin-top:28px;font-weight:800;font-size:19px;text-decoration-thickness:3px;text-underline-offset:7px}.lien:hover{text-decoration-thickness:6px}
.fin{background:#fff;color:#14201F;padding:clamp(80px,12vw,170px) 0}.fin h2{font-size:clamp(40px,6.6vw,104px);line-height:.98;letter-spacing:-.045em;max-width:11em}.fin p{font-size:21px;max-width:33em;margin-top:28px}
@media(max-width:820px){.n .sc svg{clip-path:inset(60px 0 50% 0)}.et>section{align-items:flex-start;padding-top:53vh;padding-top:53svh}.et .in{margin-block:0}.et .in>*{max-width:none}.et>section+section{margin-top:30vh}.et>#haut{align-items:flex-start;padding-top:84px}.et h1{font-size:clamp(40px,min(13vw,8.6vh),92px)}.et #haut p{font-size:16px;margin-top:12px}.et #haut .lien{margin-top:14px;font-size:17px}.et h2{font-size:clamp(30px,8.4vw,46px)}.et p{margin-top:16px}}
@media(max-width:720px){.nav.f{padding-bottom:4px}}
@media(prefers-reduced-motion:reduce){.film,.nav,.sc svg{transition:none}.feu{animation:none}}
'''
JS='''
(function(){var S=document.querySelector('.sc svg'),F=document.querySelector('.film'),N=document.querySelector('.nav'),X=[].slice.call(document.querySelectorAll('.et>section')),calme=matchMedia('(prefers-reduced-motion:reduce)').matches,V=null,k=-1,r=0;
function vue(c){var W=innerWidth,H=S.clientHeight,m=W<=820,e,q;if(!c){if(m){e=Math.min(W/900,H*.46/700);return[735-W/e*.5,840-H*.93/e,Math.log(e)]}e=Math.max(W/1690,H/1180);return[960-W/e*.8,840-H*.885/e,Math.log(e)]}
q=X[c].dataset.v.split(',').map(Number);var x0=m?0:W*.47,y0=m?60:76,w=W-x0,h=(m?H*.5:H)-y0;e=Math.min(w/q[2],h/(q[2]*(m?.66:.8)));return[q[0]-(x0+w/2)/e,q[1]-(y0+h/2)/e,Math.log(e)]}
function pose(){var e=Math.exp(V[2]);S.setAttribute('viewBox',[V[0],V[1],innerWidth/e,S.clientHeight/e].join(' '))}
function but(){var y=scrollY+innerHeight*.5,m=X.map(function(s){return s.offsetTop+s.offsetHeight/2}),i=0;while(i<m.length-1&&y>m[i+1])i++;var t=i<m.length-1?Math.max(0,Math.min(1,(y-m[i])/(m[i+1]-m[i]))):0;t=Math.max(0,Math.min(1,(t-.22)/.56));t=t*t*(3-2*t);var z=t>.5?i+1:i;if(calme)t=Math.round(t);
if(z!==k){k=z;var s=X[z];F.classList.toggle('n',z>0);F.style.setProperty('--bg',z?s.dataset.c:'#FFC400')}
var b=scrollY+40>F.offsetTop+F.offsetHeight-40;N.classList.toggle('f',b);N.classList.toggle('n',!b&&k>0);
var a=vue(i),c=vue(Math.min(i+1,X.length-1)),W=innerWidth,H=S.clientHeight,ea=Math.exp(a[2]),ec=Math.exp(c[2]);var ac=[a[0]+W/ea/2,a[1]+H/ea/2],cc=[c[0]+W/ec/2,c[1]+H/ec/2],le=a[2]+(c[2]-a[2])*t-(i>0&&t>0&&t<1?.35*Math.sin(Math.PI*t):0),e=Math.exp(le);
return[ac[0]+(cc[0]-ac[0])*t-W/e/2,ac[1]+(cc[1]-ac[1])*t-H/e/2,le]}
function tour(){r=0;var b=but();if(!V||calme)V=b;var d=0;for(var i=0;i<3;i++){V[i]+=(b[i]-V[i])*.2;d+=Math.abs(b[i]-V[i])*(i>1?300:1)}pose();if(d>.4)dem()}
function dem(){if(!r)r=requestAnimationFrame(tour)}addEventListener('scroll',dem,{passive:true});addEventListener('resize',function(){V=null;dem()});dem()})();
'''
def corps(noms,coul):
    pts=''.join(f'<a class="pt" href="#{a}" aria-label="{t}"><circle class="z" cx="{PTS[a][0]}" cy="{PTS[a][1]}" r="34"/><circle cx="{PTS[a][0]}" cy="{PTS[a][1]}" r="13"/></a>' for a,t,*_ in E)
    s=''.join(f'<section id="{a}" data-c="{coul[a]}" data-v="{v[0]},{v[1]},{v[2]}"><div class="in"><h2>{t}</h2><p>{p}</p><a class="lien" href="outils/#{a}">{l}</a></div></section>' for a,t,p,l,v in E)
    return f'''<main id="contenu"><div class="film"><div class="sc"><svg viewBox="-340 20 1690 1000" preserveAspectRatio="xMidYMid slice" role="group" aria-label="La coupe d’un immeuble en travaux, et six endroits où quelque chose manque">{dessin().replace('class="F"','class="F feu"')}<g class="pts">{pts}</g></svg></div>
<div class="et"><section id="haut"><div class="in"><h1>Sur un chantier, tout se sait trop tard.</h1><p>Une cote qu’on croyait mesurée, une fenêtre jamais commandée, un peintre qui trouve le carreleur dans la pièce. Six situations que nous connaissons tous.</p><a class="lien" href="#danmen">Parcourir le chantier</a></div></section>{s}</div></div>
<section class="fin"><div class="in"><h2>Chacune a son outil.</h2><p>Six applications faites sur un chantier, pour ceux qui le conduisent. Chacune répond à une seule de ces questions, et l’on peut n’en prendre qu’une.</p><div class="act"><a class="b p" href="outils/">Voir les six outils</a><a class="b" href="partage/">Les installer et les partager</a></div></div></section></main>'''
