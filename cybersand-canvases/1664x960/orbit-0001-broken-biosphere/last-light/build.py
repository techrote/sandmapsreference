#!/usr/bin/env python3
"""ORBIT-0001 authored material geometry. Each layout grid cell = 2 native cells."""
import argparse,json,random
from hashlib import sha256
from pathlib import Path
from collections import Counter
from math import sin,cos,pi,ceil,hypot
import numpy as np
from scipy.ndimage import distance_transform_edt,gaussian_filter
from PIL import Image,ImageDraw,ImageFont
p=argparse.ArgumentParser();p.add_argument('catalogue',type=Path);p.add_argument('--out',type=Path,default=Path(__file__).parent);p.add_argument('--blockout',action='store_true');a=p.parse_args()
O=a.out;O.mkdir(parents=True,exist_ok=True)
W,H,S=832,480,2
BG,FX,SCR,P='background','effects','scripted','play'
names=[BG,FX,SCR,P]
im={n:Image.new('L',(W,H)) for n in names};d={n:ImageDraw.Draw(im[n]) for n in names}
R=random.Random(8601)
AIR,WATER,ICE=0,3,9
CONCRETE,AL,STEEL,GRATE,CARBON=58,114,62,66,130
SLATE,DARK,WIRE,IRON,PIPE=49,72,74,50,68
GLASS,CHEM,FROST=35,71,121
AMBER,CYAN,LED,HAZARD=79,77,80,76
MOSS,EARTH,WOOD,SNOW,ROCK=97,56,46,105,100
material={m['id']:m for m in json.loads(a.catalogue.read_text())['native']['materials'] if m['valid']}
def rect(n,x,y,X,Y,c):
    if X>x and Y>y:d[n].rectangle((round(x),round(y),round(X)-1,round(Y)-1),fill=c)
def poly(n,pts,c):d[n].polygon([(round(x),round(y)) for x,y in pts],fill=c)
def line(n,pts,c,w=1):d[n].line([(round(x),round(y)) for x,y in pts],fill=c,width=w,joint='curve')
def oval(n,x,y,X,Y,c):d[n].ellipse((round(x),round(y),round(X),round(Y)),fill=c)
def labelmask(n,x,y,t,c,scale=1):
    font=ImageFont.truetype('DejaVuSansMono-Bold.ttf',8 if scale==1 else 13)
    mask=Image.new('1',(W,H));ImageDraw.Draw(mask).text((x,y),t,font=font,fill=1)
    im[n].paste(c,mask=mask)
def deck(x,X,y,h=10,m=CONCRETE):
    rect(P,x,y,X,y+h,m);rect(P,x,y,X,y+2,AL);rect(P,x,y+h-2,X,y+h,CARBON)
    for j in range(x+6,X-7,16):
        rect(P,j,y+3,j+2,y+h-2,STEEL)
# Flanking hulls and a closed lower water tank. The big open ring is not collision.
poly(P,[(3,3),(51,3),(51,27),(27,49),(27,369),(43,392),(113,445),(113,475),(3,475)],CONCRETE)
poly(P,[(827,3),(827,475),(763,475),(763,446),(802,422),(805,79),(795,68),(795,13)],CONCRETE)
poly(P,[(3,432),(68,419),(96,428),(134,449),(204,445),(235,426),(258,430),(279,452),(334,467),(433,467),(476,455),(520,440),(552,413),(592,399),(624,396),(638,417),(651,454),(715,452),(761,440),(803,414),(827,431),(827,476),(3,476)],CONCRETE)
# Left greenhouse rim, rooms and service ledges. The shaft x=212..245 is real air.
poly(P,[(40,26),(72,16),(192,16),(219,28),(239,45),(239,61),(229,61),(207,35),(193,28),(77,28),(56,43),(49,55),(40,55)],CONCRETE)
deck(22,211,111,13);deck(247,316,111,9,STEEL)
deck(22,211,181,11);deck(249,337,162,8)
deck(22,211,261,13);deck(249,280,250,9)
deck(30,211,332,13);deck(247,329,314,9)
# B-3 interior end wall and flood service partition.
rect(P,35,267,47,330,CONCRETE)
rect(P,54,365,66,419,CONCRETE)
deck(46,96,388,9)
# Main central bridge and eastern stacks.
deck(270,537,229,9,STEEL)
poly(P,[(528,227),(547,213),(565,196),(589,193),(607,193),(607,206),(573,207),(553,226),(537,239),(528,239)],CONCRETE)
deck(647,809,194,12);deck(647,807,270,13)
deck(648,805,333,13);deck(510,607,335,11)
deck(472,516,350,10);deck(648,804,395,11)
deck(620,720,108,10);deck(720,808,128,12)
poly(P,[(702,24),(787,26),(801,50),(801,59),(781,51),(725,51),(701,45)],CONCRETE)
rect(P,790,49,807,114,CONCRETE)
# Isolated raised cistern island; dry recovery perch underneath lower route.
poly(P,[(286,396),(293,378),(305,371),(374,371),(388,381),(390,403),(375,408),(374,385),(309,385),(300,405),(287,406)],CONCRETE)
# The first blockout's painted waterline did not itself form a seal. Tie
# the surface sills into the hull so the tank cannot drain into side rooms.
rect(P,91,390,100,440,STEEL)
rect(P,549,389,559,429,STEEL)
for x,y,w in [(146,430,17),(319,455,15),(417,453,18),(498,430,15)]:
    rect(P,x,y,x+w,y+9,STEEL)
    rect(P,x+1,y+1,x+w-1,y+2,AL)
