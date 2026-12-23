"""La coupe de chantier de la page d'accueil : un seul dessin, que la page parcourt."""
def R(x,y,w,h,c='P',rx=0): return f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}"'+(f' rx="{rx}"' if rx else '')+'/>'
def L(*p,c='L',w=None): return f'<path class="{c}" d="M'+'L'.join(f'{a} {b}' for a,b in p)+'"'+(f' style="stroke-width:{w}"' if w else '')+'/>'
def D(d,c='L',w=None): return f'<path class="{c}" d="{d}"'+(f' style="stroke-width:{w}"' if w else '')+'/>'
def C(x,y,r,c='P'): return f'<circle class="{c}" cx="{x}" cy="{y}" r="{r}"/>'
def T(x,y,s,z=14,a='middle',c='T'): return f'<text class="{c}" x="{x}" y="{y}" font-size="{z}" text-anchor="{a}">{s}</text>'
def G(s,x=0,y=0,f=1,r=0,c=''): return f'<g{f" class={chr(34)}{c}{chr(34)}" if c else ""} transform="translate({x} {y}) scale({f} 1) rotate({r})">{s}</g>'

def qui(pose,masque=False):
    """Un ouvrier de 76 unités, pieds en 0,0, tourné vers la droite."""
    P=dict(debout=dict(j=[[(-6,-3),(-5,-20),(-3,-34)],[(8,-3),(5,-20),(3,-34)]],t=(-1,-34,0,-57),b=[[(1,-54),(9,-43),(17,-39)],[(-2,-54),(-9,-43),(-8,-32)]]),
           marche=dict(j=[[(-14,-3),(-6,-19),(-1,-34)],[(13,-3),(10,-20),(1,-34)]],t=(0,-34,3,-57),b=[[(4,-54),(13,-45),(21,-49)],[(1,-54),(-9,-45),(-12,-34)]]),
           haut=dict(j=[[(-8,-3),(-5,-20),(-2,-34)],[(9,-3),(6,-20),(2,-34)]],t=(0,-34,1,-57),b=[[(3,-54),(14,-62),(20,-74)],[(0,-54),(12,-54),(19,-66)]]),
           genou=dict(j=[[(-16,-3),(0,-3),(-3,-20)],[(14,-3),(13,-18),(-1,-20)]],t=(-2,-20,7,-41),b=[[(9,-38),(18,-26),(27,-21)],[(6,-38),(12,-22),(22,-17)]]),
           assis=dict(j=[[(17,2),(16,-17),(0,-19)],[(23,2),(21,-17),(3,-19)]],t=(0,-19,2,-42),b=[[(5,-39),(12,-27),(17,-30)],[(1,-39),(8,-24),(15,-29)]]))[pose]
    a,b,c,d=P['t'];s=''.join(L(*j,c='J') for j in P['j'])
    s+=L(*P['b'][1],c='J')+f'<path class="V" d="M{a} {b}L{c} {d}"/><path class="B" d="M{a-8} {(b+d)/2+3}L{c+9} {(b+d)/2+1}"/>'+L(*P['b'][0],c='J')
    x,y=c+2,d-10
    s+=C(x,y,7)+(D(f'M{x-1} {y-6}h10v13h-6z','S') if masque else '')+D(f'M{x-9.5} {y-2}a9.5 9.5 0 0 1 18 -1l5 1z','H')
    return s

def camion(porteur=False):
    r=lambda x:C(x,-11,11,'S')+C(x,-11,4.5)
    return r

