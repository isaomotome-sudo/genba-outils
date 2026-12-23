from dessin import vue,scene,piece,PTS
E=[('danmen','On a ouvert le plancher. Personne n’a noté ce qu’on a vu.','Sur le croquis, une cote mesurée et une cote devinée se ressemblent. Trois semaines plus tard, le bureau d’études calcule, et nul ne sait plus laquelle croire.','DANMEN garde la trace du relevé'),
('suryo','Le total est là. Ce qu’il recouvre a disparu.','Le métré est passé du crayon au tableur. Au moment de commander le béton, on ne sait plus si la trémie est déduite, ni quel voile on a compté deux fois.','SŪRYŌ laisse le chiffre sur le plan'),
('repere','Le camion est arrivé. La grue est devant.','Le plan d’installation date de la phase précédente. Le livreur cherche l’entrée, un piéton passe sous la charge, et tout le monde téléphone.','REPÈRE suit les phases du chantier'),
('tehai','La pièce est prête. La fenêtre n’est pas commandée.','Il manquait une cote, ou une validation, que chacun croyait demandée. Le délai du fournisseur, lui, ne commence qu’à la commande.','TEHAI montre ce qui reste à commander'),
('kotei','Le peintre entre. Le carreleur n’a pas fini.','Le planning disait l’étage et la semaine ; il ne disait ni la pièce, ni le jour. Deux équipes se retrouvent au même endroit, et une troisième attend ailleurs.','KŌTEI suit les équipes, pièce par pièce'),
('todoke','Il soude déjà. Le permis de feu est au bureau.','La feuille est à remplir, à imprimer, à faire signer, puis à retrouver. Un jour chargé, on la remet à plus tard ; et c’est elle qu’on demande la première.','TODOKE prépare la feuille')]
CSS='''
.film{position:relative;height:700vh;height:700lvh;color:#14201F}.nav{position:fixed;left:0;right:0;background:transparent;color:#14201F;transition:background-color .5s,color .5s}.nav.n{color:#fff}.nav.f{background:#fff!important;color:#14201F}
.nav .in,.film .in{max-width:1640px}
.sc{position:sticky;top:0;height:100vh;height:100lvh;overflow:hidden;background:#FFC400;transition:background-color .5s;contain:strict}
.monde{position:absolute;left:0;top:0;transform-origin:0 0;will-change:transform;backface-visibility:hidden}.monde svg{display:block;width:100%;height:100%}
.pan{position:absolute;inset:0;overflow:hidden;color:#fff;visibility:hidden;transition:visibility 0s .42s}.pan.ici{visibility:visible;transition:none;z-index:1}
.cache{position:absolute;inset:0;background:var(--c);clip-path:polygon(evenodd,0 0,100% 0,100% 100%,0 100%,0 0,-1px -1px,calc(100% + 1px) -1px,calc(100% + 1px) calc(100% + 1px),-1px calc(100% + 1px),-1px -1px);transition:clip-path .42s cubic-bezier(.6,0,.7,.3),background-color .4s}
.ici .cache{clip-path:polygon(evenodd,0 0,100% 0,100% 100%,0 100%,0 0,var(--x0) var(--y0),var(--x1) var(--y0),var(--x1) var(--y1),var(--x0) var(--y1),var(--x0) var(--y0));transition:clip-path .7s cubic-bezier(.2,.6,.2,1)}
.cad{visibility:hidden;background:var(--c)}.net .cad{visibility:visible}.c-repere{background:linear-gradient(var(--c) 89.3%,color-mix(in srgb,var(--c) 88%,#14201F) 89.3%)}
.pan .in>*{opacity:0;transform:translateY(18px);transition:opacity .18s,transform .2s}.pan.ici .in>*{opacity:1;transform:none;transition:opacity .5s .3s,transform .6s cubic-bezier(.2,.7,.2,1) .3s}.pan.ici .in>p{transition-delay:.4s}.pan.ici .in>a{transition-delay:.5s}
#haut{position:absolute;inset:0;transition:opacity .3s,transform .5s;pointer-events:none}.parti #haut{opacity:0;transform:translateY(-40px);visibility:hidden;transition:opacity .25s,transform .45s,visibility 0s .45s}
.film>i{position:absolute;left:0;width:1px;height:1px;top:calc(var(--n)*100vh);top:calc(var(--n)*100lvh);scroll-margin-top:-84px}
.pan>.in{position:relative;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}.pan>.in>*{max-width:calc(38vw - max(0px,(100vw - 1640px)/2) - var(--g) - 24px)}
.film h2{font-size:clamp(32px,3.4vw,56px);line-height:1.04;letter-spacing:-.035em}.film p{font-size:clamp(17px,1.35vw,22px);line-height:1.55;margin-top:24px;font-weight:500}
.lien{display:inline-block;margin-top:28px;font-weight:800;font-size:19px;text-decoration-thickness:3px;text-underline-offset:7px}.lien:hover{text-decoration-thickness:6px}
#haut>.in{height:100%;box-sizing:border-box;display:flex;flex-direction:column;align-items:flex-start;padding-top:clamp(92px,13vh,150px);pointer-events:none}#haut>.in>*{pointer-events:auto}
.film h1{font-size:clamp(46px,min(5.15vw,8.4vh),104px);line-height:.96;letter-spacing:-.05em;max-width:5.6em}#haut p{max-width:18.5em;font-size:17px}#haut .lien{margin-top:20px}
.monde .T{fill:#14201F;fill-opacity:.12}.monde path{fill-rule:evenodd}.monde .W{fill:#fff}.monde .G{fill:#DDE3E1}.monde .R{fill:#E5401F}.monde .X{fill:var(--x)}.monde .J{fill:#FFC400}.monde .K{fill:#14201F}.monde .CL{fill:none;stroke:#14201F;stroke-width:1}
.pts{position:absolute;inset:0;transition:opacity .4s .1s}.parti .pts{opacity:0;visibility:hidden;transition:opacity .15s,visibility 0s .15s}.pt{pointer-events:auto;position:absolute;left:0;top:0;width:48px;height:48px;margin:-24px 0 0 -24px;border-radius:50%}.pt::before,.pt::after{content:'';position:absolute;inset:12px;border-radius:50%}.pt::before{background:#E5401F;animation:onde 2.8s cubic-bezier(.2,.6,.3,1) infinite}.pt::after{background:#E5401F;border:4px solid #fff;box-shadow:0 0 0 3px #14201F}.pt:hover::after,.pt:focus-visible::after{background:#14201F}
@keyframes onde{0%{transform:scale(1);opacity:.7}70%,100%{transform:scale(2.3);opacity:0}}
.cad{position:absolute;right:0;bottom:0;width:min(62vw,(100vh - 96px)*var(--r));aspect-ratio:var(--r);container-type:inline-size}.cad>img,.cad>.b0{position:absolute;max-width:none}.cad>img:first-child{inset:0;width:100%;height:100%}
.mo,.mot,.go{will-change:transform;animation-play-state:paused!important}.joue .mo,.joue .mot,.joue .go{animation-play-state:running!important}
.charge{transform-origin:51% 0;animation:balance 5.2s ease-in-out infinite alternate}@keyframes balance{from{transform:rotate(-1.7deg)}to{transform:rotate(1.7deg)}}
.bache{transform-origin:97% 3%;animation:claque 1.9s ease-in-out infinite alternate}@keyframes claque{0%{transform:rotate(-3deg) scaleX(1)}45%{transform:rotate(3deg) scaleX(.94)}100%{transform:rotate(9deg) scaleX(.98)}}
.queue{transform-origin:24% 0;animation:queue 1.5s ease-in-out infinite alternate}@keyframes queue{from{transform:rotate(-5deg)}to{transform:rotate(8deg)}}
.etincelles{animation:tombe .8s linear infinite}.etincelles+.etincelles{animation-delay:-.4s}@keyframes tombe{0%{transform:translateY(-24%) scale(.5);opacity:0}25%{opacity:1}75%{opacity:1}100%{transform:translateY(16%) scale(1.08);opacity:0}}.etincelles{transform-origin:35% 0}
.go{position:absolute;left:6.6%;top:22%;width:1.5cqw;height:2.1cqw;background:#5E3A73;border-radius:60% 60% 50% 50%/75% 75% 40% 40%;animation:goutte 2.6s cubic-bezier(.5,0,.9,.5) infinite}@keyframes goutte{0%,25%{transform:translateY(0) scale(.2)}45%{transform:translateY(1cqw) scale(1)}80%{transform:translateY(35cqw) scale(1);opacity:1}81%,100%{transform:translateY(35cqw);opacity:0}}.go{clip-path:none}
.mot{position:absolute;font-weight:900;line-height:1;white-space:nowrap;transform:translate(-50%,-50%);animation:tour 4.5s steps(1) infinite}.mot:nth-of-type(2){animation-delay:-3s}.mot:nth-of-type(3){animation-delay:-1.5s}@keyframes tour{0%{opacity:1}33.33%,100%{opacity:0}}
.m3{left:53%;top:26%;font-size:7.6cqw;letter-spacing:-.03em;color:#fff}.co{left:54.3%;top:95.8%;font-size:2.9cqw;color:#14201F}.co.q{color:#E5401F;font-size:3.8cqw}.co{animation:deux 3.6s steps(1) infinite!important}.co.q{animation-delay:-1.8s!important}@keyframes deux{0%{opacity:1}50%,100%{opacity:0}}
.fin{background:#fff;color:#14201F;margin:0;padding:clamp(80px,12vw,170px) 0;position:relative;z-index:2}.fin h2{font-size:clamp(40px,6.6vw,104px);line-height:.98;letter-spacing:-.045em;max-width:11em}.fin p{font-size:21px;max-width:33em;margin-top:28px}.fin+*,.pied{position:relative;z-index:2}
@media(max-width:820px),(max-aspect-ratio:1/1){.pt::before,.pt::after{inset:15px}.pt::after{border-width:3px;box-shadow:0 0 0 2px #14201F}.pan>.in{justify-content:flex-start;padding-top:clamp(84px,13vh,132px)}.pan>.in>*{max-width:34em}#haut>.in{padding-top:84px}.film h1{font-size:clamp(40px,min(13vw,8.2vh),92px)}.film h2{font-size:clamp(30px,min(9vw,5.6vh),60px)}.film p{margin-top:16px}#haut p{font-size:16px;margin-top:12px;max-width:none}#haut .lien{margin-top:14px;font-size:17px}.lien{margin-top:20px}
.cad{width:auto;right:auto;--h:max(min(calc(100vw/var(--r)*var(--z)),46vh),calc(100vw/var(--r)));height:var(--h);left:clamp(100vw - var(--h)*var(--r),50vw - var(--x)*var(--h)*var(--r),0px)}}
@media(max-width:820px) and (max-height:700px){.pan>.in{padding-top:70px}#haut>.in{padding-top:70px}.film h2{font-size:26px}.film p{font-size:15px;line-height:1.45;margin-top:10px}#haut p{font-size:15px}.lien,#haut .lien{margin-top:12px;font-size:16px}.film h1{font-size:44px}.cad{--h:max(min(calc(100vw/var(--r)*var(--z)),44vh),calc(100vw/var(--r)))}}
@media(max-width:720px){.nav.f{padding-bottom:4px}}
@media(prefers-reduced-motion:reduce){.sc,.nav,.pan,.pan.ici,.cache,.ici .cache,.pan .in>*,.pan.ici .in>*,#haut{transition:none!important}.pt::before,.mo,.go,.mot,.co{animation:none!important}.go,.mot,.etincelles+.etincelles{display:none}.mot:nth-of-type(1),.co.q{display:block}.co:not(.q){display:none!important}}
'''
JS='''
(function(){var F=document.querySelector('.film'),B=F.querySelector('.sc'),M=F.querySelector('.monde'),A=[].slice.call(F.querySelectorAll('.pt')),L=[].slice.call(F.querySelectorAll('.pan')),N=document.querySelector('.nav'),calme=matchMedia('(prefers-reduced-motion:reduce)').matches;
var X0=-700,Y0=-60,LX=2950,LY=1190,W,H,U,Q=[],b,V,k=0,vol=null,r=0,w=0;
function cam(x,y,e){return[x+W/e/2,y+H/e/2,Math.log(e)]}
function mes(){W=B.clientWidth;H=document.documentElement.clientHeight;U=B.offsetHeight;w=innerWidth;var m=W<=820||W<H,e,x,y;
if(m){e=Math.min(W/760,H*.425/900);x=768-W/e*.5;y=919-H*.94/e}else{e=Math.min((H*.905-86)/853,Math.max(W*.88/1536,H*.8/960));x=1372-W/e;y=919-H*.905/e}
/* le monde est peint une fois, plus grand que la vue d'ensemble ; ensuite la carte graphique ne fait que le déplacer */
var d=devicePixelRatio||1;b=Math.max(e,(m?2.3:3)/d);M.style.width=LX*b+'px';M.style.height=LY*b+'px';
A.forEach(function(a){a.style.transform='translate('+(a.dataset.x-x)*e+'px,'+(a.dataset.y-y)*e+'px)'});Q=[cam(x,y,e)];
L.forEach(function(p){var c=p.querySelector('.cad'),q=p.dataset.v.split(',').map(Number),z=c.offsetWidth/q[2];Q.push(cam(q[0]-c.offsetLeft/z,q[1]-c.offsetTop/z,z));
var x0=Math.max(0,c.offsetLeft),y0=c.offsetTop,x1=Math.min(W,c.offsetLeft+c.offsetWidth),y1=c.offsetTop+c.offsetHeight;p.style.setProperty('--x0',x0+'px');p.style.setProperty('--y0',y0+'px');p.style.setProperty('--x1',x1+'px');p.style.setProperty('--y1',y1+'px')})}
function pose(){var e=Math.exp(V[2]),x=V[0]-W/e/2,y=V[1]-H/e/2;M.style.transform='translate3d('+(X0-x)*e+'px,'+(Y0-y)*e+'px,0) scale('+e/b+')'}
function ouvre(i){L.forEach(function(p,j){var o=j===i-1;p.classList.toggle('ici',o);if(o)p.querySelector('.cache').style.backgroundColor='';if(!o)p.classList.remove('net','joue')})}
/* à l'arrivée, le dessin net et animé prend la place de son double dans le monde : même tracé, même place */
function net(i){if(i)L[i-1].classList.add('net','joue')}
function va(i){k=i;var c=i?L[i-1].dataset.c:'#FFC400',f=V.slice(),g=Q[i],h=Math.hypot(f[0]-g[0],f[1]-g[1]);B.style.backgroundColor=c;N.style.backgroundColor=i?c:'transparent';B.classList.toggle('parti',i>0);
if(calme){V=g.slice();vol=null;pose();ouvre(i);net(i);menu();return}
/* pour aller d'une scène à l'autre, la caméra recule assez pour les voir toutes deux */
var recul=Math.max(0,Math.min(f[2],g[2])-Math.log(W*.72/(h+260)));if(!i||h<40)recul=0;var ferme=F.querySelector('.ici');if(ferme)ferme.querySelector('.cache').style.backgroundColor=c;ouvre(0);
vol={f:f,g:g,i:i,r:recul,t:performance.now()+(ferme?120:0),d:950+Math.min(650,h*.55+recul*160),o:0};dem()}
function pas(n){r=0;if(!vol)return;var t=Math.max(0,Math.min(1,(n-vol.t)/vol.d)),s=t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,f=vol.f,g=vol.g;V=[f[0]+(g[0]-f[0])*s,f[1]+(g[1]-f[1])*s,f[2]+(g[2]-f[2])*s-vol.r*Math.pow(Math.sin(Math.PI*s),2)];
if(!vol.r&&Math.abs(f[2]-g[2])>.4){/* plongée : le point visé reste sous l'oeil */var ef=Math.exp(-f[2]),eg=Math.exp(-g[2]),u=(ef-Math.exp(-V[2]))/(ef-eg);V[0]=f[0]+(g[0]-f[0])*u;V[1]=f[1]+(g[1]-f[1])*u}
pose();if(t>.74&&!vol.o&&vol.i){vol.o=1;ouvre(vol.i)}if(t<1)dem();else{net(vol.i);vol=null}}
function dem(){if(!r)r=requestAnimationFrame(pas)}
function menu(){var q=F.getBoundingClientRect().bottom<34;N.classList.toggle('f',q);N.classList.toggle('n',!q&&k>0)}
/* un geste, une scène : la scène change dès le début du geste ; le défilement, invisible sous la scène fixe, est ensuite recalé sur elle */
var py=scrollY,doigt=false,z=0;function saute(y){py=y;scrollTo({top:y,behavior:'instant'})}
function lit(){var p=scrollY/U,n=k,m=L.length;if(scrollY>py)n=Math.max(k,Math.ceil(p-.08));else if(scrollY<py)n=Math.min(k,Math.floor(p+.08));py=scrollY;n=Math.max(0,Math.min(m,n));
if(Math.abs(n-k)>1&&Math.abs(p-k)<2.4)n=k+(n>k?1:-1);if(n!==k&&(!vol||Math.abs(p-k)>=2.4||p>m))va(n);menu();clearTimeout(z);z=setTimeout(cale,130)}
function cale(){if(doigt){z=setTimeout(cale,130);return}var p=scrollY/U;if(p<L.length&&Math.abs(p-k)>.004)saute(k*U)}
addEventListener('scroll',lit,{passive:true});addEventListener('touchstart',function(){doigt=true},{passive:true});['touchend','touchcancel'].forEach(function(t){addEventListener(t,function(e){doigt=e.touches.length>0},{passive:true})});
F.addEventListener('click',function(e){var l=e.target.closest('a[href^="#"]'),i=l?L.findIndex(function(p){return p.dataset.n===l.hash.slice(1)}):-1;if(i<0)return;e.preventDefault();history.replaceState(null,'',l.hash);saute((i+1)*U);if(k!==i+1)va(i+1)});
addEventListener('keydown',function(e){var d={ArrowDown:1,PageDown:1,' ':1,ArrowUp:-1,PageUp:-1}[e.key];if(!d||e.target.closest('a,button')&&e.key===' '||e.ctrlKey||e.metaKey||e.altKey)return;if(e.key===' '&&e.shiftKey)d=-1;var n=k+d;if(scrollY/U>L.length+.02||n<0||n>L.length)return;e.preventDefault();if(vol&&vol.i!==k)return;saute(n*U);va(n)});
function pret(){mes();k=Math.max(0,Math.min(L.length,Math.round(scrollY/U)));V=Q[k].slice();vol=null;pose();if(k){B.style.backgroundColor=N.style.backgroundColor=L[k-1].dataset.c;B.classList.add('parti')}ouvre(k);net(k);menu()}
function ancre(){var i=L.findIndex(function(p){return p.dataset.n===location.hash.slice(1)});if(i<0)return;U=B.offsetHeight;saute((i+1)*U);pret()}
addEventListener('load',function(){ancre();setTimeout(function(){if(scrollY<U*L.length)ancre()},60)},{once:true});addEventListener('hashchange',ancre);
addEventListener('resize',function(){if(innerWidth!==w||w>820)pret()});pret()})();
'''
def corps(noms,coul):
    coul=coul|{'repere':'#4A6E81','tehai':'#4C6A61'} # assez clairs pour que le trait noir s'y lise
    pts=''.join(f'<a class="pt" href="#{a}" aria-label="{t}" data-x="{PTS[a][0]}" data-y="{PTS[a][1]}"></a>' for a,t,*_ in E)
    mot=lambda c,*t:''.join(f'<span class="mot {k}" aria-hidden="true">{x}</span>' for k,x in zip(c,t))
    vie=dict(danmen=lambda:mot(('co','co q'),'0,90','?'),suryo=lambda:mot(('m3',)*3,'? m³','38 m³','41 m³'),repere=lambda:piece('repere','charge'),tehai=lambda:piece('tehai','bache'),kotei=lambda:piece('kotei','queue')+'<span class="go"></span>',todoke=lambda:piece('todoke','etincelles')*2)
    cad=dict(danmen=(1.3,.36),suryo=(1.4,.53),repere=(1.1,.52),tehai=(1.24,.46),kotei=(1.4,.4),todoke=(1.3,.56)) # téléphone : agrandissement, milieu du cadrage
    from dessin import CA
    s=''.join(f'<section class="pan" data-n="{a}" data-c="{coul[a]}" data-v="{",".join(map(str,CA[a]["m"]))}" style="--c:{coul[a]}"><div class="cad c-{a}" style="--r:{CA[a]['v'][2]/CA[a]['v'][3]:.4f};--z:{cad[a][0]};--x:{cad[a][1]}"><img src="commun/{scene(a,coul[a])}" width="1536" height="1024" alt="" decoding="async">{vie[a]()}</div><div class="cache"></div><div class="in"><h2>{t}</h2><p>{p}</p><a class="lien" href="outils/#{a}">{l}</a></div></section>' for a,t,p,l in E)
    ancres=''.join(f'<i id="{a}" style="--n:{i+1}"></i>' for i,(a,*_) in enumerate(E))
    return f'''<main id="contenu"><div class="film"><i style="--n:0"></i>{ancres}<div class="sc"><div class="monde"><svg viewBox="-700 -60 2950 1190" role="img" aria-label="La coupe d’un immeuble en travaux, et six endroits où quelque chose manque">{vue(coul['suryo'])}</svg></div><section id="haut"><div class="in"><h1>Sur un chantier, tout se sait trop tard.</h1><p>Une cote qu’on croyait mesurée, une fenêtre jamais commandée, un peintre qui trouve le carreleur dans la pièce. Six situations que nous connaissons tous.</p><a class="lien" href="#danmen">Parcourir le chantier</a></div><div class="pts">{pts}</div></section>{s}</div></div>
<section class="fin"><div class="in"><h2>Chacune a son outil.</h2><p>Six applications faites sur un chantier, pour ceux qui le conduisent. Chacune répond à une seule de ces questions, et l’on peut n’en prendre qu’une.</p><div class="act"><a class="b p" href="outils/">Voir les six outils</a><a class="b" href="partage/">Les installer et les partager</a></div></div></section></main>'''
