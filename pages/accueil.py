from dessin import vue,scene,piece,PTS
E=[('danmen','On a ouvert le plancher. Personne n’a noté ce qu’on a vu.','Sur le croquis, une cote mesurée et une cote devinée se ressemblent. Trois semaines plus tard, le bureau d’études calcule, et nul ne sait plus laquelle croire.','DANMEN garde la trace du relevé'),
('suryo','Le total est là. Ce qu’il recouvre a disparu.','Le métré est passé du crayon au tableur. Au moment de commander le béton, on ne sait plus si la trémie est déduite, ni quel voile on a compté deux fois.','SŪRYŌ laisse le chiffre sur le plan'),
('repere','Le camion est arrivé. La grue est devant.','Le plan d’installation date de la phase précédente. Le livreur cherche l’entrée, un piéton passe sous la charge, et tout le monde téléphone.','REPÈRE suit les phases du chantier'),
('tehai','La pièce est prête. La fenêtre n’est pas commandée.','Il manquait une cote, ou une validation, que chacun croyait demandée. Le délai du fournisseur, lui, ne commence qu’à la commande.','TEHAI montre ce qui reste à commander'),
('kotei','Le peintre entre. Le carreleur n’a pas fini.','Le planning disait l’étage et la semaine ; il ne disait ni la pièce, ni le jour. Deux équipes se retrouvent au même endroit, et une troisième attend ailleurs.','KŌTEI suit les équipes, pièce par pièce'),
('todoke','Il soude déjà. Le permis de feu est au bureau.','La feuille est à remplir, à imprimer, à faire signer, puis à retrouver. Un jour chargé, on la remet à plus tard ; et c’est elle qu’on demande la première.','TODOKE prépare la feuille')]
CSS='''
.film{position:relative;background:#FFC400;color:#14201F}.nav{position:fixed;left:0;right:0;background:none;color:#14201F}.nav.n{color:#fff}.nav.f{background:#fff;color:#14201F}
.nav .in,.film .in{max-width:1640px}
.pan{position:sticky;top:0;height:100vh;height:100lvh;overflow:hidden;contain:paint;background:var(--c);color:#fff}#haut{--c:#FFC400;color:#14201F}
.film>i{position:absolute;left:0;top:calc(var(--n)*100vh);top:calc(var(--n)*100lvh);scroll-margin-top:-84px}
.pan>.in{position:relative;height:100%;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}.pan>.in>*{max-width:calc(38vw - max(0px,(100vw - 1640px)/2) - var(--g) - 24px)}
.film h2{font-size:clamp(32px,3.4vw,56px);line-height:1.04;letter-spacing:-.035em}.film p{font-size:clamp(17px,1.35vw,22px);line-height:1.55;margin-top:24px;font-weight:500}
.lien{display:inline-block;margin-top:28px;font-weight:800;font-size:19px;text-decoration-thickness:3px;text-underline-offset:7px}.lien:hover{text-decoration-thickness:6px}
#haut>.in{justify-content:flex-start;padding-top:clamp(92px,13vh,150px);pointer-events:none}#haut>.in>*{pointer-events:auto}
.film h1{font-size:clamp(46px,min(5.15vw,8.4vh),104px);line-height:.96;letter-spacing:-.05em;max-width:5.6em}#haut p{max-width:18.5em;font-size:17px}#haut .lien{margin-top:20px}
#haut svg{position:absolute;inset:0;width:100%;height:100%;display:block}#haut .T{fill:#E2B003}#haut .W{fill:#fff}#haut .G{fill:#DDE3E1}#haut .R{fill:#E5401F}#haut .J{fill:#FFC400}#haut .K{fill:#14201F}#haut .CL{fill:none;stroke:#14201F;stroke-width:1}
.pt{position:absolute;left:0;top:0;width:48px;height:48px;margin:-24px 0 0 -24px;border-radius:50%}.pt::before,.pt::after{content:'';position:absolute;inset:12px;border-radius:50%}.pt::before{background:#E5401F;animation:onde 2.8s cubic-bezier(.2,.6,.3,1) infinite}.pt::after{background:#E5401F;border:4px solid #fff;box-shadow:0 0 0 3px #14201F}.pt:hover::after,.pt:focus-visible::after{background:#14201F}
@keyframes onde{0%{transform:scale(1);opacity:.7}70%,100%{transform:scale(2.3);opacity:0}}
.cad{position:absolute;right:0;bottom:0;width:min(62vw,(100vh - 96px)*1.5);aspect-ratio:3/2;container-type:inline-size}.cad>img,.cad>.b0{position:absolute;max-width:none}.cad>img:first-child{inset:0;width:100%;height:100%}
.mo,.mot,.go{will-change:transform;animation-play-state:paused!important}.joue .mo,.joue .mot,.joue .go{animation-play-state:running!important}
.charge{transform-origin:51% 0;animation:balance 5.2s ease-in-out infinite alternate}@keyframes balance{from{transform:rotate(-1.7deg)}to{transform:rotate(1.7deg)}}
.bache{transform-origin:97% 3%;animation:claque 1.9s ease-in-out infinite alternate}@keyframes claque{0%{transform:rotate(-3deg) scaleX(1)}45%{transform:rotate(3deg) scaleX(.94)}100%{transform:rotate(9deg) scaleX(.98)}}
.queue{transform-origin:24% 0;animation:queue 1.5s ease-in-out infinite alternate}@keyframes queue{from{transform:rotate(-5deg)}to{transform:rotate(8deg)}}
.etincelles{animation:tombe .8s linear infinite}.etincelles+.etincelles{animation-delay:-.4s}@keyframes tombe{0%{transform:translateY(-24%) scale(.5);opacity:0}25%{opacity:1}75%{opacity:1}100%{transform:translateY(16%) scale(1.08);opacity:0}}.etincelles{transform-origin:35% 0}
.go{position:absolute;left:13.6%;top:19%;width:1.5cqw;height:2.1cqw;background:#E5401F;border-radius:60% 60% 50% 50%/75% 75% 40% 40%;animation:goutte 2.6s cubic-bezier(.5,0,.9,.5) infinite}@keyframes goutte{0%,25%{transform:translateY(0) scale(.2)}45%{transform:translateY(1cqw) scale(1)}80%,100%{transform:translateY(49cqw) scale(1)}}.go{clip-path:none}
.mot{position:absolute;font-weight:900;line-height:1;white-space:nowrap;transform:translate(-50%,-50%);animation:tour 4.5s steps(1) infinite}.mot:nth-of-type(2){animation-delay:-3s}.mot:nth-of-type(3){animation-delay:-1.5s}@keyframes tour{0%{opacity:1}33.33%,100%{opacity:0}}
.m3{left:53%;top:26%;font-size:7.6cqw;letter-spacing:-.03em;color:#fff}.co{left:54.3%;top:95.8%;font-size:2.9cqw;color:#14201F}.co.q{color:#E5401F;font-size:3.8cqw}.co{animation:deux 3.6s steps(1) infinite!important}.co.q{animation-delay:-1.8s!important}@keyframes deux{0%{opacity:1}50%,100%{opacity:0}}
.fin{background:#fff;color:#14201F;padding:clamp(80px,12vw,170px) 0;position:relative;z-index:2}.fin h2{font-size:clamp(40px,6.6vw,104px);line-height:.98;letter-spacing:-.045em;max-width:11em}.fin p{font-size:21px;max-width:33em;margin-top:28px}.fin+*,.pied{position:relative;z-index:2}
@media(max-width:820px),(max-aspect-ratio:1/1){.pt::before,.pt::after{inset:15px}.pt::after{border-width:3px;box-shadow:0 0 0 2px #14201F}.pan>.in{justify-content:flex-start;padding-top:clamp(84px,13vh,132px)}.pan>.in>*{max-width:34em}#haut>.in{padding-top:84px}.film h1{font-size:clamp(40px,min(13vw,8.2vh),92px)}.film h2{font-size:clamp(30px,min(9vw,5.6vh),60px)}.film p{margin-top:16px}#haut p{font-size:16px;margin-top:12px;max-width:none}#haut .lien{margin-top:14px;font-size:17px}.lien{margin-top:20px}
.cad{width:auto;right:auto;--h:max(min(calc(100vw/1.5*var(--z)),46vh),calc(100vw/1.5));height:var(--h);left:clamp(100vw - var(--h)*1.5,50vw - var(--x)*var(--h)*1.5,0px)}}
@media(max-width:820px) and (max-height:700px){.pan>.in{padding-top:70px}#haut>.in{padding-top:70px}.film h2{font-size:26px}.film p{font-size:15px;line-height:1.45;margin-top:10px}#haut p{font-size:15px}.lien,#haut .lien{margin-top:12px;font-size:16px}.film h1{font-size:44px}.cad{--h:max(min(calc(100vw/1.5*var(--z)),44vh),calc(100vw/1.5))}}
@media(max-width:720px){.nav.f{padding-bottom:4px}}
@media(prefers-reduced-motion:reduce){.pt::before,.mo,.go,.mot,.co{animation:none!important}.go,.mot,.etincelles+.etincelles{display:none}.mot:nth-of-type(1),.co.q{display:block}.co:not(.q){display:none!important}}
'''
JS='''
(function(){var h=document.getElementById('haut'),S=h.querySelector('svg'),A=[].slice.call(h.querySelectorAll('.pt')),F=document.querySelector('.film'),N=document.querySelector('.nav'),r=0;
function cadre(){var W=h.clientWidth,H=document.documentElement.clientHeight,L=h.clientHeight,m=W<=820||W<H,e,x,y;if(m){e=Math.min(W/760,H*.425/900);x=768-W/e*.5;y=919-H*.94/e}else{e=Math.min((H*.905-86)/853,Math.max(W*.88/1536,H*.8/960));x=1400-W/e;y=919-H*.905/e}
S.setAttribute('viewBox',[x,y,W/e,L/e].join(' '));A.forEach(function(a){a.style.transform='translate('+(a.dataset.x-x)*e+'px,'+(a.dataset.y-y)*e+'px)'})}
function menu(){r=0;var p=scrollY/h.offsetHeight,b=F.getBoundingClientRect().bottom<34;N.classList.toggle('f',b);N.classList.toggle('n',!b&&p>1-34/h.offsetHeight)}
addEventListener('scroll',function(){if(!r)r=requestAnimationFrame(menu)},{passive:true});var w=0;addEventListener('resize',function(){if(innerWidth!==w||innerWidth>820){w=innerWidth;cadre()}menu()});w=innerWidth;cadre();menu();
var o=new IntersectionObserver(function(l){l.forEach(function(q){q.target.classList.toggle('joue',q.isIntersecting)})},{threshold:.05});document.querySelectorAll('.pan').forEach(function(p){o.observe(p)})})();
'''
def corps(noms,coul):
    coul=coul|{'repere':'#4A6E81','tehai':'#4C6A61'} # assez clairs pour que le trait noir s'y lise
    pts=''.join(f'<a class="pt" href="#{a}" aria-label="{t}" data-x="{PTS[a][0]}" data-y="{PTS[a][1]}"></a>' for a,t,*_ in E)
    mot=lambda c,*t:''.join(f'<span class="mot {k}" aria-hidden="true">{x}</span>' for k,x in zip(c,t))
    vie=dict(danmen=lambda:mot(('co','co q'),'0,90','?'),suryo=lambda:mot(('m3',)*3,'? m³','38 m³','41 m³'),repere=lambda:piece('charge'),tehai=lambda:piece('bache',coul['tehai']),kotei=lambda:piece('queue')+'<span class="go"></span>',todoke=lambda:piece('etincelles')*2)
    cad=dict(danmen=(1.3,.36),suryo=(1.4,.53),repere=(1.08,.47),tehai=(1.2,.44),kotei=(1.4,.4),todoke=(1.36,.54)) # téléphone : agrandissement, milieu du cadrage
    s=''.join(f'<section class="pan" style="--c:{coul[a]}"><div class="in"><h2>{t}</h2><p>{p}</p><a class="lien" href="outils/#{a}">{l}</a></div><div class="cad" style="--z:{cad[a][0]};--x:{cad[a][1]}"><img src="commun/{scene(a,coul[a])}" width="1536" height="1024" alt="" decoding="async">{vie[a]()}</div></section>' for a,t,p,l in E)
    ancres=''.join(f'<i id="{a}" style="--n:{i+1}"></i>' for i,(a,*_) in enumerate(E))
    return f'''<main id="contenu"><div class="film">{ancres}<section class="pan" id="haut"><svg viewBox="-236 0 1636 1024" preserveAspectRatio="xMidYMid slice" role="img" aria-label="La coupe d’un immeuble en travaux, et six endroits où quelque chose manque">{vue()}</svg><div class="in"><h1>Sur un chantier, tout se sait trop tard.</h1><p>Une cote qu’on croyait mesurée, une fenêtre jamais commandée, un peintre qui trouve le carreleur dans la pièce. Six situations que nous connaissons tous.</p><a class="lien" href="#danmen">Parcourir le chantier</a></div>{pts}</section>{s}</div>
<section class="fin"><div class="in"><h2>Chacune a son outil.</h2><p>Six applications faites sur un chantier, pour ceux qui le conduisent. Chacune répond à une seule de ces questions, et l’on peut n’en prendre qu’une.</p><div class="act"><a class="b p" href="outils/">Voir les six outils</a><a class="b" href="partage/">Les installer et les partager</a></div></div></section></main>'''
