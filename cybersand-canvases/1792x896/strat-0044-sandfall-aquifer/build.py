#!/usr/bin/env python3
"""Fixed, editable Sandfall Aquifer; one half-scale integer cell equals 2 native cells."""
import argparse, json, random
from pathlib import Path
from hashlib import sha256
from math import ceil,hypot,sin
from collections import Counter
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt
p=argparse.ArgumentParser(); p.add_argument('catalogue',type=Path); p.add_argument('--out',type=Path,default=Path(__file__).parent); p.add_argument('--blockout',action='store_true'); a=p.parse_args()
O=a.out; O.mkdir(exist_ok=True,parents=True)
W,H,S=896,448,2
P,SCR,FX,BG='play','scripted','effects','background'
names=[BG,FX,SCR,P]
im={n:Image.new('L',(W,H)) for n in names}; d={n:ImageDraw.Draw(m) for n,m in im.items()}
R=random.Random(440412)
AIR,SAND,WATER,PLANT=0,2,3,11
LIME,SANDSTONE,GRANITE,COBBLE,MOSS,SLATE,IRON=38,39,40,41,42,49,50
EARTH,BRICK,ROCK,OBSIDIAN,ALT=56,57,100,101,109
DARKGLASS,GLASS,FROST=72,71,121
NEON,AMBER,QUARTZ,VEIN=77,79,122,123
MOSSWALL=97
cat=json.loads(a.catalogue.read_text())['native']['materials']
material={m['id']:m for m in cat if m['valid']}
def rect(n,x,y,X,Y,c):
    if X>x and Y>y:d[n].rectangle((x,y,X-1,Y-1),fill=c)
def poly(n,pts,c): d[n].polygon([(int(x),int(y)) for x,y in pts],fill=c)
def line(n,pts,c,w=1): d[n].line([(int(x),int(y)) for x,y in pts],fill=c,width=w,joint='curve')
def shelf(points,depth,c=GRANITE):
    poly(P,points+[(x,y+depth+(0 if i in (0,len(points)-1) else (i%3)*3)) for i,(x,y) in reversed(list(enumerate(points)))],c)

# Closed fault envelope. Pools are drawn as separate topological bowls with
# continuous structural bottoms. No generation at load time.
roof=[(2,31),(15,16),(40,9),(86,5),(144,6),(202,5),(225,13),(254,24),(286,20),(310,30),(330,25),(374,9),(408,5),(475,5),(515,11),(563,14),(601,30),(618,43),(641,45),(663,54),(697,66),(730,70),(757,71),(782,65),(812,54),(842,47),(866,33),(894,40)]
poly(P,[(2,2),(893,2)]+roof[::-1],ROCK)
base=[(2,352),(31,363),(61,385),(87,398),(118,391),(145,417),(173,430),(207,429),(238,426),(269,414),(299,422),(326,420),(354,420),(378,430),(404,434),(447,436),(478,433),(506,417),(528,408),(551,404),(574,422),(598,433),(633,420),(660,423),(690,426),(720,421),(747,411),(779,414),(808,394),(839,377),(867,367),(893,348)]
poly(P,base+[(893,445),(2,445)],ROCK)
rect(P,2,22,13,438,ROCK);rect(P,883,37,894,438,ROCK)
# Upper-left aquifer bank: the underside doubles as a dry gallery ceiling.
bank=[(10,67),(21,91),(32,108),(53,119),(76,134),(112,138),(136,145),(151,162),(170,168),(201,154),(220,136),(241,120),(257,101),(276,90),(286,70),(291,54),(305,54)]
shelf(bank,15,SANDSTONE)
poly(P,[(291,49),(315,47),(314,83),(305,105),(263,137),(247,140),(280,105),(290,84)],SANDSTONE)
pool=[(15,73),(288,73),(282,86),(264,93),(252,105),(239,119),(219,135),(200,153),(170,167),(152,161),(137,144),(112,137),(76,133),(54,118),(33,107),(22,90)]
# A pixel-centre fill clips against bowl to preserve the seal.
def liquid(pts):
    q=Image.new('L',(W,H)); ImageDraw.Draw(q).polygon(pts,fill=WATER)
    v=np.array(im[P]); z=np.array(q); v[(v==0)&(z==WATER)]=WATER
    im[P].paste(Image.fromarray(v))
