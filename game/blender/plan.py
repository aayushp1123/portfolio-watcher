# works out the ground plan of the two big blocks from the real outlines and streets; both Blender and the game read the result
import json,math
from shapely.geometry import Polygon,LineString,MultiPolygon
from shapely.ops import unary_union
T=2000;big={}
for tx in(4,5):
  for tz in(9,10):
    d=json.load(open(f'../src/b/{tx//4}_{tz//4}.json'))
    for q in d.get(f'{tx}_{tz}',[]):
        px=pz=0;p=[]
        for i in range(1,len(q),2): px+=q[i];pz+=q[i+1];p.append((tx*T+px/10,tz*T+pz/10))
        P=Polygon(p)
        if P.area>4000 and any(abs(P.area-a)<9 for a in(69194,8455,13564)): big[round(P.area/1000)]=P.buffer(0)
road=lambda pts,w:LineString(pts).buffer(w,cap_style=2)
s12=road([(10345,20204),(10338,20245),(10303,20449),(10284,20561),(10276,20608)],8.6);s13=road([(10131,20653),(10150,20540),(10169,20427),(10203,20224),(10209,20190)],8.6);race=road([(10015,20194),(10027,20196),(10203,20224),(10271,20234),(10338,20245),(10471,20266)],8.8);arch=road([(9980,20397),(9992,20399),(10169,20427),(10303,20449),(10438,20471),(10470,20476)],8.8);fil=road([(10040,20520),(10061,20525),(10150,20540),(10284,20561),(10419,20581),(10440,20584)],7.6);s11=road([(10471,20266),(10448,20405),(10438,20471),(10428,20527),(10419,20581)],8.4)
hall=unary_union([big[69],big[8]]).buffer(.3).buffer(-.3);shed=big[14]
polys=lambda g:[[[round(x,2),round(z,2)] for x,z in p.exterior.simplify(.35).coords[:-1]] for p in(g.geoms if isinstance(g,MultiPolygon) else[g]) if p.area>60]
cut=unary_union([s12,s13,race,arch,fil,s11]);out=dict(origin=[10240,20340],hall_low=polys(hall.difference(cut)),hall_up=polys(hall.difference(unary_union([race.intersection(Polygon([(9900,20100),(10600,20100),(10600,20290),(9900,20290)]))]).buffer(-3))),shed_up=polys(shed),shed_low=polys(shed.difference(cut)))
# market floor frame: O is the north-west corner, u runs east along Arch, v south along 12th
O=(10308.2,20461.6);u=(80.7,13.0);L=math.hypot(*u);u=(u[0]/L,u[1]/L);v=(-u[1],u[0]);W,D=79.5,90.5
stalls=[];cols=[8.5+i*8.95 for i in range(8)];rows=[(9.6,18.6),(31.2,40.2),(52.6,61.6),(73.6,82.6)]
i=0
for a,cu in enumerate(cols):
    for b,rr in enumerate(rows):
        for cv in rr:
            if a in(3,4) and b in(1,2): continue
            stalls.append([round(cu,2),cv-.3,(a*3+b*5+(i%2)*2+(a*b)%3)%7,i]);i+=1
out['market']=dict(O=O,u=u,v=v,W=W,D=D,H=5.2,doors=[['w',14.0],['w',45.7],['w',77.0],['n',25],['n',57],['s',20],['s',40],['s',62],['e',45.7]],stalls=stalls,court=[30.6,28,48.4,66])
json.dump(out,open('../src/bigplaces.json','w'));print({k:len(v) for k,v in out.items()},[round(Polygon(p).area) for p in out['hall_low']],[round(Polygon(p).area) for p in out['shed_low']],shed.contains(Polygon([(O[0]+u[0]*a+v[0]*b,O[1]+u[1]*a+v[1]*b) for a,b in((0,0),(W,0),(W,D),(0,D))])),fil.distance(Polygon([(O[0]+u[0]*a+v[0]*b,O[1]+u[1]*a+v[1]*b) for a,b in((0,0),(W,0),(W,D),(0,D))])))