def dessin():
    o=[]
    # sol
    o.append('<rect class="SOL" x="-3000" y="840" width="8000" height="2000"/>'+L((-3000,840),(5000,840),w=4))
    X0,X1=560,1160
    # --- étages, du bas vers le haut : plancher à y
    N=[840,710,580,450,320]
    o.append(R(X0,320,X1-X0,520,'P'))
    for y in (580,450,320): o.append(R(X0,y,X1-X0,14,'S'))
    # plancher ancien du R+1, en couches
    o.append(R(X0,710,X1-X0,44,'P')+R(X0,710,X1-X0,6,'S'))
    for x in range(585,1160,52):
        if not 652<x<735: o.append(D(f'M{x-8} 729h16v3h-6.3v17h6.3v3h-16v-3h6.3v-17h-6.3z','S'))
    for x in range(X0+6,X1-24,9):
        if not 640<x<742: o.append(L((x,752),(x+14,730),w=.8))
    o.append(L((X0,728),(X1,728),w=1.4)+L((X0,754),(X1,754),w=2.4))
    # la trappe ouverte dans le plancher
    o.append('<rect class="BG" x="652" y="708" width="92" height="48"/>'+L((652,710),(652,754),w=2.4)+L((744,710),(744,754),w=2.4))
    o.append(D('M690 729h16v3h-6.3v17h6.3v3h-16v-3h6.3v-17h-6.3z','S')+R(620,703,30,7,'A')+R(616,696,30,7,'P'))
    # murs de façade et baies
    for i,y in enumerate(N[1:]):
        haut=y+(44 if y==710 else 14);bas=N[i]
        for x,ab in ((X0,1),(X1-12,0)):
            if y==320: continue
            o.append(R(x,haut,12,24,'S')+R(x,bas-34 if bas!=840 else 800,12,34 if bas!=840 else 40,'S'))
            if not(ab and y==450): o.append(R(x+3,haut+24,6,(bas-34 if bas!=840 else 800)-haut-24,'P'))
    # cloisons
    o.append(R(710,464,6,30,'S')+R(1010,464,6,116,'S')+R(1006,594,6,116,'S')+R(860,754,6,86,'S')+R(860,594,6,32,'S'))
    # --- DANMEN
    o.append(G(qui('genou'),622,710)+D('M650 690L672 700L672 722','L',2.4)+R(668,690,9,9,'A',2))
    k=lambda y0,y1,t,c='T':L((737,y0),(744,y0),w=1.2)+L((737,y1),(744,y1),w=1.2)+L((740.5,y0),(740.5,y1),w=1.2)+T(733,(y0+y1)/2+3.4,t,9.5,'end',c)
    o.append('<g class="det">'+k(710,716,'15')+k(716,728,'40')+k(728,754,'?','TA')+'</g>')
    # --- TEHAI : la baie vide au R+2
    o.append('<rect class="BG" x="557" y="488" width="18" height="58"/><rect class="M" x="562" y="489" width="8" height="56"/>'+D('M556 489C538 498 548 512 532 520C520 527 530 538 516 546L538 541C548 530 542 520 556 512Z','P',2))
    o.append(''.join(R(640,573-5*i,62,5,'P') for i in range(4))+G(qui('assis'),668,560,-1)+D('M646 503c-6 -4 -2 -9 -7 -13M637 506c-6 -3 -3 -8 -8 -11','L',1.6))
    # --- KŌTEI : deux équipes dans la même pièce
    o.append(''.join(R(866+i*20,575,19,5,'A') for i in range(7))+''.join(R(980,570-4*i,20,4,'A') for i in range(5)))
    o.append(R(716,464,4,116,'A')+D('M722 470h64v40c-10 3 -14 -5 -22 0s-12 8 -20 2s-14 4 -22 1z','PE'))
    o.append(L((816,508),(832,482),(838,476),w=3)+D('M826 470h24v10h-24z','A')+G(qui('haut'),806,580)+R(772,560,17,20,'P',2)+D('M772 562q8.500 -16 17 0','L',1.6))
    o.append(G(qui('genou'),894,575,-1)+D('M858 566l10 -8','L',3))
    o.append('<path class="M" d="M846 498L858 520L846 542"/>')
    # --- TODOKE : la soudure et la feuille non signée
    o.append(L((1126,594),(1126,710),w=7)+L((1138,594),(1138,710),w=7)+G(qui('genou',True),1080,710)+L((1104,690),(1117,680),w=3)+D('M1056 706C1040 700 1034 712 1018 709','L',2))
    o.append(D('M1121 676l3 -14l3 12l10 -9l-5 12l14 1l-13 5l9 10l-13 -5l-1 13l-6 -11l-10 6l5 -11l-12 -3z','F'))
    o.append(R(1022,612,40,54,'BL',1)+''.join(L((1028,622+7*i),(1056 if i%2 else 1050,622+7*i),w=1.6,c='LB') for i in range(4))+'<rect class="MS" x="1028" y="651" width="28" height="10"/>'+C(1042,612,2.6,'A'))
    # --- SŪRYŌ : le coulage
    o.append(''.join(L((x,334),(x,450),w=3)+L((x-7,450),(x+7,450),w=3)+L((x-9,337),(x+9,337),w=4) for x in range(585,1160,48)))
    o.append(D('M862 320V311C880 306 900 303 930 303H1160V320Z','A')+R(1160,296,7,40,'S')+R(553,296,7,40,'S'))
    o.append(''.join(L((x,320),(x,276),w=3) for x in range(570,850,46))+L((566,278),(850,278),w=2.4)+L((566,298),(850,298),w=2.4))
    o.append(D('M1330 772L1420 330L1130 178L910 226L898 288','L',7)+D('M898 262V296','L',9)+G(qui('debout'),872,318)+G(qui('marche'),1050,303,-1)+L((1034,268),(1012,303),w=3)+L((1004,303),(1022,303),w=4))
    o.append('<g class="det">'+L((862,250),(862,236),w=2)+L((1160,250),(1160,236),w=2)+L((862,243),(1160,243),w=2)+T(1086,234,'? m³',22,c='TA')+'</g>')
    roue=lambda x,y=827,r=13:C(x,y,r,'S')+C(x,y,r*.42)
    o.append(R(1240,800,250,12,'S')+D('M1452 800V748H1484L1500 772V800Z','A')+D('M1464 772V756H1481L1490 772Z','P')+D('M1262 790L1282 742L1372 728L1428 752V788L1372 800H1282Z','P')+D('M1300 740L1318 799M1340 733L1356 800M1384 733L1392 797','L',3)+roue(1272)+roue(1304)+roue(1472))
    # --- REPÈRE : la grue, le camion qui attend, le piéton
    o.append(D('M196 806H440V790L420 762H388V790H196Z','A')+D('M396 786V770H416L428 786Z','P')+R(218,744,92,46,'P')+R(206,752,34,34,'S')+roue(222)+roue(254)+roue(372)+roue(406)+L((184,812),(184,838),w=5)+L((440,812),(440,838),w=5)+L((172,838),(196,838),w=5)+L((428,838),(452,838),w=5))
    o.append(D('M262 760L488 214L502 219L292 766Z','A')+L((298,690),(330,726),w=5)+L((495,216),(495,520),w=2.4)+L((495,520),(462,552),w=2)+L((495,520),(528,552),w=2)+C(495,518,6,'S'))
    o.append(R(456,552,78,58,'P')+R(470,564,20,30,'BG2')+R(502,564,20,30,'BG2')+G(qui('marche'),500,840))
    o.append('<path class="M" d="M456 618V828M534 618V828"/>')
    o.append(D('M-126 806H40V738H-126Z','P')+D('M46 806H94V778L82 748H46Z','A')+D('M54 776V758H77L84 776Z','P')+''.join(L((x,742),(x,802),w=1.6) for x in range(-106,36,20))+roue(-98)+roue(-64)+roue(68)+D('M104 756l14 -8M106 770h16M104 784l14 8','L',4))
    o.append(L((136,840),(136,800),w=4)+L((166,840),(166,800),w=4)+R(128,796,46,11,'A'))
    return ''.join(o)
PTS=dict(danmen=(696,736),suryo=(1010,290),repere=(495,470),tehai=(562,517),kotei=(850,520),todoke=(1124,676))
