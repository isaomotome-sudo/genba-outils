from dessin import vue,scene,PTS
E=[('danmen','On a ouvert le plancher. Personne n’a noté ce qu’on a vu.','Sur le croquis, une cote mesurée et une cote devinée se ressemblent. Trois semaines plus tard, le bureau d’études calcule, et nul ne sait plus laquelle croire.','DANMEN garde la trace du relevé',(570,646,190)),
('suryo','Le total est là. Ce qu’il recouvre a disparu.','Le métré est passé du crayon au tableur. Au moment de commander le béton, on ne sait plus si la trémie est déduite, ni quel voile on a compté deux fois.','SŪRYŌ laisse le chiffre sur le plan',(669,118,342)),
('repere','Le camion est arrivé. La grue est devant.','Le plan d’installation date de la phase précédente. Le livreur cherche l’entrée, un piéton passe sous la charge, et tout le monde téléphone.','REPÈRE suit les phases du chantier',(4,544,632)),
('tehai','La pièce est prête. La fenêtre n’est pas commandée.','Il manquait une cote, ou une validation, que chacun croyait demandée. Le délai du fournisseur, lui, ne commence qu’à la commande.','TEHAI montre ce qui reste à commander',(534,483,182)),
('kotei','Le peintre entre. Le carreleur n’a pas fini.','Le planning disait l’étage et la semaine ; il ne disait ni la pièce, ni le jour. Deux équipes se retrouvent au même endroit, et une troisième attend ailleurs.','KŌTEI suit les équipes, pièce par pièce',(733,478,190)),
('todoke','Il soude déjà. Le permis de feu est au bureau.','La feuille est à remplir, à imprimer, à faire signer, puis à retrouver. Un jour chargé, on la remet à plus tard ; et c’est elle qu’on demande la première.','TODOKE prépare la feuille',(946,628,151))]
CSS='''
@property --bg{syntax:'<color>';inherits:true;initial-value:#FFC400}
.film{--bg:#FFC400;position:relative;background:var(--bg);color:#14201F;transition:--bg .55s,color .55s}.film.n{color:#fff}
.nav{position:fixed;left:0;right:0;background:none;color:#14201F;transition:color .55s}.nav.n{color:#fff}.nav.f{background:#fff;color:#14201F}
.sc{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden;contain:strict}.sc svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.sc .T{fill:color-mix(in srgb,var(--bg) 88%,#14201F)}.sc .W{fill:#fff}.sc .G{fill:#DDE3E1}.sc .R{fill:#E5401F}.sc .J{fill:#FFC400}.sc .K{fill:#14201F}.sc .CL{fill:none;stroke:#14201F;stroke-width:1}
.sc img{position:absolute;left:0;top:0;max-width:none;transform-origin:0 0;opacity:0;visibility:hidden}
.pt{cursor:pointer}.pt circle{fill:#E5401F;stroke:#fff;stroke-width:5;vector-effect:non-scaling-stroke}.pt .o{stroke:#14201F;stroke-width:11}.pt .z{fill:transparent;stroke:none}.pt:hover circle:last-child,.pt:focus-visible circle:last-child{fill:#14201F}.pt:focus-visible{outline:none}.pts{transition:opacity .3s}.n .pts{opacity:0;pointer-events:none}
.et{position:relative;margin-top:-100vh;margin-top:-100svh;pointer-events:none}.et>section{min-height:100vh;min-height:100svh;display:flex;align-items:center}.et>section+section{margin-top:60vh}.et>section>div>*{pointer-events:auto}
.et .in{width:100%}.nav .in,.et .in{max-width:1640px}.et #haut .in{margin-top:0}.et .in>*{max-width:calc(40vw - max(0px,(100vw - 1640px)/2) - var(--g) - 28px)}.et h1{font-size:clamp(46px,min(5.15vw,8.4vh),104px);line-height:.96;letter-spacing:-.05em;max-width:5.6em!important}.et h2{font-size:clamp(32px,3.4vw,54px);line-height:1.04;letter-spacing:-.035em;hyphens:none}
.et p{font-size:clamp(17px,1.35vw,22px);line-height:1.55;margin-top:24px;font-weight:500}.et>#haut{align-items:flex-start;padding-top:clamp(92px,13vh,150px)}#haut p{max-width:18.5em!important;font-size:17px}
.lien{display:inline-block;margin-top:28px;font-weight:800;font-size:19px;text-decoration-thickness:3px;text-underline-offset:7px}.lien:hover{text-decoration-thickness:6px}#haut .lien{margin-top:20px}
.fin{background:#fff;color:#14201F;padding:clamp(80px,12vw,170px) 0;position:relative}.fin h2{font-size:clamp(40px,6.6vw,104px);line-height:.98;letter-spacing:-.045em;max-width:11em}.fin p{font-size:21px;max-width:33em;margin-top:28px}
@media(max-width:820px){.et>section{align-items:flex-start;padding-top:calc(60px + 66.7vw + 28px)}.et .in{margin-block:0}.et .in>*{max-width:none}.et>#haut{padding-top:84px}.et h1{font-size:clamp(40px,min(13vw,8.6vh),92px);max-width:none!important}.et #haut p{font-size:16px;margin-top:12px;max-width:none!important}.et #haut .lien{margin-top:14px;font-size:17px}.et h2{font-size:clamp(30px,8.4vw,46px)}.et p{margin-top:16px}}
@media(max-width:720px){.nav.f{padding-bottom:4px}}
@media(prefers-reduced-motion:reduce){.film,.nav{transition:none}}
'''
JS='''
(function(){var B=document.querySelector('.sc'),S=B.querySelector('svg'),I=[].slice.call(B.querySelectorAll('img')),F=document.querySelector('.film'),N=document.querySelector('.nav'),X=[].slice.call(document.querySelectorAll('.et>section')),calme=matchMedia('(prefers-reduced-motion:reduce)').matches,V=null,k=-1,r=0,W,H,C,P,m;
function lis(t){t=Math.max(0,Math.min(1,t));return t*t*(3-2*t)}
function mes(){W=B.clientWidth;H=B.clientHeight;m=W<=820;var w=m?W:Math.min(W*.6,(H-96)*1.5),h=w/1.5,y=m?60:68+(H-68-h)/2;P=[W-w,y,w,h];
C=X.map(function(s,i){var e,x,y;if(!i){if(m){e=Math.min(W/760,H*.455/900);return cam(768-W/e*.5,919-H*.93/e,e)}e=Math.min((H*.905-86)/853,Math.max(W*.88/1536,H*.8/960));return cam(1400-W/e,919-H*.905/e,e)}
var q=s.dataset.v.split(',').map(Number);e=w/q[2];I[i-1].style.width=w+'px';I[i-1].style.height=h+'px';I[i-1].q=q;return cam(q[0]-P[0]/e,q[1]-P[1]/e,e)})}
function cam(x,y,e){return[x+W/e/2,y+H/e/2,Math.log(e)]}
function pose(){var e=Math.exp(V[2]),x=V[0]-W/e/2,y=V[1]-H/e/2,M=0;I.forEach(function(g,j){var q=g.q,s=q[2]*e/P[2],a=(q[0]-x)*e,b=(q[1]-y)*e,d=Math.hypot(a-P[0],b-P[1])/P[2],o=lis((s-.7)/.22)*lis((.8-d)/.35)*(j===k-1||j===k?V[3]:0);M=Math.max(M,o);g.style.visibility=o>.004?'visible':'hidden';g.style.opacity=o;if(o>.004)g.style.transform='translate('+a+'px,'+b+'px) scale('+s+')'});
var v=1-lis((M-.55)/.45);S.style.opacity=v;S.style.visibility=v>.004?'visible':'hidden';if(v>.004)S.setAttribute('viewBox',[x,y,W/e,H/e].join(' '))}
function but(){var y=scrollY+innerHeight*.5,M=X.map(function(s){return s.offsetTop+s.offsetHeight/2}),i=0;while(i<M.length-1&&y>M[i+1])i++;var t=i<M.length-1?lis(((y-M[i])/(M[i+1]-M[i])-.2)/.6):0;if(calme)t=Math.round(t);var z=t>.5?i+1:i;
if(z!==k){k=z;F.classList.toggle('n',z>0);F.style.setProperty('--bg',z?X[z].dataset.c:'#FFC400')}
var b=scrollY+40>F.offsetTop+F.offsetHeight-40;N.classList.toggle('f',b);N.classList.toggle('n',!b&&k>0);
var a=C[i],c=C[Math.min(i+1,C.length-1)],l=a[2]+(c[2]-a[2])*t;if(i&&t>0&&t<1){var g=Math.log(W*.62/(Math.hypot(a[0]-c[0],a[1]-c[1])+240));l-=Math.max(.3,(a[2]+c[2])/2-g)*Math.sin(Math.PI*t)}
return[a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t,l,i?1:lis((t-.5)/.4)]}
function tour(){r=0;var b=but(),d=0;if(!V||calme)V=b;for(var i=0;i<4;i++){V[i]+=(b[i]-V[i])*.22;d+=Math.abs(b[i]-V[i])*(i>1?400:2)}pose();if(d>.3)dem()}
function dem(){if(!r)r=requestAnimationFrame(tour)}addEventListener('scroll',dem,{passive:true});addEventListener('resize',function(){mes();V=null;dem()});mes();dem()})();
'''
def corps(noms,coul):
    coul=coul|{'repere':'#4A6E81','tehai':'#4C6A61'} # assez clairs pour que le trait noir s'y lise
    pts=''.join(f'<a class="pt" href="#{a}" aria-label="{t}"><circle class="z" cx="{PTS[a][0]}" cy="{PTS[a][1]}" r="38"/><circle class="o" cx="{PTS[a][0]}" cy="{PTS[a][1]}" r="14"/><circle cx="{PTS[a][0]}" cy="{PTS[a][1]}" r="14"/></a>' for a,t,*_ in E)
    s=''.join(f'<section id="{a}" data-c="{coul[a]}" data-v="{v[0]},{v[1]},{v[2]}"><div class="in"><h2>{t}</h2><p>{p}</p><a class="lien" href="outils/#{a}">{l}</a></div></section>' for a,t,p,l,v in E)
    im=''.join(f'<img src="commun/{f}" width="1536" height="1024" alt="" decoding="async">' for f in (scene(a,coul[a]) for a,*_ in E))
    return f'''<main id="contenu"><div class="film"><div class="sc"><svg viewBox="-100 0 1636 1024" preserveAspectRatio="xMidYMid slice" role="group" aria-label="La coupe d’un immeuble en travaux, et six endroits où quelque chose manque">{vue()}<g class="pts">{pts}</g></svg>{im}</div>
<div class="et"><section id="haut"><div class="in"><h1>Sur un chantier, tout se sait trop tard.</h1><p>Une cote qu’on croyait mesurée, une fenêtre jamais commandée, un peintre qui trouve le carreleur dans la pièce. Six situations que nous connaissons tous.</p><a class="lien" href="#danmen">Parcourir le chantier</a></div></section>{s}</div></div>
<section class="fin"><div class="in"><h2>Chacune a son outil.</h2><p>Six applications faites sur un chantier, pour ceux qui le conduisent. Chacune répond à une seule de ces questions, et l’on peut n’en prendre qu’une.</p><div class="act"><a class="b p" href="outils/">Voir les six outils</a><a class="b" href="partage/">Les installer et les partager</a></div></div></section></main>'''
