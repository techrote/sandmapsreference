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
    light=(-.31*dx-.65*dy+.53*nz)
    coast=.36*sinp(dx*9+dy*15)+.18*sinp(dx*25-dy*15)+.1*sinp(dx*67+dy*44)+coarse
    planet=np.full((H,W),WATER,dtype=np.uint8)
    if moon:
        planet[coast>.1]=114;planet[coast<-.07]=SLATE
        planet[(light>.47)&(coast>.30)]=SNOW
    else:
        planet[(coast>.07)&(light>.12)]=ICE
        planet[(coast>.28)&(light>.18)]=FROST
        clouds=sinp(dx*14+dy*8+1.7*sinp(dx*8))+coarse
        planet[(clouds>.74)&(light>.34)&(coast>-.18)]=SNOW
        planet[(light<-0.06)]=SLATE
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
src={'format':'orbit0001-authoring-v1','extent':[W*S,H*S],'spawn':routes['Crown Bridge']['native_points'][0],
     'routes':routes,'planes':rects,'materials':report}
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