liquid(pool)
# Main hanging traverse, two lips and a broad middle suspension span.
bridge=[(252,141),(285,134),(309,133),(340,125),(361,124),(380,127),(384,147),(403,155),(422,158),(441,168),(461,169),(474,174),(488,172),(509,170),(530,162),(550,156),(573,155),(595,150),(618,140),(648,141)]
shelf(bridge,10,LIME)
# Two collapse gaps give the dry loop entrances at both ends.
rect(P,382,119,428,186,0)
rect(P,535,143,594,184,0)
# West terraced galleries, step-down cascade bowls and side caves.
G=[
 [(13,170),(31,158),(58,158),(84,161),(112,156)],
 [(70,201),(94,195),(128,192),(157,191),(172,185),(201,182),(226,169),(242,163),(264,158)],
 [(14,237),(44,234),(70,235),(91,240),(120,250),(145,252),(168,251),(200,245),(232,245),(259,229),(280,218),(304,217),(329,224)],
 [(24,320),(49,312),(68,306),(91,301),(113,286),(142,286),(170,300),(189,322),(219,326),(246,326),(278,326),(301,321),(324,310),(349,306),(374,312)],
 [(21,384),(51,383),(73,384),(95,379),(119,383),(132,400),(162,411),(198,412),(223,414),(240,408)],
 [(265,391),(288,384),(315,384),(339,387),(368,390),(391,399)],
 [(308,261),(336,260),(362,261),(378,265),(412,265)],
 [(368,330),(383,330),(396,336),(409,353),(426,355),(443,369),(469,375),(489,367),(504,359)],
]
for j,g in enumerate(G): shelf(g,9+(j%3)*3,LIME)
# The high east hourglass: solid sandstone spine and fixed chutes; dark gaps
# below are scenic apertures, not misleading one-cell physical portals.
F=[(601,69),(625,67),(650,64),(673,70),(702,93),(719,108),(741,130),(754,135),(773,119),(799,101),(831,77),(864,57),(887,56)]
poly(P,F+[(887,68),(856,74),(831,88),(810,113),(792,134),(781,156),(762,174),(758,198),(748,198),(739,175),(719,158),(706,139),(681,128),(654,117),(630,102),(601,90)],SANDSTONE)
shelf([(494,103),(533,102),(569,99),(581,90),(591,84),(608,82)],9)
shelf([(618,152),(648,153),(674,152),(692,153),(710,162)],11,LIME)
shelf([(590,168),(619,172),(652,171),(665,177),(685,189),(713,197),(742,200),(769,190),(794,183),(818,176),(840,174),(844,155),(870,151),(887,148)],10,SANDSTONE)
shelf([(634,218),(658,217),(688,224),(709,224)],9)
shelf([(568,252),(592,245),(619,245),(646,246),(662,243)],11)
east=[(495,306),(519,305),(542,298),(575,298),(605,295),(628,286),(655,280),(679,260),(702,249),(728,235),(746,231),(774,224),(814,218),(847,215),(887,219)]
shelf(east,13,SANDSTONE)
shelf([(823,119),(845,117),(868,119),(886,117)],10)
right_bowl=[(613,310),(639,334),(666,347),(692,350),(720,367),(750,368),(777,359),(801,348),(817,326),(840,312),(887,281)]
shelf(right_bowl,16,SANDSTONE)
liquid([(647,321),(831,321),(817,326),(799,350),(776,359),(751,367),(721,366),(693,349),(665,346),(640,334)])
# Sealed basal water table; bottom lip never intersects dry low traverse above.
liquid([(377,408),(511,408),(506,416),(478,432),(445,435),(403,433),(378,429)])
# Deliberate geologic bevels: granitic parent, sandstone bed, limestone edge;
# colour is NEVER used to choose a material.
v=np.array(im[P]); yy,xx=np.indices(v.shape)
sol=(v>0)&(v!=WATER); dist=distance_transform_edt(sol)
ell=(yy+np.rint(4*np.sin(xx*.021)+2*np.sin(xx*.07)).astype(int))
core=(v==ROCK)
for mod,m in [(1,GRANITE),(2,SLATE),(3,SANDSTONE),(5,GRANITE)]:
    v[core & ((ell//10)%7==mod)]=m
v[sol & (dist<=4) & ((ell//6)%5==1)]=COBBLE
v[sol & (dist<=2) & ((ell//9)%4==1)]=LIME
# Moss only across air-facing horizontal lip; no new terrain in corridors.
above=np.roll(v,1,axis=0)==0
v[sol & above & ((xx//13+yy//7)%5<2)]=MOSS
im[P].paste(Image.fromarray(v))
# An actual deterministic blockout and generous dry route envelope before art.
routes={
 'Crown Traverse':{'color':[255,207,108],'pts':[(335,103),(370,102),(405,111),(465,119),(485,142),(518,141),(555,137),(588,130),(612,128),(628,125)]},
 'Undertow Loop':{'color':[98,247,221],'pts':[(335,103),(405,111),(405,190),(373,235),(426,233),(451,276),(469,318),(489,339),(529,344),(500,344),(479,329),(476,285),(527,254),(550,225),(553,188),(555,137),(588,130),(612,128),(628,125)]},
}
# Author in a half-resolution integer grid and enlarge each cell by exactly two.
# Final-row merging produces a non-overlapping exact rectangle cover.
def rectangles(ar):
    held={};out=[]
    for y,row in enumerate(ar):
        xs=np.flatnonzero(np.r_[True,row[1:]!=row[:-1],True]);current={}
        for a,b in zip(xs[:-1],xs[1:]):
            m=int(row[a])
            if m: current[(int(a),int(b),m)]=held.get((int(a),int(b),m),y)
        for (a,b,m),t in held.items():
            if (a,b,m) not in current:out.append([S*a,S*t,S*(b-a),S*(y-t),m])
        held=current
    for (a,b,m),y in held.items():out.append([S*a,S*y,S*(b-a),S*(H-y),m])
    return sorted(out,key=lambda x:(x[1],x[0],x[4]))

if (O/'routes.json').exists(): routes=json.loads((O/'routes.json').read_text())
font=ImageFont.load_default(size=11)
def label(view,x,y,t,c):
    dd=ImageDraw.Draw(view);b=dd.textbbox((x,y),t,font=font)
    dd.rounded_rectangle((b[0]-4,b[1]-3,b[2]+4,b[3]+3),radius=3,fill=(12,19,28),outline=(65,79,88))
    dd.text((x,y),t,fill=c,font=font)
def mapview(ids):
    # Diagram only; the actual game shader appearance is not inferred from these swatches.
    g=np.zeros((H,W,3),np.uint8);g[:]=(10,17,24)
    tints={BG:.76,FX:.63,SCR:.91,P:1}
    lut=np.array([material.get(i,{'rgba':(0,0,0)})['rgba'][:3] for i in range(256)])
    for n in ids:
        q=np.array(im[n]);nz=q>0;k=tints[n]
        g[nz]=lut[q[nz]]*k+g[nz]*(1-k)
    return Image.fromarray(g)
if a.blockout:
    mapview([P]).resize((W*S,H*S),0).save(O/'blockout.png')
    np.save(O/'blockout-mask.npy',np.array(im[P]))
    raise SystemExit
# Near backdrop is sparse behind flight space. Deep silhouette and upper drips
# stay out of Play. Exact material IDs are meaningful, not hue matches.
def arch(n,x,y,w,h,c):
    poly(n,[(x,y+h),(x,y+9),(x+w//6,y+2),(x+w//2,y),(x+w*5//6,y+2),(x+w,y+9),(x+w,y+h)],c)
def stal(n,x,y,w,h,c,up=False):
    i=-1 if up else 1
    poly(n,[(x-w,y),(x+w,y),(x+w//2,y+i*h//3),(x+w//3,y+i*h//2),(x,y+i*h),(x-w//4,y+i*h//2)],c)
def scribble(n,pts,c,w=1):line(n,pts,c,w)
# Back wall mass frames the centre as a near-black open vault. The ghost
# curtains are contrasting folds of slate and basalt, not another solid wall.
for c,step,amp,dy in [(OBSIDIAN,13,22,68),(ROCK,14,19,78)]:
    top=[(x,int(dy+0.001*(x-455)**2+amp*sin(x*.039)+R.randint(-13,13))) for x in range(3,893,step)]
    bot=[(x,min(443,int(341+0.0008*(x-444)**2+amp*sin(x*.034+1)+R.randint(-16,16)))) for x,_ in top]
    poly(BG,top+bot[::-1],c)
# Keep the central fault on the native backdrop instead of tiling a
# wall-sized glass texture. The first real shader capture exposed a busy grid.
poly(BG,[(307,174),(336,159),(359,123),(392,107),(419,128),(436,93),
         (474,101),(495,128),(542,144),(557,177),(587,178),(599,221),
         (566,246),(553,275),(523,281),(507,310),(460,316),(431,299),
         (411,324),(376,300),(361,272),(338,286),(317,239)],AIR)
for x in range(37,883,17):
    y=int(54+0.00043*(x-444)**2+15*sin(x*.046))
    stal(BG,x,y,R.randint(7,15),R.randint(20,67),R.choice((OBSIDIAN,ROCK,SLATE)))
for x in range(24,882,20):
    y=int(407-0.00033*(x-443)**2+16*sin(x*.036))
    stal(BG,x,y,R.randint(7,18),R.randint(19,67),R.choice((OBSIDIAN,ROCK,SLATE)),True)
# Secondary rock chambers: rounded recesses under the treads. Deep plane
# retaining columns are visibly separated from their bright physical lips.
chambers=[(21,176,104,53),(74,207,123,36),(24,247,107,66),(128,211,116,35),
 (132,254,115,67),(20,323,94,65),(123,329,159,63),(269,278,68,48),(281,339,90,45),
 (592,185,65,55),(693,209,62,30),(789,176,77,44),(771,233,98,65),(647,255,85,78),
 (502,324,101,75),(626,362,81,47),(793,366,84,59)]
for i,(x,y,w,h) in enumerate(chambers):
    arch(FX,x,y,w,h,SLATE);arch(FX,x+5,y+5,w-10,h-6,OBSIDIAN)
    for j in range(x+10,x+w-6,11):
        stal(FX,j,y+7,R.randint(3,7),R.randint(6,max(8,h//2)),R.choice((ROCK,SLATE,OBSIDIAN)))
        stal(FX,j+1,y+h,R.randint(2,6),R.randint(7,max(8,h//2)),R.choice((ROCK,SLATE,OBSIDIAN)),True)
    for j in range(x+10,x+w-6,max(18,w//3)):
        n=R.randrange(-6,7); poly(FX,[(j-4,y+6),(j+4,y+3),(j+n+4,y+h),(j+n-4,y+h)],R.choice((ROCK,GRANITE,SANDSTONE)))
# Physical rims disappear into rear mineral blooms in broad passes, not a rim of confetti.
rand=np.array(im[P]); aura_points=[]
for contour in [roof,base,bank,bridge,F]+G+[east,right_bowl]:
  for (x,y),(X,Y) in zip(contour,contour[1:]):
    L=max(abs(X-x),abs(Y-y))
    if not L:continue
    for t in range(2,L-1,4):
      z=x+(X-x)*t//L; q=y+(Y-y)*t//L
      if not(10<z<W-10 and 9<q<H-14):continue
      if rand[q,z] not in (0,WATER) and R.random()<.75:
        c=R.choice((SANDSTONE,COBBLE,MOSS,EARTH,LIME,GRANITE))
        rect(SCR,z,q+2,z+R.randint(2,7),q+R.randint(4,9),c)
      if R.random()<.38 and rand[max(0,q-2),z]==0:
        aura_points.append((z,q))
# Root curtains arranged at selected wet ledges. Branching moss tassels and
# copper-toned exposed roots are all static rear-plane; none grows into routes.
for g in [(41,164),(115,162),(200,195),(239,155),(288,146),(343,132),(372,133),
          (287,223),(347,271),(369,313),(568,160),(623,145),(646,153),(670,269),(807,232),
          (57,26),(87,22),(195,19),(231,29),(338,32),(458,16),(514,22),(564,27),(605,48),(866,68)]:
    x,y=g
    for offset in range(-14,15,3):
        q=x+offset;h=R.randint(6,34);bow=R.randint(-5,5);c=R.choice((MOSSWALL,MOSS,EARTH,SANDSTONE,69))
        pts=[(q,y),(q+bow,y+6),(q+bow//2,y+h//2),(q+bow+1,y+h)]
        line(SCR,pts,c,1+(offset%4==0))
        if offset%2:
            line(SCR,[(q+bow//2,y+h//2),(q+bow+5,y+2*h//3),(q+bow+5,y+h-2)],c)
# Stalactites, calcite fans and obsidian collars. The atlas has quartz, not amethyst.
for (x,y,w,h) in [(148,18,18,26),(157,20,12,38),(284,40,8,24),(337,33,14,37),(409,14,15,28),
                  (522,21,20,28),(612,52,10,27),(188,175,17,28),(270,152,13,35),(452,179,11,22),
                  (544,169,8,23),(698,213,7,20),(728,247,10,20),(848,224,11,23)]:
    stal(SCR,x,y,w,h,GRANITE)
    stal(SCR,x-w//4,y,w//3,h-4,LIME)
def crystal(x,y,size):
    poly(SCR,[(x-size,y),(x-size//2,y-4),(x+size//2,y-5),(x+size,y)],OBSIDIAN)
    for angle,dx,h in [(-1,-size*2//3,size//2),(1,-size//3,3*size//4),
                        (-1,0,size),(1,size//3,2*size//3),(1,size*2//3,size//2)]:
        b=x+dx;k=max(2,h//6);end=b+angle*k
        poly(SCR,[(b-k,y),(end-k,y-h+3),(end,y-h),(end+k,y-h+4),(b+k,y)],QUARTZ)
        line(SCR,[(end,y-h+2),(b+k-1,y-2)],FROST)
for x,y,s in [(37,232,19),(64,300,23),(161,378,13),(281,379,15),(313,382,23),
              (206,424,17),(866,356,22),(845,396,19),(788,410,12),(539,299,14),(606,294,12)]:
    crystal(x,y,s)
# Tiny shelf growth silhouettes: an explicitly decorative PLIABLE system.
# Moss Wall + packed earth encode leaves and holdfasts, not living Play plant.
for x,y in aura_points[::5]:
    if rand[max(0,y-9),x]:continue
    z=R.randrange(3,12)
    line(SCR,[(x,y),(x-1,y-z//2),(x+1,y-z)],EARTH)
    for j in [-1,1]:
        line(SCR,[(x,y-z//2),(x+j*3,y-z//2-3),(x+j*5,y-z//2-2)],MOSSWALL)
        rect(SCR,x+j*3,y-z//2-5,x+j*3+3,y-z//2-3,MOSS)
# Hanging water ribbons are optical scenery; actual water is the sealed Play
# basins. Clear vertical silhouettes rather than confetti over the flight lane.
def cascade(x,y,X,Y,w):
    h=Y-y
    pts=[(x,y),(x+5,y+4),(X-2,y+11),(X,Y-3),(X+4,Y)]
    line(FX,pts,71,w+3)
    line(FX,[(u+2,v) for u,v in pts],121,max(2,w//3))
    line(FX,[(u-1,v) for u,v in pts],128,2)
    for i in range(9):
        z=R.randrange(-12,13);q=Y+R.randrange(-3,4)
        rect(FX,X+z,q,X+z+R.randrange(1,4),q+1,R.choice((FROST,GLASS,35)))
for spec in [(280,138,304,214,6),(321,223,337,259,5),(353,262,358,302,5),
             (366,309,381,329,5),(388,334,399,351,6),(414,356,430,372,6),
             (456,378,458,410,5),(644,308,666,333,6),(683,348,700,362,5),(715,368,715,407,5),
             (219,405,219,415,4),(54,22,52,74,2),(131,24,131,74,2),(819,236,818,321,2)]:
    cascade(*spec)
# Sandfall texture ribbons stretch along load-bearing sandstone and break into
# narrow tails. Stable sediment on a cliff is not mislabeled as loose Sand.
for j in range(18):
    x=655+j*11
    y=65+int(65*(1-abs(x-752)/98))
    line(SCR,[(x,y-3),((x+750)//2,y+12),(752+((j%7)-3),173+R.randrange(0,15))],R.choice((SANDSTONE,38,109,106)),R.choice((1,2,3)))
# Mineral fenestration under east chute, inset into a rear shelf.
poly(FX,[(618,172),(671,175),(713,203),(755,197),(820,169),(824,178),(763,213),(716,217),(672,193),(631,187)],SANDSTONE)
for x,y in [(639,181),(651,181),(662,185),(674,188),(686,195),(699,201),(716,208),(728,207),(741,204),(752,201),(764,198),(776,191),(791,186),(804,180)]:
    d[FX].ellipse((x-3,y-2,x+3,y+2),fill=OBSIDIAN)
# Short, readable survey posts, and safe route markers where the two gaps
# diverge. No neon bridges that might look like physical floors.
for x,y,c,h in [(330,124,AMBER,13),(375,127,AMBER,10),(430,166,AMBER,12),(484,170,AMBER,10),(529,160,AMBER,9),
                 (597,150,AMBER,10),(628,145,AMBER,10),(406,185,NEON,9),(397,256,NEON,10),
                 (450,371,NEON,10),(497,359,NEON,11),(542,309,NEON,9),(557,194,NEON,10)]:
    rect(SCR,x-1,y-h,x+2,y,50)
    rect(SCR,x-3,y-h,x+4,y-h+3,c)
# Align sparkle films with water surfaces without altering material authority.
for x,X,y in [(17,285,74),(649,831,321),(378,511,408)]:
    for z in range(x,X,5):
        if z%17>2:rect(SCR,z,y,min(X,z+R.randrange(2,6)),y+1,R.choice((35,121,71)))

arr={n:np.array(im[n]) for n in names}
for q in arr.values():q[[0,-1],:]=0;q[:,[0,-1]]=0
cd=distance_transform_edt(arr[P]==0)
rs=7 # 14 native cells, larger than the selected Midge collision envelope.
def clearance(pts):
    hits=[]
    for (x,y),(X,Y) in zip(pts,pts[1:]):
        k=max(1,ceil(hypot(X-x,Y-y)))
        hits.extend((float(cd[round(y+(Y-y)*i/k),round(x+(X-x)*i/k)]),round(x+(X-x)*i/k),round(y+(Y-y)*i/k)) for i in range(k+1))
    val,x,y=min(hits);assert val>rs,(val,x,y,pts)
    return round(S*val,2)
for r in routes.values():
    r['minimum_dry_clearance_native_cells']=clearance(r['pts'])
    r['native_points']=[[S*x,S*y] for x,y in r['pts']]
rects={n:rectangles(q) for n,q in arr.items()}
report={}
for n,q in arr.items():
    recon=np.zeros_like(q)
    for x,y,w,h,m in rects[n]:
        target=recon[y//S:(y+h)//S,x//S:(x+w)//S]
        assert not target.any() and m in material and x>0 and y>0 and x+w<W*S and y+h<H*S
        target[:]=m
    assert np.array_equal(recon,q) and len(rects[n])<=32768,(n,len(rects[n]))
    report[n]={'rectangles':len(rects[n]),'sha256_material_le16':sha256(np.repeat(np.repeat(q,S,0),S,1).astype('<u2').tobytes()).hexdigest(),
        'materials':{str(k):{'cells':v*S*S,'name':material[k]['name']} for k,v in sorted(Counter(map(int,q[q>0])).items())}}
src={'format':'strat0044-authoring-v1','extent':[W*S,H*S],'spawn':routes['Crown Traverse']['native_points'][0],
     'routes':routes,'planes':rects,'materials':report}
(O/'sandfall-source.json').write_text(json.dumps(src,separators=(',',':'))+'\n')
(O/'static-checks.json').write_text(json.dumps({'extent':src['extent'],'planes':report,'routes':routes,'method':'Exact nonoverlapping rectangle reconstruction; conservative air-only margin from route centre to nearest non-air cell.'},indent=2)+'\n')
v=mapview(names)
v.resize((W*S,H*S),0).save(O/'material-diagram.png')
for n,x,y in [('aquifer',5,35),('cascade',237,140),('sandfall',594,87),('lower-vault',357,249)]:
    v.crop((x,y,x+286,y+166)).resize((858,498),0).save(O/('diagram-'+n+'.png'))
for r in routes.values():
    draw=ImageDraw.Draw(v);pts=r['pts']
    for b,e in zip(pts,pts[1:]):
        L=hypot(e[0]-b[0],e[1]-b[1]); N=ceil(L/7)
        for i in range(0,N,2):
            draw.line([(round(b[0]+(e[0]-b[0])*j/N),round(b[1]+(e[1]-b[1])*j/N)) for j in [i,min(i+1,N)]],fill=tuple(r['color']),width=2)
    for x,y in pts:draw.ellipse((x-2,y-2,x+2,y+2),fill=tuple(r['color']),outline=(18,22,30))
for x,y,t,c in [(318,78,'MIDGE SPAWN',(255,207,108)),(381,148,'WEST BREACH',(98,247,221)),(536,154,'EAST BREACH',(98,247,221)),
    (580,112,'SAND THROAT LOOKOUT',(255,207,108)),(464,349,'FLOODLINE ALCOVE',(98,247,221)),(58,50,'UPPER AQUICLUDE',(171,225,248)),
    (676,302,'FLOODED / OPTIONAL',(171,225,248)),(345,24,'Gold: Crown Traverse  |  Cyan: Undertow Loop',(238,245,249))]:label(v,x,y,t,c)
v.resize((W*S,H*S),0).save(O/'route-overlay.png')
print({n:len(q) for n,q in rects.items()},{n:r['minimum_dry_clearance_native_cells'] for n,r in routes.items()})
