#!/usr/bin/env python3
"""Author one fixed four-plane fossil observatory; emit exact native material rectangles."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from math import sin,cos,pi,hypot,ceil
from PIL import Image,ImageDraw,ImageFont
import numpy as np
import argparse,json,random

BASE=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('catalogue', type=Path, help='Pinned CyberSand materials/catalogue/catalogue.json')
parser.add_argument('--out', type=Path, default=BASE)
args=parser.parse_args(); O=args.out; O.mkdir(parents=True,exist_ok=True)
R=random.Random(60007)
W,H,S=832,480,2
cols={m['id']:tuple(m['rgba'][:3]) for m in json.loads(args.catalogue.read_text())['native']['materials'] if m['valid']}
cap={c['id']:c for c in json.loads(args.catalogue.read_text())['native']['capabilities']}
names=['background','effects','scripted','play']
im={p:Image.new('L',(W,H)) for p in names}
d={p:ImageDraw.Draw(v) for p,v in im.items()}
P,SCR,FX,BG='play','scripted','effects','background'
SLATE,DEEP,VOID,ROCK,SEA=49,129,101,100,63
STEEL,CONCRETE,SHADOW,GRATE,ALU,IRON=62,58,130,66,114,50
CYAN,MAGENTA,AMBER,WHITE,GOLD=77,78,79,80,76

def rect(p,x,y,x2,y2,m):
    a,b,c,e=map(int,(x,y,x2,y2))
    if c<=a or e<=b:return
    d[p].rectangle((a,b,c-1,e-1),fill=m)
def polygon(p,points,m):d[p].polygon([(round(x),round(y)) for x,y in points],fill=m)
def line(p,pts,m,width=1):d[p].line([(round(x),round(y)) for x,y in pts],fill=m,width=width,joint='curve')
def oval(p,bb,m):d[p].ellipse(tuple(map(int,bb)),fill=m)
def label(p,x,y,t,m,size=10):
    mask=Image.new('1',(W,H));ImageDraw.Draw(mask).text((x,y),t,fill=1,font=ImageFont.load_default(size=size));im[p].paste(m,mask=mask)
def scatter(p,box,n,m,wide=5):
    x,y,X,Y=box
    for _ in range(n):
        a=R.randrange(x,X);b=R.randrange(y,Y);rect(p,a,b,min(X,a+R.randint(1,wide)),b+R.choice((1,1,2)),m)

# Physical geometry: sober roof, two separate station shells, floor decks,
# an uninterrupted dry air route and a sealed sedimentary basin.
roof=[(2,3),(830,3),(830,99),(806,84),(769,63),(732,49),(692,54),(656,39),(611,45),(578,36),(539,53),(511,35),(473,58),(449,44),(420,66),(400,42),(366,65),(331,42),(294,58),(270,43),(241,59),(211,45),(177,58),(145,40),(111,50),(72,38),(2,46)]
floor=[(2,342),(31,356),(63,382),(111,427),(157,439),(192,437),(237,455),(275,447),(310,456),(351,444),(381,452),(420,448),(450,460),(489,456),(523,461),(560,443),(600,439),(638,426),(680,419),(725,403),(764,393),(802,375),(830,350),(830,478),(2,478)]
polygon(P,roof,ROCK);polygon(P,floor,ROCK)
rect(P,2,32,17,463,ROCK);rect(P,815,58,830,467,ROCK)
shell_l=[(15,60),(139,60),(139,72),(173,72),(173,84),(201,84),(201,156),(15,156)]
shell_r=[(681,91),(705,81),(815,81),(815,157),(681,157)]
polygon(P,shell_l,CONCRETE);rect(P,25,94,197,149,0)
polygon(P,shell_r,CONCRETE);rect(P,687,99,813,152,0)
rect(P,195,107,204,144,0);rect(P,679,107,692,145,0)
rect(P,16,147,24,356,CONCRETE);rect(P,809,148,815,354,CONCRETE)
def deck(x,X,y,h=9,kind=STEEL):
    rect(P,x,y,X,y+h,kind);rect(P,x,y,X,y+2,ALU);rect(P,x,y+h-2,X,y+h,SHADOW)
    for x0 in range(x+5,X-4,12):rect(P,x0,y+3,x0+3,y+4,GRATE)
def rail(x,X,y,mat=AMBER):
    # Behind play: strong wayfinding, not a colliding railing.
    rect(SCR,x,y-7,X,y-6,mat);rect(SCR,x,y-4,X,y-3,GOLD)
    for x0 in range(x+2,X,12):rect(SCR,x0,y-7,x0+1,y,mat)
def truss(x,X,y,span=18):
    rect(SCR,x,y,X,y+3,GRATE);rect(SCR,x,y+11,X,y+13,IRON)
    for a in range(x,X-3,span):
        b=min(X,a+span);line(SCR,[(a,y+2),(b,y+11),(b,y+2),(a,y+11)],GRATE)
def walkway(x,X,y,h=9,kind=STEEL):
    deck(x,X,y,h,kind);rail(x,X,y);truss(x,X,y+h)
for x,X,y,h,k in [
  (18,204,152,11,STEEL),(248,620,162,9,STEEL),(661,815,152,11,STEEL),
  (20,202,231,10,CONCRETE),(248,346,229,8,STEEL),
  (19,202,307,11,CONCRETE),(250,610,320,10,STEEL),(676,813,306,10,CONCRETE),
  (27,206,369,11,CONCRETE),(248,330,379,9,STEEL),(632,813,371,10,STEEL),
  (66,201,420,9,CONCRETE),(248,348,437,10,CONCRETE),
  (667,792,418,9,CONCRETE),(689,812,221,10,CONCRETE)]:
    walkway(x,X,y,h,k)
# Watertight basin side joins and bottom. Neither flight route swims.
polygon(P,[(315,387),(344,387),(345,431),(373,448),(351,459),(329,440)],ROCK)
polygon(P,[(592,388),(625,388),(619,437),(604,450),(575,457),(584,430)],ROCK)
polygon(P,[(340,438),(372,443),(405,448),(445,456),(485,454),(522,458),(560,445),(612,431),(609,473),(340,473)],ROCK)
polygon(P,[(344,389),(594,389),(595,436),(561,445),(522,458),(485,454),(445,456),(405,448),(371,443),(345,432)],3)
# Horizontal bridge beacons; physical trim is flush and cannot narrow corridors.
for a,b,y in [(17,203,152),(248,620,162),(661,812,152),(250,610,320)]:
    for x in range(a+9,b-12,44):rect(P,x,y+1,x+12,y+2,AMBER)
play_blockout=im[P].copy()

# Far plane: broken strata silhouettes, shared blue skylight, room recesses.
rect(BG,2,3,830,478,DEEP)
for i in range(3):
    knots=[]
    for x in range(2,831,11):
        y=108+48*i+31*sin(x*.022+i)+24*sin(x*.006+1.9*i)+R.randrange(-13,14)
        knots.append((x,y))
    polygon(BG,knots+[(830,477),(2,477)],(SLATE,SEA,DEEP)[i])
for i in range(56):
    x=R.randint(8,819);y=R.randint(34,433);w=R.randint(4,19);h=R.randint(5,32)
    polygon(BG,[(x,y+h),(x-w,y+h-3),(x-w*.8,y+2),(x+1,y-h),(x+w,y+h)],R.choice((DEEP,SLATE,50,SEA)))
for k in range(5):
    x=283+k*22
    polygon(BG,[(x-18,24),(x+13,24),(x+60,149),(x+39,193),(x+14,190)],(55,128,63,55,63)[k])
scatter(BG,(23,40,809,447),450,1)
# Room volumes behind play, intentionally no false doors between planes.
left_rooms=[(25,95,201,144),(25,163,203,225),(25,244,203,301),(27,319,203,361),(51,382,201,416)]
right_rooms=[(688,102,810,145),(695,164,809,218),(681,234,810,301),(677,319,811,366),(673,381,805,413)]
for idx,(x,y,X,Y) in enumerate(left_rooms+right_rooms):
    rect(FX,x,y,X,Y,72);rect(FX,x+3,y+4,X-3,Y-5,DEEP)
    rect(FX,x+4,y+5,X-4,y+8,SLATE)
    for j in range(x+8,X-7,24):rect(FX,j,y+8,j+2,Y-3,50)
    for j in range(y+14,Y-1,9):rect(FX,x+4,j,X-4,j+1,72)
    scatter(FX,(x+7,y+9,X-7,Y-4),13,SLATE)
    rect(SCR,x+12,y+4,x+36,y+6,AMBER if idx in (0,2,3,8,9) else CYAN)

# Fossil: articulated vertebrae, open rib cage, skull with apertures and jaw.
# Each recess is cleared only on this plane. Flesh, collision and tint are not inferred from Techn-0006 RGB.
sp=[(246,155),(267,144),(289,134),(314,124),(340,118),(367,117),(393,119),(420,115),(447,105),(473,97),(501,87),(524,75),(551,68),(577,61),(597,59)]
for i,(x,y) in enumerate(sp):
    r=7+i*.35
    polygon(SCR,[(x-11,y+7),(x-13,y-6),(x-3,y-r-5),(x+9,y-r),(x+14,y+3),(x+7,y+12)],40)
    polygon(SCR,[(x-12,y-4),(x-2,y-r-4),(x+8,y-r),(x+7,y-4),(x-4,y+1)],38)
    line(SCR,[(x-7,y+6),(x+1,y+8),(x+9,y+4)],87,2)
for i in range(7,-1,-1):
    x,y=sp[2+i];dip=58+15*sin(i*.45+.65)
    a=[(x-4,y+6),(x+9,y+21),(x+17,y+37),(x+20,y+52),(x+16,y+dip),(x+4,y+dip+31),(x-9,y+dip+47)]
    line(SCR,a,40,13-i//3);line(SCR,[(xx-2,yy-1) for xx,yy in a[:-1]],38,6-i//4)
    for j in (2,4,5):
        xx,yy=a[j];rect(SCR,xx-3,yy,xx+6,yy+2,87)
    line(FX,[(xx+4,yy+5) for xx,yy in a[2:]],78,5)
skull=[(537,85),(552,67),(575,56),(609,49),(641,36),(669,32),(690,39),(703,51),(696,66),(670,80),(648,94),(621,106),(589,112),(560,106),(544,98)]
polygon(SCR,[(x+2,y+4) for x,y in skull],40);polygon(SCR,skull,38)
polygon(SCR,[(542,87),(562,88),(584,96),(607,94),(624,86),(650,75),(679,62),(700,51),(696,67),(671,82),(645,96),(616,110),(584,112),(552,104)],87)
polygon(SCR,[(554,82),(564,70),(580,64),(592,65),(597,76),(585,89),(571,93),(560,90)],0)
polygon(SCR,[(599,66),(615,54),(632,52),(642,54),(646,63),(638,73),(620,80),(607,79)],0)
polygon(SCR,[(659,48),(668,41),(683,43),(689,48),(680,54),(667,56)],0)
line(SCR,[(546,108),(569,121),(599,123),(623,112),(655,92),(685,79)],40,7)
line(SCR,[(547,107),(570,119),(602,120),(628,108),(654,90),(684,77)],38,3)
for i in range(12):
    x=567+i*9;y=106-int(max(0,i-3)*3)
    polygon(SCR,[(x,y),(x+5,y-2),(x+2,y+8+(i%3))],106)
for xx,yy in [(606,53),(625,48),(653,40),(676,38),(692,50),(558,75),(547,86)]:line(SCR,[(xx-4,yy+2),(xx,yy),(xx+8,yy)],99,2)
for xx,yy in [(636,42),(653,59),(674,45),(602,85),(572,95),(638,91),(684,64)]:line(SCR,[(xx,yy),(xx+3,yy+4),(xx+5,yy+8)],40,1)
# Drowned bones behind real water; fine arcs are visible above the seam.
for i in range(5):
    x=396+i*18;y=446-i*6
    line(SCR,[(x-25,y),(x-21,y-20),(x-10,y-41),(x+7,y-63),(x+17,y-76)],55,7)
    line(SCR,[(x-26,y-1),(x-23,y-19),(x-12,y-41),(x+5,y-63),(x+14,y-74)],96,3)

# Effects plane: restrained cyan lift illumination, mineral glow and reflection.
for k in range(7):
    x=293+k*17;y=236+int(14*sin(k))
    polygon(FX,[(x-8,y+29),(x-5,y+8),(x,y-9-k%3*5),(x+8,y+9),(x+10,y+25)],65)
    line(FX,[(x-5,y+21),(x,y+2),(x+2,y-6)],MAGENTA,2)
    for j in range(3):rect(FX,x+j*5-8,y+12+j*4,x+j*5-5,y+13+j*4,MAGENTA)
for k in range(8):
    x=551+k*13;y=350-int(18*sin(k*.5))
    polygon(FX,[(x-7,y+38),(x-4,y+13),(x,y-5+k%2*8),(x+6,y+15),(x+9,y+36)],49)
    line(FX,[(x-3,y+26),(x,y+8),(x+1,y)],MAGENTA,2)
for k in range(33):
    x=348+k*7;dy=R.randrange(2,36);rect(FX,x,386-dy,x+R.randrange(2,9),387-dy,R.choice((55,63,128,CYAN)))
rect(FX,347,386,591,388,55)
for x in range(350,589,24):rect(FX,x,386,x+8,387,CYAN)
# Twin glass lift towers; centre of each shaft stays empty on Play.
for x,y,Y in [(219,87,418),(650,116,381)]:
    rect(SCR,x-13,y,x+13,Y,72)
    for x2 in (x-13,x+11):rect(SCR,x2,y,x2+2,Y,114)
    for y2 in range(y+7,Y,14):
        rect(SCR,x-10,y2,x-8,y2+5,ALU);rect(SCR,x+8,y2,x+10,y2+5,ALU)
    rect(SCR,x-10,y+1,x-8,Y-1,63);rect(SCR,x+8,y+1,x+10,Y-1,63)
    for y2 in range(y+11,Y-9,51):
        rect(SCR,x-7,y2,x+7,y2+4,SLATE);rect(SCR,x-5,y2+1,x+5,y2+2,CYAN)
    for a,b in ((x-18,x-15),(x+15,x+18)):rect(FX,a,y,b,Y,55)
# Bridge lattice is in front of the scripted fossil only at deliberate crossings.
rail(248,620,162);truss(248,620,171)
rail(250,610,320);truss(250,610,330)
for x in (353,476,585):
    rect(SCR,x,173,x+5,318,IRON)
    for y in range(185,316,12):line(SCR,[(x-3,y),(x+7,y+8),(x-3,y+8)],GRATE)
# Suspended crane, gantry striping, clear gravity silhouette.
rect(SCR,527,178,641,194,IRON);rect(SCR,530,180,637,193,AMBER)
for x in range(533,634,11):line(SCR,[(x,181),(x+7,191)],SHADOW,2)
rect(SCR,569,192,572,241,GRATE);rect(SCR,594,192,597,241,GRATE)
rect(SCR,565,240,601,257,AMBER);rect(SCR,568,242,598,254,IRON)
for x in range(570,597,7):line(SCR,[(x,244),(x+4,252)],GOLD)
# Room vignettes and legible landmarks.
def console(x,y,w=18,m=CYAN):
    rect(SCR,x,y,x+w,y+12,IRON);rect(SCR,x+2,y+2,x+w-2,y+8,55)
    rect(SCR,x+4,y+3,x+w-4,y+4,m);rect(SCR,x+4,y+6,x+10,y+7,96)
    rect(SCR,x+1,y+10,x+w-1,y+11,GRATE);rect(SCR,x+3,y+12,x+5,y+16,IRON)
def tank(x,y,w=22,h=37,liquid=71):
    rect(FX,x-3,y-3,x+w+3,y+h+3,63)
    rect(SCR,x,y,x+w,y+h,71);rect(SCR,x+2,y+3,x+w-2,y+h-3,liquid)
    rect(SCR,x,y,x+w,y+2,ALU);rect(SCR,x,y+h-2,x+w,y+h,ALU)
    rect(SCR,x+3,y+4,x+4,y+h-4,CYAN)
    for i in range(6):
        a=x+w*.5+3*sin(i*1.4);b=y+8+i*4;rect(SCR,a,b,a+4,b+1,CYAN)
for x in (34,70,105,150):console(x,128,23)
for x,y,w,h in [(38,183,25,42),(70,180,24,45),(105,191,17,34),(145,195,24,30),(708,110,22,34),(741,106,26,38),(775,110,23,33)]:
    tank(x,y,w,h,54 if x>700 else 72)
# In the second art pass the east wing becomes a distinct destination: living
# leaves, warm inspection lamps, a dedicated greenhouse sign, not repeated labs.
for j in range(18):
    gx=711+j*5;gy=141;h=4+(j*11)%21
    if j%5==0:continue
    line(SCR,[(gx,gy),(gx+(-1)**j*2,gy-h*.65),(gx+(-1)**j*4,gy-h)],123)
    for k in range(2):
        u=gy-(k+1)*h/3
        line(SCR,[(gx-2,u+2),(gx+1,u+1),(gx+4,u-2)],127)
for gx in (702,735,771,801):
    rect(SCR,gx,99,gx+10,101,80)
    rect(FX,gx-6,103,gx+17,107,54)
# Small braces, pipework and thawed reflections add readable scale.
for xx,yy,xx2 in [(31,115,181),(41,361,176),(705,193,805),(686,355,807)]:
    line(FX,[(xx,yy),(xx+4,yy+4),(xx2-8,yy+4),(xx2,yy)],68,2)
    for dx in range(xx+10,xx2-8,19):rect(FX,dx,yy+2,dx+2,yy+6,117)
for x,y in [(34,280),(69,279),(155,285),(47,342),(143,343),(117,395),(168,397),(697,190),(725,187),(771,195),(687,278),(711,280),(779,279),(691,342),(760,346),(696,397)]:
    console(x,y,20,AMBER if y>330 else CYAN)
for x,y in [(124,207),(173,140),(178,289),(269,215),(348,303),(525,309),(607,313),(719,290),(776,353),(281,366),(285,423)]:
    rect(SCR,x,y,x+13,y+8,117);rect(SCR,x+1,y+1,x+12,y+2,AMBER);rect(SCR,x+5,y+4,x+8,y+6,ALU)
# Bright berth and oxygen lines indicate recoverable dry rest points.
for x,y,name in [(32,104,'ORBITAL PALEOBIOLOGY  /  UNIT 07'),(30,168,'01  SPECIMEN LAB'),(33,254,'02  TRANSFER'),(35,326,'03  PUMP ACCESS'),(710,92,'04  GREENHOUSE'),(699,170,'05  SYSTEMS'),(693,242,'06  MAINTENANCE'),(690,327,'07  RESERVOIR')]:
    label(SCR,x,y,name,96,8)
for x,y in [(228,128),(645,126),(227,297),(644,297),(722,126)]:
    line(SCR,[(x-4,y),(x,y-4),(x+4,y)],CYAN,1)
# Roof aerials and bottom strata relief use decoration, not flying hazards.
for x,y,h in [(31,58,31),(77,59,26),(121,60,32),(179,82,22),(744,79,21),(792,79,28)]:
    line(SCR,[(x,y),(x,y-h)],ALU,2);rect(SCR,x-2,y-h,x+3,y-h+3,MAGENTA);rect(SCR,x-7,y-7,x+7,y-5,GRATE)
for i in range(94):
    x=R.randrange(19,811);y=R.randrange(6,43);w=R.randrange(2,9);h=R.randrange(3,35)
    polygon(BG,[(x-w,y),(x+w,y),(x+3,y+h),(x,y+h+4)],R.choice((VOID,ROCK,SLATE)))
# Add a cool textured cave wall around the free air around the exhibit.
# Narrow facets instead of random foreground debris keep the pilot silhouette readable.
rng_before_facets=R.getstate()
for i in range(140):
    x=R.randrange(245,646);y=R.choice((R.randrange(61,113),R.randrange(194,315),R.randrange(343,391)))
    c=R.choice((50,72,SEA,SLATE))
    line(BG,[(x,y),(x+3,y+4),(x+2,y+R.randrange(7,19))],c,R.choice((1,1,2)))
R.setstate(rng_before_facets)
# Only layer-relevant physical material strata treatment. Preserve border and basin.
pix=np.array(im[P]);stone=pix==ROCK
for i in range(870):
    x=R.randrange(3,W-5);y=R.choice((R.randrange(4,76),R.randrange(415,478)));m=R.choice((VOID,SHADOW,IRON,SLATE))
    for yy in range(y,min(H-2,y+R.randint(1,3))):
        for xx in range(x,min(W-2,x+R.randint(1,6))):
            if stone[yy,xx]:pix[yy,xx]=m
im[P]=Image.fromarray(pix)
# Cyan ports and amber arrows unambiguously mark intersections.
for x,y in [(224,127),(643,129),(223,293),(644,296),(377,299),(521,299),(735,126)]:
    line(SCR,[(x-4,y),(x+4,y)],CYAN)
    line(SCR,[(x+1,y-2),(x+4,y),(x+1,y+2)],CYAN)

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

routes={
 'Upper Research Traverse': {'color':[255,212,116],'pts':[(63,123),(175,124),(224,123),(303,130),(474,131),(585,131),(647,125),(749,126)]},
 'Lower Winch Loop': {'color':[123,251,232],'pts':[(63,123),(224,123),(222,206),(224,284),(281,296),(465,296),(556,296),(645,294),(646,216),(646,128),(749,126)]},
 'Dry Reservoir Lookout': {'color':[199,170,255],'pts':[(281,296),(226,288),(226,347),(298,352)]},
}
spawn=[2*x for x in routes['Upper Research Traverse']['pts'][0]]
arr={n:np.array(im[n]) for n in names}
for a in arr.values(): a[0,:]=0;a[-1,:]=0;a[:,0]=0;a[:,-1]=0
mask=arr[P]>0 # conservative: even water is forbidden for the claimed dry routes.
rs=7 # 14 native-cell Chebyshev radius, deliberately larger than bounded centreline animations.
def verify_path(points):
    minimum=200
    for (x1,y1),(x2,y2) in zip(points,points[1:]):
        k=max(1,ceil(hypot(x2-x1,y2-y1)))
        for j in range(k+1):
            x=round(x1+(x2-x1)*j/k);y=round(y1+(y2-y1)*j/k)
            assert rs<x<W-rs and rs<y<H-rs and not mask[y-rs:y+rs+1,x-rs:x+rs+1].any(),(x,y)
            area=mask[max(0,y-26):min(H,y+27),max(0,x-26):min(W,x+27)]
            if area.any():
                yy,xx=np.where(area);minimum=min(minimum,int(np.min(np.maximum(abs(xx+max(0,x-26)-x),abs(yy+max(0,y-26)-y))))*S)
    return minimum
for r in routes.values():r['clearance_min_chebyshev_cells']=verify_path(r['pts']);r['native_points']=[[x*S,y*S] for x,y in r.pop('pts')]
rects={n:rectangles(a) for n,a in arr.items()}
report={}
for n,a in arr.items():
    check=np.zeros_like(a)
    for x,y,w,h,m in rects[n]:
        assert x>0 and y>0 and x+w<W*S and y+h<H*S and m in cols,(n,x,y,w,h,m)
        data=check[y//S:(y+h)//S,x//S:(x+w)//S]
        assert not data.any()
        data[:]=m
    assert np.array_equal(a,check),(n,len(rects[n]))
    assert len(rects[n])<=32768
    report[n]={'rectangles':len(rects[n]),'nonempty_native_cells':int(np.count_nonzero(a))*S*S,
        'sha256_material_le16':sha256(np.repeat(np.repeat(a,S,axis=0),S,axis=1).astype('<u2').tobytes()).hexdigest(),
        'materials':dict(sorted(Counter(map(int,a[a>0])).items()))}

def preview(arrays):
    rgb=np.zeros((H,W,3),np.uint8);rgb[:]=[8,11,18]
    lut=np.array([cols.get(i,(8,11,18)) for i in range(256)],np.uint8)
    for i,(n,a) in enumerate(arrays):
        opacity={'background':.78,'effects':.66,'scripted':.97,'play':1.0}[n]
        use=a>0
        rgb[use]=(lut[a[use]]*opacity+rgb[use]*(1-opacity)).astype('uint8')
    return Image.fromarray(rgb)
preview(arr.items()).resize((W*S,H*S),0).save(O/'material-preview.png')
p=preview([('play',np.array(play_blockout))]);dp=ImageDraw.Draw(p)
for r in routes.values():dp.line([(x//S,y//S) for x,y in r['native_points']],fill=tuple(r['color']),width=2)
p.resize((W*S,H*S),0).save(O/'blockout-routes.png')
p=preview(arr.items());d0=ImageDraw.Draw(p)
for r in routes.values():
    pts=[(x//S,y//S) for x,y in r['native_points']]
    for a,b in zip(pts,pts[1:]):
        l=hypot(b[0]-a[0],b[1]-a[1]);n=ceil(l/8)
        for j in range(0,n,2):
            p0=j/n;p1=min(1,(j+1)/n)
            d0.line([(round(a[0]+(b[0]-a[0])*j),round(a[1]+(b[1]-a[1])*j)) for j in (p0,p1)],fill=tuple(r['color']),width=2)
    for x,y in pts:d0.ellipse((x-2,y-2,x+2,y+2),fill=tuple(r['color']),outline=(20,20,30))
foo=ImageFont.load_default(size=11)
d0.rectangle((319,9,545,67),fill=(11,16,25),outline=(93,102,130))
for j,(n,r) in enumerate(routes.items()):d0.text((328,16+j*15),n,fill=tuple(r['color']),font=foo)
for x,y,title,col in [(63,107,'SPAWN  /  WEST LAB',(255,212,116)),(177,173,'WEST LIFT',(123,251,232)),(630,194,'EAST LIFT',(123,251,232)),(705,116,'GREENHOUSE',(255,212,116)),(260,360,'DRY LOOKOUT',(199,170,255)),(407,408,'FLOODED  /  OPTIONAL',(199,170,255))]:
    box=d0.textbbox((x,y),title,font=foo)
    d0.rectangle((box[0]-3,box[1]-2,box[2]+3,box[3]+2),fill=(11,16,25),outline=(68,78,98))
    d0.text((x,y),title,fill=col,font=foo)
p.resize((W*S,H*S),0).save(O/'route-overlay.png')
data={'format':'techn0006-authoring-v1','extent':[W*S,H*S],'spawn':spawn,'routes':routes,'planes':rects,'materials':report}
(O/'observatory-source.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
(O/'static-checks.json').write_text(json.dumps({'plane_verification':report,'routes':routes,'verified_as':'Exact disjoint native rectangle cover and dry 30-cell square centreline clearance; not engine motion.'},indent=2)+'\n')
print('native rectangles', {n:len(v) for n,v in rects.items()},'route minima',{n:v['clearance_min_chebyshev_cells'] for n,v in routes.items()})