# Fill the three connected parts of the actual lower deck to one level; retain
# isolated dry mechanical rooms to the right of the submerged bulkhead.
q=Image.new('L',(W,H));ImageDraw.Draw(q).polygon([(95,393),(553,393),(551,414),(520,439),(476,454),(433,466),(334,466),(279,451),(258,429),(234,425),(205,443),(135,448),(111,433),(95,420)],fill=WATER)
v=np.array(im[P]);b=np.array(q);v[(v==0)&(b>0)]=WATER;im[P].paste(Image.fromarray(v))
routes={
 'Crown Bridge':{'color':[255,212,128],'pts':[(117,84),(183,84),(228,84),(284,85),(348,91),(372,175),(412,205),(505,201),(552,180),(608,168),(687,167),(745,164)]},
 'Floodline Return':{'color':[119,240,218],'pts':[(117,84),(181,85),(230,85),(229,141),(229,205),(229,283),(260,285),(318,284),(378,302),(435,319),(483,315),(559,310),(626,301),(626,237),(625,180),(675,167),(745,164)]}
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

font=ImageFont.load_default(size=11)
def label(view,x,y,t,c):
    dd=ImageDraw.Draw(view);b=dd.textbbox((x,y),t,font=font)
    dd.rounded_rectangle((b[0]-4,b[1]-3,b[2]+4,b[3]+3),radius=3,fill=(12,19,28),outline=(65,79,88))
    dd.text((x,y),t,fill=c,font=font)
def mapview(ids):
    # Diagram only; the actual game shader appearance is not inferred from these swatches.
    g=np.zeros((H,W,3),np.uint8);g[:]=(7,13,23)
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
# Deep sky: a blue water world, snow ridges and a small rock moon. It is a
# rear native material plane, with static clock, not an imported texture.
xx,yy=np.meshgrid(np.arange(W),np.arange(H))
def disc(cx,cy,r,moon=False):
    dx=(xx-cx)/r;dy=(yy-cy)/r;rr=dx*dx+dy*dy
    nz=np.sqrt(np.maximum(0,1-rr))
    noise=np.random.default_rng(219 if moon else 222).uniform(-1,1,(H,W))
    coarse=gaussian_filter(noise,5)*12
    fine=gaussian_filter(noise,1.3)*2.4
    light=(.53*dx-.51*dy+.63*nz)
    coast=.36*sinp(dx*9+dy*15)+.18*sinp(dx*25-dy*15)+.1*sinp(dx*67+dy*44)+coarse
    planet=np.full((H,W),WATER,dtype=np.uint8)
    if moon:
        planet[coast>.1]=114;planet[coast<-.07]=SLATE
        planet[(light>.47)&(coast>.30)]=SNOW
    else:
        planet[(coast>.22)&(light>.16)]=ICE
        planet[(coast>.43)&(light>.32)]=FROST
        clouds=sinp(dx*14+dy*8+1.7*sinp(dx*8))+coarse
        planet[(clouds>.86)&(light>.39)&(coast>.12)]=SNOW
        planet[(light<.05)]=SLATE
        planet[((rr>.914)&(light>.02)&(rr<.988))|((fine>.38)&(coast>.11)&(light>.2))]=ICE
        planet[(rr>.988)&(light>.14)]=FROST
    q=np.array(im[BG]);q[rr<=1]=planet[rr<=1];im[BG].paste(Image.fromarray(q))
sinp=np.sin
for j in range(410):
    x=R.randrange(22,W-22);y=R.randrange(8,412)
    rect(BG,x,y,x+1+(j%31==0),y+1,R.choice((FROST,GLASS,AL)))
for x,y in [(299,49),(609,38),(633,119),(554,92),(375,58)]:
    line(BG,[(x-5,y),(x+5,y)],AL);line(BG,[(x,y-5),(x,y+5)],FROST)
disc(346,258,120);disc(486,137,13,True)
# The ring is a segmented station truss, on its own middle-distance plane.
# The deck bridge in front is the only physical central crossing.
def polar(cx,cy,r,deg):
    a=deg*pi/180.;return (cx+r*cos(a),cy+r*sin(a))
def arc_block(n,cx,cy,r0,r1,a,b,m):
    aa=list(range(a,b+1,2));aa.append(b)
    poly(n,[polar(cx,cy,r1,j) for j in aa]+[polar(cx,cy,r0,j) for j in aa[::-1]],m)
cx,cy=454,172
outer=[(-179,-163),(-157,-119),(-116,-79),(-77,-34),(-33,5),(9,37),(43,82),(87,109),(114,141)]
for a0,b0 in outer:
    arc_block(FX,cx,cy,177,201,a0,b0,STEEL)
    arc_block(FX,cx,cy,187,197,a0+1,b0-1,AL)
    arc_block(FX,cx,cy,177,181,a0,b0,CARBON)
    arc_block(FX,cx,cy,195,201,a0,b0,CONCRETE)
    for z in range(a0+3,b0-1,6):
        if z%17<9:
            arc_block(FX,cx,cy,184,192,z,z+2,GRATE)
        if z%11<5:
            line(FX,[polar(cx,cy,151,z),polar(cx,cy,190,z)],STEEL,4)
        line(FX,[polar(cx,cy,178,z+1),polar(cx,cy,199,z+1)],IRON)
for a0,b0 in [(-149,-135),(-123,-99),(-97,-54),(-49,-18),(-13,8),(43,68),(73,101),(111,125)]:
    arc_block(FX,cx,cy,127,138,a0,b0,STEEL)
    arc_block(FX,cx,cy,135,140,a0+1,b0,AL)
    for z in range(a0+4,b0,9):
        line(FX,[polar(cx,cy,128,z),polar(cx,cy,178,z+3)],GRATE,2)
for z in [-149,-124,-81,-44,-24,12,59,88,111]:
    arc_block(FX,cx,cy,140,195,z-3,z+3,CONCRETE)
    arc_block(FX,cx,cy,143,195,z,z+2,AL)
for z in [-153,-150,-84,-50,-15,28,49,97,118]:
    ax,ay=polar(cx,cy,145,z); bx,by=polar(cx,cy,126,z+7)
    line(FX,[(ax,ay),(bx,by)],WIRE,2)

# Room backs and equipment: render behind the pilot. Leave open bays around
# the marked shaft so backdrops do not masquerade as navigational walls.
rooms=[(31,126,204,181,'A-2'),(33,194,204,261,'B-3'),(44,275,205,332,'B-4'),(97,349,200,430,'PUMP'),
       (679,55,790,127,'C-7'),(665,136,800,194,'C-2'),(651,207,802,270,'GROW'),
       (650,284,796,333,'D-1'),(665,345,796,395,'D-4'),(654,406,789,451,'SEED')]
def backroom(x,y,X,Y,tag):
    rect(FX,x,y,X,Y,CARBON);rect(FX,x+6,y+4,X-6,Y-2,STEEL);rect(FX,x+8,y+6,X-8,Y-3,DARK)
    for j in range(x+11,X-8,20):
        rect(FX,j,y+7,j+2,Y-4,STEEL)
        for yy in range(y+13,Y-6,13): rect(FX,j+2,yy,j+5,yy+2,PIPE)
    for j in range(x+9,X-9,14):
        rect(FX,j,y+3,j+11,y+6,GRATE)
    rect(SCR,x+10,y+3,x+37,y+5,AMBER if tag in ['B-3','C-7'] else CYAN)
    labelmask(SCR,X-38,y+8,tag,AL,2 if tag in ['B-3','C-7'] else 1)
def door(x,y,w,h,warm=True):
    rect(SCR,x,y,x+w,y+h,IRON);rect(SCR,x+3,y+3,x+w-3,y+h,STEEL)
    line(SCR,[(x+3,y+h-1),(x+3,y+4),(x+7,y+1),(x+w-7,y+1),(x+w-4,y+4),(x+w-4,y+h-1)],AMBER if warm else CYAN,2)
    line(SCR,[(x+w//2,y+4),(x+w//2,y+h)],CARBON)
    rect(SCR,x+w//2-3,y+h//2,x+w//2-1,y+h//2+4,AL)
def console(x,y,w=26):
    rect(SCR,x,y,x+w,y+13,STEEL);rect(SCR,x+2,y+2,x+w-3,y+8,CHEM)
    for j in range(x+3,x+w-4,5):
        rect(SCR,j,y+3,j+3,y+4,CYAN)
        rect(SCR,j+1,y+5,j+3,y+7,LED)
    line(SCR,[(x+4,y+13),(x+4,y+17)],AL)
    line(SCR,[(x+w-5,y+13),(x+w-5,y+17)],AL)
def pod(x,y,w=20,h=36,green=True):
    rect(SCR,x+2,y,x+w-2,y+5,AL);rect(SCR,x,y+4,x+w,y+h-5,STEEL)
    rect(SCR,x+3,y+6,x+w-3,y+h-7,CHEM if green else GLASS)
    line(SCR,[(x+4,y+7),(x+4,y+h-10)],FROST)
    rect(SCR,x+3,y+h-9,x+w-3,y+h-5,MOSS if green else STEEL)
    if green:
        line(SCR,[(x+10,y+h-9),(x+9,y+12)],WOOD)
        for j in range(y+12,y+h-11,5):
            line(SCR,[(x+5,j-1),(x+9,j+2),(x+14,j-1)],MOSS,2)
    rect(SCR,x+1,y+h-5,x+w-1,y+h,AL)
    rect(SCR,x+3,y+h-4,x+w-3,y+h-2,CYAN)
for args in rooms:backroom(*args)
door(53,207,35,53)
door(711,63,40,54,True)
door(121,352,36,48,False)
for x,y,w in [(48,152,35),(109,153,38),(87,300,36),(152,306,28),(708,164,34),(752,163,25),(675,310,30),(717,363,29),(319,145,15),(573,184,19)]:console(x,y,w)
for y in (225,411):
    for x in (703,733,763):pod(x,y,20,41,y==225)
for x,y in [(164,242),(278,93),(300,93),(678,88),(698,88),(366,355),(347,355),(545,306),(701,379)]:
    rect(SCR,x,y,x+16,y+16,STEEL);rect(SCR,x+1,y+1,x+15,y+15,AL)
    rect(SCR,x+2,y+2,x+14,y+14,IRON)
    line(SCR,[(x+3,y+3),(x+13,y+13)],STEEL,2)
    rect(SCR,x+3,y+3,x+8,y+5,HAZARD)

# The conservatory is a silhouette behind glass, never a solid slab in Play.
greenhouse=[(48,103),(48,53),(66,39),(76,33),(198,33),(220,49),(229,63),(229,103)]
poly(FX,greenhouse,GLASS)
line(FX,greenhouse+[greenhouse[0]],AL,3)
rect(FX,51,96,227,105,EARTH)
for x in (72,102,133,165,195,220):line(FX,[(x,38 if x<205 else 49),(x,103)],STEEL,2)
for x in range(54,222,17):
    h=R.randrange(7,19)
    line(FX,[(x,99),(x,98-h),(x+4,94-h)],WOOD,2)
    oval(FX,x-7,94-h,x+9,103-h,MOSS)
# Deliberate spreading tree and fern terraces under the west glazing.
for pts,w in [([(130,101),(125,78),(122,63)],7), ([(126,83),(111,72),(100,63)],5),
              ([(126,79),(143,62),(155,60)],5), ([(121,71),(130,60),(136,51)],3)]:
    line(SCR,pts,WOOD,w)
for x,y,w,h in [(103,62,20,10),(119,58,17,13),(137,52,16,13),(153,62,18,11),(167,66,11,7)]:
    oval(SCR,x-w,y-h,x+w,y+h,MOSS)
    for j in range(14):
        dx=R.randint(-w+4,w-4);dy=R.randint(-h+3,h-3) if h>=3 else 0
        if (dx/w)**2+(dy/h)**2<.8:rect(SCR,x+dx,y+dy,x+dx+R.randrange(2,5),y+dy+2,R.choice((42,97,56)))
for x in (66,99,126,157,192):
    rect(SCR,x,45,x+15,47,CYAN)

# Amber survey rails on actual ledges. Separate cyan markers identify air
# descent slots; rear ladders are scenery rather than climbable collision.
def rail(x,X,y):
    rect(SCR,x,y-7,X,y-6,AMBER);rect(SCR,x,y-4,X,y-3,STEEL)
    for i in range(x+1,X,10):rect(SCR,i,y-7,i+1,y,AL)
def ladder(x,y,Y):
    for i in (x,x+7):rect(FX,i,y,i+1,Y,53)
    for j in range(y,Y,5):rect(FX,x,j,x+8,j+1,AL)
for x,X,y in [(247,314,111),(250,335,162),(273,536,229),(624,719,108),(652,705,194),(315,378,371),(477,514,350),(252,324,314)]:rail(x,X,y)
for x,y,Y in [(215,114,253),(218,267,332),(630,197,321),(610,243,334),(574,207,318),(288,319,362),(485,354,400),(191,345,390)]:ladder(x,y,Y)
for x,y,tag in [(229,102,'W'),(229,198,'W'),(230,272,'W'),(626,314,'E'),(624,248,'E'),(626,190,'E')]:
    line(SCR,[(x-3,y),(x+3,y),(x,y+4),(x-3,y)],CYAN)
    labelmask(SCR,x+6,y-4,tag,CYAN)
for x,X,y in [(280,534,237),(55,205,340),(653,795,339),(36,201,189)]:
    rect(SCR,x,y+1,X,y+3,GRATE)
    for j in range(x+2,X-7,16):line(SCR,[(j,y+2),(j+8,y+9),(j+14,y+2)],GRATE)
for x,y in [(63,113),(140,117),(173,181),(255,166),(273,233),(319,232),(495,231),(564,199),(680,198),(753,273),(702,336),(346,380),(180,336),(375,53),(585,73),(703,44)]:
    for j in range(-6,7,3):
        h=R.randint(5,26)
        line(SCR,[(x+j,y),(x+j+R.randrange(-4,3),y+h//2),(x+j+2,y+h)],R.choice((MOSS,MOSS,EARTH)),1)
    rect(SCR,x-5,y-1,x+7,y+1,MOSS)
# Foundation wiring, submerged instrumentation and controlled construction seams.
for x,y,w in [(30,198,9),(782,197,8),(165,283,10),(327,394,18),(418,414,12),(545,356,11),(766,347,10)]:
    line(FX,[(x,y),(x,y+23),(x+w,y+33),(x+w,y+55)],PIPE,3)
    line(FX,[(x+1,y+1),(x+1,y+20),(x+w+1,y+32),(x+w+1,y+54)],68)
for x,y in [(317,418),(342,423),(364,426),(409,440),(471,431),(529,407)]:console(x,y,12)
# === Second pass: author from the reference depth tracing, distant-to-near. ===
# Empty/solid/water topology on Play is an invariant. Only immobile steel
# cladding and joints can replace existing grey hull cells, never air or water.
mat_before=np.array(im[P])
skin=mat_before.copy()
YY,XX=np.indices(skin.shape)
still=(mat_before>0)&(mat_before!=WATER)
thickness=distance_transform_edt(still)
hull=(mat_before==CONCRETE)
# Bulkhead panels: long pale field, irregular missing panels, exposed dark seams.
tier=YY//14
brickx=(XX+(tier%2)*12)%25
bricky=YY%14
is_face=((XX//25+3*tier)%11!=0) & (thickness>1)
skin[hull & is_face]=AL
skin[hull & is_face & ((brickx==0)|(bricky==0))]=STEEL
skin[hull & is_face & (((brickx==3)|(brickx==21)) & ((bricky==2)|(bricky==11)))]=IRON
chip=(sinp(XX*.6+YY*.7)+sinp(XX*.17-YY*.27)+sinp(XX*.31+YY*.38)>2.47)
skin[hull & is_face & chip & (thickness>2)]=CONCRETE
skin[hull & (thickness<=2) & ((XX*3+YY)//10%9==4)]=113 # zinc edge repair
assert np.array_equal(still,(skin>0)&(skin!=WATER)) and np.array_equal(mat_before==WATER,skin==WATER)
im[P].paste(Image.fromarray(skin))

# FX / ring. Step the cap irregularly, expose discontinuous sheared ribs,
# and put split skins over existing arcs without filling their sky breaks.
cap=[(205,22),(237,10),(270,10),(290,16),(313,13),(337,12),(366,2),(418,2),(437,8),
     (428,15),(396,18),(378,16),(352,22),(329,23),(306,30),(282,29),(267,31),(250,29),(232,34),(219,33)]
poly(FX,cap,CARBON)
line(FX,[(213,21),(250,17),(286,21),(314,17),(343,16),(372,8),(413,7),(429,11)],STEEL,7)
for i,(x,y,w,h) in enumerate([(217,19,22,8),(240,13,17,11),(262,15,20,11),(292,18,13,9),(314,11,23,11),
                              (342,9,14,13),(368,6,15,9),(391,4,24,11)]):
    rect(FX,x,y,x+w,y+h,AL if i%5!=2 else 113)
    rect(FX,x+1,y+h-2,x+w-1,y+h,STEEL)
    for u in (x+2,x+w-3):rect(FX,u,y+2,u+1,y+4,IRON)
# More authentic staggered ribs with broad bright crown plates and shadowed
# lower ring. Jagged broken ends are deliberately visible against the sky.
for i,(a0,b0,r0,r1) in enumerate([(-142,-118,193,204),(-101,-81,181,195),(-77,-64,196,205),(-63,-53,185,201),
                                      (-46,-36,183,202),(-29,-19,191,204),(-17,-8,189,201),(17,31,190,201),
                                      (54,68,178,190),(84,97,187,202),(116,132,186,198)]):
    arc_block(FX,cx,cy,r0,r1,a0,b0,AL if i<8 else STEEL)
    arc_block(FX,cx,cy,r0,r0+2,a0,b0,CARBON)
    for theta in range(a0+2,b0,4):
        line(FX,[polar(cx,cy,r0,theta-1),polar(cx,cy,r1,theta)],IRON,1)
    for theta in (a0+1,b0-2):
        line(FX,[polar(cx,cy,r0+3,theta),polar(cx,cy,r0+6,theta)],113,2)
for at in [-147,-108,-75,-55,-24,5,18,42,73,106]:
    t=polar(cx,cy,138,at); k=polar(cx,cy,121,at+3); l=polar(cx,cy,117,at+6)
    line(FX,[t,k,l],IRON,3)
    line(FX,[t,k],STEEL)
for at in [-137,-125,-95,-61,-50,-31,15,57,92,110]:
    x,y=polar(cx,cy,140,at);x,y=round(x),round(y)
    for off in range(-6,8,3):
        h=R.randrange(5,17)
        line(FX,[(x+off,y),(x+off+2,y+h//2),(x+off+1,y+h)],R.choice((MOSS,42,EARTH,WOOD)))
# Lower behind the deck, the reference reads like a dark truss silhouette.
for a0,b0 in [(41,73),(79,103),(107,135)]:
    arc_block(FX,cx,cy,165,175,a0,b0,CARBON)
    arc_block(FX,cx,cy,169,173,a0,b0,STEEL)
    for z in range(a0+4,b0,7):
        line(FX,[polar(cx,cy,160,z-1),polar(cx,cy,175,z)],IRON,3)

# FX/SCRIPTED conservatory: separators sit farther back; a tapered glass
# pavilion catches its own overhead lamps. Branches, leaves and roots are
# material shapes, not a pixel trace of the artwork.
gh=[(51,103),(51,55),(67,42),(79,35),(193,35),(216,50),(225,64),(225,103)]
poly(FX,gh,CHEM)
line(FX,gh+[gh[0]],AL,2)
for x in (74,106,140,173,205):
    line(FX,[(x,39 if x<194 else 49),(x,102)],STEEL,2)
for k in [55,78,109,137,166,194]:
    top=42 if k<194 else 49
    line(FX,[(k,top+13),(k+9,top+2)],FROST)
    line(FX,[(k+9,top+14),(k+18,top+4)],35)
for x in range(59,217,5):
    y=R.randrange(91,103)
    oval(FX,x-5,y-5,x+6,104,R.choice((MOSS,42,56)))
    for z in range(2,6):
        line(FX,[(x,y),(x+z-2,y-6-z)],R.choice((97,42,46)))
for x,y,rx,ry in [(99,63,16,7),(113,59,17,7),(126,54,18,8),(138,52,14,7),(157,61,16,8),(172,64,13,6)]:
    for j in range(22):
        x0=x+R.randint(-rx,rx);y0=y+R.randint(-ry,ry)
        if ((x0-x)/rx)**2+((y0-y)/ry)**2>.92:continue
        oval(SCR,x0,y0,x0+R.randint(2,6),y0+R.randint(1,3),R.choice((97,42,97,56)))
for x,y,Hh in [(58,96,15),(72,98,12),(89,100,8),(166,101,14),(181,100,17),(194,103,13),(212,102,10)]:
    line(SCR,[(x,y),(x-2,y-Hh//2),(x-1,y-Hh)],WOOD)
    for j in range(3,Hh-1,3):
        line(SCR,[(x,y-j),(x-4-j//3,y-j-3)],42)
        line(SCR,[(x,y-j),(x+4+j//3,y-j-4)],MOSS)
    rect(SCR,x-4,y,x+5,y+3,53)
for x in (67,94,126,156,187):
    rect(SCR,x,46,x+14,48,CYAN);rect(SCR,x+2,48,x+12,49,FROST)
# Distinct lock and module wall surfaces. Printed labels and safety strips
# are part of the decorative surface; the bed behind them takes no collision.
def warning_field(x,y,w,h,tag):
    rect(SCR,x,y,x+w,y+h,IRON)
    rect(SCR,x+2,y+2,x+w-2,y+h-2,STEEL)
    for j in range(y+6,y+h-6,12):
        rect(SCR,x+2,j,x+3,j+2,AL);rect(SCR,x+w-3,j,x+w-2,j+2,113)
    rect(SCR,x+3,y+h-12,x+w-3,y+h-4,HAZARD)
    labelmask(SCR,x+5,y+6,tag,AL,2)
warning_field(100,205,48,45,'B-3')
warning_field(750,68,36,47,'C-7')
for x,y in [(49,138),(82,142),(112,139),(147,141),(71,294),(121,289),(675,152),(712,151),(749,151),
            (669,290),(704,290),(735,290),(683,365),(709,364),(751,370)]:
    rect(SCR,x,y,x+14,y+3,IRON)
    rect(SCR,x+1,y+1,x+13,y+2,CYAN)
    line(SCR,[(x+1,y+3),(x-2,y+6)],CHEM)
    line(SCR,[(x+12,y+3),(x+15,y+6)],CHEM)
for x,y,t in [(45,173,'AIR'),(151,171,'VAC'),(54,252,'LOCK'),(664,188,'COM'),(683,264,'G-05'),(664,327,'GAS'),(753,444,'H2O')]:
    rect(SCR,x-2,y-2,x+22,y+7,IRON);labelmask(SCR,x,y,t,AL)
# Service cases, screwheads, stanchion ties and interrupted on-deck conduit.
for x,y,w,h in [(180,95,14,12),(305,151,9,8),(560,183,14,8),(603,176,11,8),(658,184,21,10),(773,258,18,11),
                (130,316,24,14),(100,317,16,13),(352,355,17,14),(374,355,11,13),(686,379,20,15)]:
    rect(SCR,x,y,x+w,y+h,STEEL);rect(SCR,x+1,y+1,x+w-1,y+3,AL)
    rect(SCR,x+2,y+3,x+w-2,y+h-2,CARBON)
    line(SCR,[(x+1,y+h-2),(x+w-2,y+2)],STEEL,2)
    for dx in (3,w-5):rect(SCR,x+dx,y+2,x+dx+2,y+4,53)
for x, X, y in [(44,209,119),(34,207,191),(45,206,270),(44,207,342),(652,806,205),(651,802,279),(651,800,343),(651,794,405)]:
    line(SCR,[(x,y+2),(x+7,y+5),(X-1,y+5)],PIPE,2)
    for j in range(x+13,X-1,19):
        rect(SCR,j,y+3,j+2,y+7,113)
# Hanging biological mats along upper ruins, bridge underside and top of
# stepped side decks. The route gaps receive markers but no fake solid edges.
for x,y,xw in [(44,113,81),(140,114,56),(229,30,38),(272,24,36),(332,20,38),(391,14,29),
               (244,165,69),(277,234,38),(470,233,62),(566,199,34),(653,194,42),(690,42,50),
               (760,45,34),(661,272,114),(52,334,81),(149,332,53),(472,351,36),(318,371,57)]:
    for j in range(x,x+xw,4):
        if R.random()<.21:continue
        z=y+R.randrange(-1,4);h=R.randrange(6,23);dx=R.randrange(-5,5)
        rect(SCR,j-1,z-2,j+4,z+1,R.choice((42,97,56)))
        line(SCR,[(j,z),(j+1,z+5),(j+dx,z+h//2),(j+dx-1,z+h)],R.choice((97,42,56,46)))
        if j%3!=0:
            line(SCR,[(j+dx,z+h//2),(j+dx+3,z+h//2+3),(j+dx+4,z+h-3)],97)
# Emphasize the waterline without replacing the native Water shader or moving
# the tank. Three short suspended fixtures and broken glints remain behind it.
for x in [118,210,264,398,476,531]:
    line(FX,[(x,366),(x,382),(x+3,387),(x+3,391)],PIPE,2)
    rect(SCR,x+1,387,x+8,390,STEEL)
    rect(SCR,x+2,391,x+7,392,CYAN)
for x in range(102,549,7):
    if 292<x<390 or R.randrange(5)>2:continue
    rect(SCR,x,392,x+R.randrange(2,7),393,R.choice((121,71,35)))

# === TEN YEARS WITHOUT MAINTENANCE ===
# Macroscopic runoff, contact rust and damp moss follow gravity, seams and
# wetness. This is native material placement, not a rasterized colour match.
R=random.Random(1000101)
RUST,BRONZE,COPPER,PATINA,PIPE_CU,BARE,ZINC=65,52,53,54,69,117,113
GREEN,MOSS_STONE,WOODROOT=11,42,83
vref=np.array(im[P]).copy()
is_solid=(vref>0)&(vref!=WATER)
wall_dist=distance_transform_edt(is_solid)
pweather=Image.new('L',(W,H));pd=ImageDraw.Draw(pweather)
def pp(pts,m):pd.polygon([(round(x),round(y)) for x,y in pts],fill=m)
def pl(pts,m,w=1):pd.line([(round(x),round(y)) for x,y in pts],fill=m,width=w)
def patch(x,y,rx,ry,m,detail=.28):
    # angular flakes, not a repeating noise field
    points=[]
    for j in range(9):
        t=j*2*pi/9;u=R.uniform(1-detail,1+detail)
        points.append((x+rx*u*cos(t),y+ry*u*sin(t)))
    pp(points,m)
# Broad soot and damp patches, concentrated at aging joints and lower
# structures, leaving patchy intact pale islands at the top of each beam.
for x,y,w,h in [(14,94,18,45),(46,114,40,9),(164,114,32,8),(228,41,13,11),
                 (34,188,52,11),(119,186,29,9),(201,190,29,8),(64,266,55,8),(154,263,27,7),
                 (33,331,15,23),(113,338,42,9),(198,332,27,8),(259,319,12,10),
                 (283,235,27,7),(428,234,57,6),(522,236,28,7),(547,219,11,10),(576,205,19,6),
                 (739,27,39,11),(803,112,17,51),(772,135,30,13),(663,199,28,8),(759,198,55,8),
                 (688,273,41,9),(755,277,22,8),(798,285,12,30),(665,337,45,9),(769,342,43,9),
                 (703,402,43,8),(787,449,30,16),(75,423,45,15),(171,449,37,17),
                 (281,450,30,18),(394,464,53,9),(506,448,34,16),(558,418,23,16),(639,456,45,17)]:
    patch(x,y,w,h,BARE)
    for j in range(5):
        dx=R.randint(-w,w);dy=R.randint(-h,h)
        patch(x+dx,y+dy,R.randrange(2,9),R.randrange(1,5),R.choice((RUST,CONCRETE,IRON,BRONZE)))
# Runoff trails wick down from a seam. A dark edge plus irregular copper oxide
# makes the scars visible without repaving the panel in whole blocks.
for x0,x1,y,prob in [(6,34,17,.6),(52,220,111,.67),(250,314,161,.62),(25,211,182,.71),
                       (26,212,263,.61),(30,211,332,.73),(273,534,229,.45),(531,590,210,.62),
                       (647,807,194,.55),(648,806,268,.72),(650,803,334,.72),(648,805,395,.63),
                       (94,544,390,.67),(646,802,452,.74)]:
    for x in range(x0,x1,5):
        if R.random()>prob:continue
        h=R.randrange(2,10); dx=R.choice((-2,-1,0,0,1))
        pl([(x,y-1),(x,y+2),(x+dx,y+h)],R.choice((RUST,RUST,BRONZE,BARE)),R.choice((1,2,3)))
        if h>5:pl([(x+1,y),(x+1,y+3),(x+dx+1,y+h-2)],RUST)
# Retain distinct plate joints; break their perfect rectangular silhouette
# with biased chips along existing air boundaries, never remove material.
rng=np.random.default_rng(11457)
lo=gaussian_filter(rng.random((H,W))-.5,1.0)
ww=np.array(pweather)
out=vref.copy()
sel=(ww>0)&is_solid
out[sel]=ww[sel]
face=(wall_dist<=2.1)&is_solid&(lo>.038)
out[face & (lo<.085)]=BARE
out[face & (lo>=.085)]=RUST
white=(wall_dist<4.1)&is_solid&(lo<-.097)&(ww!=RUST)
out[white]=ZINC
# Damp hard cladding along basin walls is oxidised copper or mossy masonry;
# the actual Water cells remain the stock simulator material.
for x,y,rx,ry,m in [(98,397,12,9,PATINA),(101,423,11,8,RUST),(155,441,22,7,MOSS_STONE),(230,428,22,11,MOSS_STONE),
                    (348,381,39,10,RUST),(304,399,12,14,PATINA),(382,401,10,14,PATINA),
                    (345,467,24,7,MOSS_STONE),(415,465,28,8,MOSS_STONE),(498,451,25,12,BARE),
                    (549,409,15,17,PATINA),(647,425,20,8,RUST),(761,446,34,14,BARE)]:
    pp([(x-rx,y),(x-rx//2,y-ry),(x+rx//2,y-ry),(x+rx,y-1),(x+rx//2,y+ry),(x-rx//2,y+ry)],m)
ww2=np.array(pweather)
newwet=(ww2!=ww)&(ww2>0)&is_solid
out[newwet]=ww2[newwet]
assert np.array_equal((out>0)&(out!=WATER),is_solid) and np.array_equal(vref==WATER,out==WATER)
im[P].paste(Image.fromarray(out))
# Ring weathering: rust runs down the crowns of pale plates, while the
# underside silhouette is dark enough to read behind the blue limb.
origfx=np.array(im[FX])
fweather=Image.new('L',(W,H));fd=ImageDraw.Draw(fweather)
def fp(pts,m):fd.polygon([(round(x),round(y)) for x,y in pts],fill=m)
def fline(pts,m,w=1):fd.line([(round(x),round(y)) for x,y in pts],fill=m,width=w)
for a0,b0 in outer:
    for z in range(a0+2,b0-2,3):
        r=R.randrange(182,201)
        p0=polar(cx,cy,r,z); p1=polar(cx,cy,r-3,z+R.randrange(1,3))
        fline([p0,p1,(p1[0]+R.randrange(-2,3),p1[1]+R.randrange(2,7))],R.choice((RUST,RUST,BARE,BRONZE)),R.choice((1,1,2,3)))
for a0,b0,r in [(-138,-106,203),(-80,-37,204),(-29,11,204),(-128,-99,140),(-95,-56,140),(-42,-18,140),(50,128,176)]:
    for z in range(a0,b0,2):
        X,Y=polar(cx,cy,r,z);u=R.randrange(2,7)
        if R.random()<.15:continue
        fline([(X,Y),(X-1,Y+u),(X+2,Y+u+R.randrange(2,6))],R.choice((RUST,BRONZE,RUST,BARE)),1+(z%5==0))
fws=np.array(fweather)
mi=(fws>0)&np.isin(origfx,[AL,STEEL,CONCRETE,ZINC,IRON,CARBON,GRATE])
origfx[mi]=fws[mi]
# Lower exposed ribs recede behind the surface bridge, not the other way around.
rf=(XX-cx)**2+(YY-cy)**2
shadow=(YY>264)&(XX>261)&(XX<632)&(rf>99**2)&(rf<203**2)
origfx[shadow & np.isin(origfx,[AL,CONCRETE,ZINC])]=BARE
origfx[shadow & np.isin(origfx,[GRATE,STEEL])]=IRON
im[FX].paste(Image.fromarray(origfx))
# Failing room plant: hydraulic feed lines stain beneath floor panels,
# darkness persists between the surviving screened stations.
ports=[(48,145),(102,147),(149,154),(66,308),(121,296),(680,150),(729,151),(670,291),(720,294),(675,365),(748,366)]
for i,(x,y) in enumerate(ports):
    k=R.randrange(9,32);dy=R.randrange(7,18)
    line(SCR,[(x-5,y+1),(x-5,y+6),(x+k,y+6),(x+k,y+6+dy)],IRON,2)
    line(SCR,[(x-4,y+2),(x-4,y+5),(x+k-1,y+5),(x+k-1,y+8+dy)],R.choice((RUST,PIPE_CU,PATINA)))
    for j in range(0,k,6):
        rect(SCR,x+j,y+4,x+j+1,y+6,BRONZE)
    for h in range(R.randrange(6,18)):
        u=R.randrange(-5,k+3);v=R.randrange(8,max(9,dy+8))
        if R.random()<.8:rect(SCR,x+u,y+v,x+u+R.randrange(1,4),y+v+1,R.choice((RUST,BARE,STEEL,PATINA)))
# Lock service stencil and deliberate warmth. C-7 is dark/unlit; B-3 keeps
# one old amber lamp. Do not mistake warmth from copper for an open door.
rect(SCR,711,63,751,117,RUST);rect(SCR,714,66,749,115,BARE)
rect(SCR,715,68,747,112,IRON)
for X in [716,744]:line(SCR,[(X,68),(X,112)],RUST,2)
rect(SCR,729,70,730,110,RUST)
line(SCR,[(719,72),(742,72),(742,108),(719,108),(719,72)],STEEL)
rect(SCR,753,104,781,110,RUST)
for j in range(753,779,6):line(SCR,[(j,109),(j+4,104)],BRONZE,2)
labelmask(SCR,752,79,'C-7',ZINC,2)
rect(SCR,56,207,86,212,IRON);rect(SCR,62,209,77,211,AMBER)
rect(SCR,57,218,84,259,BRONZE)
rect(SCR,60,220,82,257,BARE);line(SCR,[(60,253),(60,222),(64,218),(79,218),(83,222),(83,255)],RUST,2)
line(SCR,[(71,220),(71,255)],IRON,2)
for k in range(22):
    x=R.randrange(61,81);y=R.randrange(221,256)
    rect(SCR,x,y,x+R.randrange(1,4),y+1,R.choice((RUST,BRONZE,BARE)))
rect(SCR,102,233,146,247,RUST)
for j in range(102,141,8):line(SCR,[(j,246),(j+8,234)],BRONZE,2)
labelmask(SCR,107,216,'B-3',ZINC,2)
# Damaged bridge rail paint and old suspended power loops.
for x in range(278,532,6):
    if R.random()<.68:
        rect(SCR,x,222,x+R.randrange(2,6),223,R.choice((BRONZE,RUST,AL)))
for x,y,L,h in [(276,241,42,12),(319,238,36,8),(363,239,53,12),(421,238,33,9),(459,239,48,12),(505,238,22,7),
                (230,180,28,7),(665,279,50,7),(96,345,44,8),(681,346,36,6)]:
    pts=[(x+i,y+h*sin(pi*i/L)**.72+R.choice((0,0,0,1))) for i in range(0,L+1,3)]
    line(FX,pts,IRON,2);line(FX,pts[::2],RUST)
    for X,Y in [pts[0],pts[-1]]:rect(SCR,round(X)-1,round(Y)-2,round(X)+2,round(Y)+2,BRONZE)
# Overgrowth follows horizontal seams and sheltered ledges. Deep canopy
# follows the wet ceiling; small branching leaves break line silhouettes.
def vines(x,y,X,density=0.67,h0=6,h1=33,wet=False):
    for j in range(x,X,3):
        if R.random()>density:continue
        k=j+R.choice((-2,-1,0,1,2));w=R.randrange(2,8)
        q=y+R.randint(-3,1)
        oval(SCR,k-w//2,q-2,k+w,q+R.randrange(1,4),R.choice((MOSS,MOSS_STONE,MOSS,56)))
        if R.random()<.39:
            dx=R.randrange(-4,5)
            line(SCR,[(k,q),(k+dx,q-4),(k+dx+2,q-7)],MOSS,1)
            rect(SCR,k+dx-1,q-6,k+dx+1,q-4,GREEN)
        if R.random()<.59:
            h=R.randrange(h0,h1);jitter=R.randrange(-4,5);seed=R.randrange(1,6)
            pts=[(k+jitter*i/h+1.5*sin(i*.24+seed),q+i) for i in range(0,h+1,3)]
            line(SCR,pts,R.choice((MOSS,MOSS_STONE,MOSS,WOODROOT)),R.choice((1,1,2)))
            for pi,(px,py) in enumerate(pts[1:-1:2]):
                b=R.choice((-1,1));z=R.randrange(2,5)
                line(SCR,[(px,py),(px+z*b,py-1),(px+(z+1)*b,py+1)],R.choice((GREEN,MOSS_STONE,MOSS)))
            if wet and len(pts)>2:line(SCR,[pts[-2],pts[-1]],PATINA)
# Inspection windows, water lip, crown, flanks, and bridges each have an
# intentional density, leaving the lift mouths as readable voids.
for y,x,X,density in [(105,44,210,.96),(34,58,215,.94),(27,210,286,.85),(22,282,432,.9),(111,246,314,.73),
                 (181,25,209,.77),(164,249,335,.93),(230,273,535,.66),(193,649,805,.86),
                 (109,624,718,.68),(46,705,782,.92),(262,26,210,.94),(271,651,803,.76),
                 (333,41,207,.93),(315,247,328,.90),(335,513,607,.75),(334,651,805,.96),(350,472,515,.85),
                 (396,650,802,.82),(372,297,382,.87),(390,105,173,.70),(449,670,788,.87)]:
    vines(x,y,X,density,h1=33 if y<375 else 19,wet=y>=335)
for z in (-148,-138,-127,-108,-98,-82,-73,-61,-56,-46,-32,-24,-12,4,20,47,66,79):
    x,y=polar(cx,cy,142 if z%4 else 194,z)
    vines(round(x)-6,round(y),round(x)+8,.67,h0=8,h1=25)
# Greenhouse undergrowth: uneven ferns, pale leaf edges and stems back to beds.
for j in range(115):
    x=R.randrange(54,222);y=R.randrange(82,105)
    if R.random()<.72:
        L=R.randrange(3,15);dx=R.randrange(-7,8)
        line(SCR,[(x,y),(x+dx//2,y-L//2),(x+dx,y-L)],R.choice((MOSS,MOSS_STONE,GREEN)))
        if L>7:
            for a0 in (-1,1):
                line(SCR,[(x+dx//2,y-L//2),(x+dx//2+a0*3,y-L//2-3)],R.choice((MOSS,GREEN)))
for x,y in [(80,52),(110,50),(149,48),(188,49)]:
    rect(SCR,x,y,x+9,y+1,FROST)
    line(FX,[(x-2,y+2),(x-8,y+8)],CHEM,2)
    line(FX,[(x+9,y+1),(x+13,y+8)],CHEM,2)
# Your reference's water is visibly translucent. Keep these stock Water
# pixels live instead of swapping them for scenic glass. Only document the
# native optical gap; a selective high contrast foam line sits just above it.
for x in range(102,547,5):
    if 292<x<389 or R.random()<.59:continue
    rect(SCR,x,392,x+R.randrange(1,5),393,R.choice((121,35,71,37)))

# LAST LIGHT: rebuild the value hierarchy as places you can inhabit.
# Actual decorative geometry, not a sprite or colour-filtered reference.
# Start with one continuous station skeleton behind the disconnected rooms.
R=random.Random(1122)
NAVY=72; BRASS=119; BULB=127; TOAST=52; BENCH=46
AQUA=71; DARK=130; RIM=113
# Left service spine flows behind the conservatory and lower quarters. Open
# scalloped holes and inset ribs keep the lift readable as air rather than
# mistaken solid Play tiles. A matching linked spine rises from the east cistern.
spineL=[(201,22),(225,19),(251,40),(253,100),(246,127),(230,153),(239,178),(236,223),
        (249,267),(238,299),(245,326),(229,354),(245,390),(235,417),(214,409),(207,364),
        (216,322),(208,292),(217,254),(202,216),(209,184),(202,155),(211,116),(203,76)]
spineR=[(639,78),(664,73),(690,110),(682,139),(663,176),(668,203),(651,236),(664,266),(657,300),
        (660,325),(643,352),(655,386),(638,424),(618,416),(633,373),(624,339),(637,309),
        (632,273),(639,241),(629,205),(638,169),(652,135),(642,109)]
for points in [spineL,spineR]:
    poly(FX,points,DARK)
for x,y,w,h in [(213,83,31,58),(213,170,22,53),(221,249,23,51),(222,319,19,54),
                (640,147,24,55),(641,216,20,60),(644,287,16,55),(633,354,20,54)]:
    pts=[(x,y+4),(x+5,y),(x+w-5,y),(x+w,y+4),(x+w,y+h-4),(x+w-4,y+h),(x+4,y+h),(x,y+h-4)]
    poly(FX,pts,BARE)
    poly(FX,[(x+3,y+7),(x+7,y+3),(x+w-6,y+3),(x+w-3,y+7),(x+w-3,y+h-6),(x+3,y+h-6)],DARK)
    for k in range(y+11,y+h-7,12):rect(FX,x+3,k,x+w-3,k+1,IRON)
    line(FX,[(x+2,y+7),(x+2,y+h-9)],RUST)
for pts in [[(200,69),(207,98),(207,141),(226,162),(225,218),(242,253),(232,306),(235,349),(226,370),(232,405)],
            [(671,106),(650,144),(646,178),(654,207),(645,253),(653,284),(644,316),(649,351),(640,376),(644,402)]]:
    line(FX,pts,IRON,4)
    line(FX,[(x-2,y) for x,y in pts],PIPE_CU,2)
    for x,y in pts[2:-2]:
        rect(FX,x-4,y-1,x+3,y+2,BARE)
        rect(FX,x-3,y,x+1,y+1,COPPER)
# Curved crown guard joins the left garden to the ring silhouette, with
# one weak warm service rail crossing the old canopy. It is all rear scenery.
poly(FX,[(223,18),(251,9),(288,13),(314,7),(354,5),(398,1),(418,1),(428,11),
         (395,18),(361,15),(330,19),(308,26),(285,24),(266,28),(249,28),(235,37)],DARK)
line(FX,[(224,21),(252,14),(283,18),(315,12),(352,10),(397,6),(420,8)],BARE,5)
line(FX,[(225,23),(252,16),(284,20),(315,14),(353,12),(395,8),(413,9)],BRONZE)
# Additional shared bowed braces are emphatically below the walkway, not
# platform-shaped floating bars in the traversable air.
for x,y,k in [(280,239,21),(328,240,28),(475,240,29),(521,234,28),(501,349,25),(318,320,23)]:
    poly(FX,[(x-5,y),(x+k,y),(x+k-6,y+4),(x+6,y+15),(x,y+24),(x,y+8)],DARK)
    line(FX,[(x-2,y+5),(x+8,y+6),(x+17,y+2)],BARE,2)
# Deep lower central retaining wall binds the island, piers and both banks.
# Keep some negative space against the planet. Cool recesses sit behind water.
poly(FX,[(240,386),(270,379),(293,383),(307,392),(381,390),(397,376),(426,370),(452,361),(491,363),
          (525,354),(569,367),(603,361),(633,387),(629,423),(573,456),(338,458),(273,438)],DARK)
for x in [253,291,340,391,432,478,524,572,614]:
    poly(FX,[(x-4,392),(x+6,389),(x+8,439),(x-7,439)],IRON)
    line(FX,[(x-3,394),(x-4,433)],PATINA)
for x,y,w in [(265,410,24),(324,403,35),(389,403,29),(446,392,32),(518,389,36)]:
    poly(FX,[(x,y+24),(x,y+8),(x+6,y+2),(x+w-6,y+2),(x+w,y+8),(x+w,y+24)],BARE)
    poly(FX,[(x+3,y+23),(x+3,y+9),(x+8,y+5),(x+w-9,y+5),(x+w-3,y+9),(x+w-3,y+23)],NAVY)
# Remove the uniformly bright internal screen strips on a few lower bays
# and inset the remaining equipment into shadowed returns.
for x,y,X,Y in [(44,276,207,332),(658,136,789,191),(650,283,796,331),(669,347,793,394)]:
    rect(FX,x+3,y+4,X-3,Y-4,IRON)
    pts=[(x+10,y+11),(x+16,y+6),(X-15,y+6),(X-8,y+11),(X-8,Y-6),(x+10,Y-6)]
    poly(FX,pts,DARK);line(FX,pts,BARE,2)
    for k in range(x+16,X-8,16):rect(FX,k,y+10,k+1,Y-8,IRON)
    for k in range(x+12,X-8,19):
        rect(FX,k,Y-10,k+9,Y-7,BARE)
        rect(FX,k,Y-9,k+1,Y-8,BRONZE)
# Material light accents: broad colours on actual surfaces and housings,
# followed by a smaller number of native, authored optical pools.
def fixture(x,y,w,warm):
    rect(SCR,x-3,y-2,x+w+3,y+4,IRON)
    rect(SCR,x-1,y-1,x+w+1,y+3,BRONZE if warm else PATINA)
    rect(SCR,x+1,y,x+w-1,y+2,AMBER if warm else CYAN)
    rect(SCR,x+3,y,x+w-3,y+1,BULB if not warm else FROST)
    for x1 in (x-1,x+w):rect(SCR,x1,y-1,x1+1,y+4,BARE)
for l in [(61,208,18,True),(77,285,24,True),(153,288,20,True),(70,47,22,False),(115,43,26,False),(166,50,25,False),
          (688,153,23,False),(734,153,21,False),(707,214,21,True),(743,214,18,True),(674,298,18,True),
          (735,364,22,False),(532,229,10,True),(308,305,14,True),(477,341,16,True)]:
    fixture(*l)
# Rooms have distinct use, not a floor of interchangeable monitors.
def shelf_rack(x,y,w,n):
    rect(SCR,x,y,x+w,y+32,IRON)
    rect(SCR,x+2,y+3,x+w-2,y+30,DARK)
    for Y in (y+10,y+20,y+30):
        rect(SCR,x+2,Y,x+w-2,Y+2,BRONZE)
        for j in range(x+4,x+w-4,6):
            if R.random()<.35:continue
            h=R.randint(3,7);c=R.choice((PATINA,BARE,COPPER,BENCH,113))
            rect(SCR,j,Y-h,j+R.randrange(2,5),Y,c)
    rect(SCR,x,y,x+w,y+2,STEEL)
    labelmask(SCR,x+3,y+1,n,BULB)
def plantsill(x,y,w):
    rect(SCR,x-2,y-2,x+w+2,y+4,BARE)
    rect(SCR,x,y-3,x+w,y+2,BRONZE)
    rect(SCR,x+1,y-4,x+w-1,y-2,EARTH)
    for j in range(x+5,x+w-4,4):
        L=R.randint(4,12)
        line(SCR,[(j,y-4),(j-1,y-4-L)],MOSS)
        line(SCR,[(j,y-L),(j+3,y-L-2)],GREEN)
        line(SCR,[(j,y-L+3),(j-3,y-L)],MOSS_STONE)
# Maintenance lounge on the lower west deck, warm bench and cubbies.
rect(SCR,53,313,99,316,BENCH)
rect(SCR,55,315,96,319,BRONZE)
for j in (57,91):rect(SCR,j,317,j+3,330,IRON)
rect(SCR,60,310,94,313,113)
rect(SCR,69,306,73,311,COPPER)
rect(SCR,86,307,91,312,AQUA)
shelf_rack(157,292,36,'TEA')
plantsill(117,324,29)
# Insulated reading nook near the crossing, and planters at repeatable intervals.
plantsill(259,155,41)
plantsill(284,309,29)
plantsill(666,187,25)
plantsill(772,263,24)
plantsill(692,327,34)
shelf_rack(659,288,31,'LOG')
shelf_rack(769,355,27,'01')
# An occupied-but-quiet shoreline in the lower cistern. Stock Water remains
# stock; small surfaces above it can actually carry reflected light.
plantsill(308,367,31)
plantsill(528,329,34)
plantsill(474,344,29)
for x in range(310,381,11):
    if R.random()>.60:rect(SCR,x,386,x+4,387,PATINA)
for x in [109,156,209,257,408,457,512]:
    line(FX,[(x,386),(x+3,387),(x+11,388)],PATINA)
    rect(SCR,x+1,392,x+8,393,AQUA)
# Connecting pathfinding cues: repeating teardrop lamps, no novel route
# semantics. A small reflected line is used in each warm interior.
for x,y in [(228,114),(229,177),(229,256),(626,311),(626,233),(626,178)]:
    rect(SCR,x-1,y-2,x+2,y+5,IRON)
    rect(SCR,x,y,x+1,y+3,CYAN)
# Return to a calm base palette on over-bright warning stripes while keeping
# readable destination lamps. Preserve original geometry and real Water cells.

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
src={'format':'orbit0001-lastlight-authoring-v1','extent':[W*S,H*S],'spawn':routes['Crown Bridge']['native_points'][0],
     'routes':routes,'planes':rects,'materials':report}
# Native atmosphere regions: anchor pools and shafts to the same material fixtures.
def stage_light(id,kind,area,rgb,strength=0.93,alpha=0.88,count=1,plane=SCR,direction=(0,1)):
    return dict(id=id,plane=plane,kind=kind,region=[int(v*S) for v in area],seed=5200+len(id)*71,
                count=count,speed=0.0,strength=strength,direction=list(direction),colour=list(rgb)+[alpha],enabled=True)
src['atmosphere']={'version':1,'enabled':True,'paused':True,'seed':100122,'effects':[
    stage_light('orchard-skylight','light_shaft',(58,44,151,61),(.35,.90,.76),count=3,plane=SCR,direction=(-.32,1)),
    stage_light('orchard-reflection','light_pool',(73,54,125,50),(.36,.95,.81),count=2),
    stage_light('amber-bulkhead','light_pool',(42,200,58,57),(1.,.57,.26),alpha=.96),
    stage_light('maintenance-bench','light_pool',(51,282,143,48),(1.,.72,.42),count=2),
    stage_light('conservatory-gangway','light_pool',(253,140,76,20),(1.,.72,.47)),
    stage_light('bridge-waiting-pool','light_pool',(480,205,68,24),(1.,.69,.37)),
    stage_light('signal-room','light_pool',(675,150,113,41),(.41,.89,1.),count=2),
    stage_light('seed-archive','light_pool',(681,211,111,57),(.64,.95,.68),count=3),
    stage_light('east-book-cubbies','light_pool',(656,288,79,43),(1.,.68,.36)),
    stage_light('pumphouse','light_pool',(99,351,93,39),(.32,.87,.98)),
    stage_light('cistern-return','light_pool',(297,350,233,43),(.30,.76,.91),count=3),
    stage_light('planet-limb','light_pool',(384,144,129,217),(.19,.42,.85),strength=.54,alpha=.54,count=2,plane=BG)
]}

(O/'biosphere-source.json').write_text(json.dumps(src,separators=(',',':'))+'\n')
(O/'static-checks.json').write_text(json.dumps({'extent':src['extent'],'planes':report,'routes':routes,'method':'Exact nonoverlapping rectangle reconstruction; conservative air-only margin from route centre to nearest non-air cell.'},indent=2)+'\n')
v=mapview(names)
v.resize((W*S,H*S),0).save(O/'material-diagram.png')
for n,x,y in [('conservatory',13,14),('crown',301,70),('seed-bank',562,181),('floodline',279,282)]:
    v.crop((x,y,x+286,y+166)).resize((858,498),0).save(O/('diagram-'+n+'.png'))
for r in routes.values():
    draw=ImageDraw.Draw(v);pts=r['pts']
    for b,e in zip(pts,pts[1:]):
        L=hypot(e[0]-b[0],e[1]-b[1]); N=ceil(L/7)
        for i in range(0,N,2):
            draw.line([(round(b[0]+(e[0]-b[0])*j/N),round(b[1]+(e[1]-b[1])*j/N)) for j in [i,min(i+1,N)]],fill=tuple(r['color']),width=2)
    for x,y in pts:draw.ellipse((x-2,y-2,x+2,y+2),fill=tuple(r['color']),outline=(18,22,30))
for x,y,t,c in [(84,62,'CONSERVATORY / SPAWN',(255,212,128)),(188,158,'WEST SERVICE SHAFT',(119,240,218)),(393,187,'CROWN BRIDGE',(255,212,128)),(566,288,'EAST SERVICE SHAFT',(119,240,218)),(384,331,'FLOODLINE RETURN',(119,240,218)),(664,149,'EAST SIGNAL LAB',(255,212,128)),(319,407,'FLOODED / OPTIONAL',(157,215,246))]:label(v,x,y,t,c)
v.resize((W*S,H*S),0).save(O/'route-overlay.png')
print({n:len(q) for n,q in rects.items()},{n:r['minimum_dry_clearance_native_cells'] for n,r in routes.items()})
