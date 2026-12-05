#!/usr/bin/env python3
"""Human-traced ownership map for the reference PNG, for authoring only."""
from collections import OrderedDict
from pathlib import Path
from hashlib import sha256
import argparse, json
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
a=argparse.ArgumentParser();a.add_argument('reference',type=Path);a.add_argument('--out',type=Path,default=Path(__file__).parent);z=a.parse_args()
S=Image.open(z.reference).convert('RGB'); assert S.size==(1672,941)
def box(x,y,X,Y):return [[x,y],[X,y],[X,Y],[x,Y]]
regions=OrderedDict([
('Background',{'tint':[103,175,251],'role':'Far sky, planet, moon. No collision.', 'regions':{
  'Main planet':[[478,448],[497,378],[556,311],[625,275],[710,270],[800,301],[861,361],[899,449],[900,531],[868,611],[811,670],[727,694],[643,671],[571,628],[510,554]],
  'Moon':[[946,262],[961,246],[979,249],[992,263],[982,286],[964,291],[949,280]],
  'Open star field':[[657,41],[856,21],[1055,31],[1204,77],[1302,161],[1274,226],[1048,221],[1003,326],[1007,396],[911,414],[858,316],[735,272],[627,264],[508,293],[468,228]]
}}),
('Effects',{'tint':[215,148,251],'role':'Silhouette behind the decks: broken rings and distant bays.', 'regions':{
  'High ring':[[467,289],[485,174],[579,72],[711,1],[1129,0],[1192,57],[1254,139],[1287,219],[1265,249],[1194,218],[1178,162],[1114,83],[1031,38],[890,30],[789,48],[672,106],[564,207],[539,301]],
  'Inner ring':[[718,147],[798,118],[895,113],[974,153],[1050,204],[1144,275],[1153,351],[1128,338],[1095,281],[967,208],[899,166],[808,153],[752,194]],
  'Broken lower ring':[[650,457],[712,496],[751,506],[785,549],[756,596],[919,625],[1018,566],[1059,514],[1112,491],[1144,430],[1171,459],[1149,547],[1087,619],[1008,678],[918,708],[797,685],[710,656],[646,592],[593,549]],
  'Deep room backing west':box(22,261,305,648),
  'Deep room backing east':box(1379,261,1642,886)
}}),
('Scripted',{'tint':[120,242,165],'role':'Near scenic skin: glazing, biota, props, signs and rails.', 'regions':{
  'Conservatory glass and canopy':[[78,215],[76,120],[113,72],[150,50],[401,54],[449,77],[477,115],[466,207],[384,216]],
  'Moss crown and root curtains':[[223,0],[377,5],[488,0],[669,8],[828,3],[848,24],[758,33],[755,105],[709,131],[665,80],[645,51],[537,57],[533,152],[492,165],[459,80],[393,58],[299,77],[276,132],[245,101]],
  'B-3 door markings and amber hardware':box(67,395,298,510),
  'C-7 bulkhead':box(1410,105,1534,228),
  'Bridge rails and cable loops':box(631,418,1033,489),
  'East green incubators':box(1380,431,1570,519),
  'East lower seed pods':box(1399,793,1590,885),
  'Service ladders':box(1233,389,1271,533)
}}),
('Play',{'tint':[255,208,115],'role':'Collision envelope plus the live water in the closed tank.', 'regions':{
  'Left deck structure':[[0,226],[315,229],[358,206],[636,203],[638,218],[369,224],[309,258],[0,267]],
  'West middle floor':box(0,351,386,378),
  'West lock deck':box(12,508,456,539),
  'Main crossing':[[485,446],[1019,444],[1063,431],[1114,385],[1130,375],[1340,373],[1349,395],[1143,400],[1084,458],[1045,478],[544,472],[485,492]],
  'East stage decks':box(1109,519,1660,556),
  'East return landing':[[859,701],[960,652],[1274,651],[1595,658],[1606,681],[945,676],[876,716]],
  'Flood-water polygon':[[186,755],[574,755],[593,777],[740,775],[758,754],[1101,764],[1078,819],[1027,866],[987,880],[891,925],[604,928],[523,861],[208,861]],
  'Dry cistern arch':[[572,775],[576,735],[604,711],[749,712],[771,732],[776,780],[738,779],[735,755],[619,757],[615,780]]
}})])
z.out.mkdir(parents=True,exist_ok=True)
(z.out/'reference-depth.json').write_text(json.dumps({
   'source_path':'artwork/spacecraft_orbital_structures/batch1/broken_orbital_biosphere-orbital_ring_station-cosmic_decay.png',
   'decoded_rgb_sha256':sha256(S.tobytes()).hexdigest(),'image_px':[1672,941],
   'method':'Manual conceptual ownership polygons, may overlap and do not infer hidden pixels; not runtime assets or automatic segmentation.',
   'planes':regions},indent=2)+'\n')
canvas=Image.new('RGB',(1600,1028),(12,17,27)); D=ImageDraw.Draw(canvas)
font=lambda n:ImageFont.truetype('DejaVuSans.ttf',n)
D.text((22,14),'ORBIT-0001  /  reference depth study',font=font(28),fill=(239,246,252))
D.text((24,51),'Hand-traced feature ownership. Same source image in each panel; highlights are guides, not runtime art.',font=font(15),fill=(158,180,201))
for i,(name,info) in enumerate(regions.items()):
 ox=22+790*(i%2);oy=84+462*(i//2)
 width=766;height=431
 faint=ImageEnhance.Brightness(S).enhance(.31)
 mask=Image.new('L',S.size); M=ImageDraw.Draw(mask)
 for r in info['regions'].values():M.polygon(r,fill=255)
 stack=Image.composite(S,faint,mask)
 DD=ImageDraw.Draw(stack)
 for r in info['regions'].values():
    DD.line(r+[r[0]],fill=tuple(info['tint']),width=3,joint='curve')
 panel=stack.resize((width,height),Image.Resampling.LANCZOS)
 D.text((ox,oy),name.upper(),font=font(18),fill=tuple(info['tint']))
 D.text((ox+126,oy+2),info['role'],font=font(14),fill=(217,230,243))
 canvas.paste(panel,(ox,oy+26))
canvas.save(z.out/'reference-depth-study.jpg',quality=91,subsampling=0,optimize=True)
