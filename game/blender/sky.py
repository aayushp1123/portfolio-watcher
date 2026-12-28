import json,math,glob
M=json.load(open('game3d/map.json'))
ll=lambda lon,lat:((lon-M['lon'])*M['kx'],(M['lat']-lat)*M['ky'])
cx,cz=ll(-75.168,39.954);tall=[];B=[]
for f in glob.glob('game3d/b/*.json'):
    for k,l in json.load(open(f)).items():
        tx,ty=map(int,k.split('_'))
        for a in l:
            px=pz=0;pts=[]
            for i in range(1,len(a),2):
                px+=a[i];pz+=a[i+1];pts.append((tx*2000+px/10,ty*2000+pz/10))
            x=sum(p[0] for p in pts)/len(pts);z=sum(p[1] for p in pts)/len(pts);B.append((x,z,pts,a[0]/10))
            if a[0]>=600 and math.hypot(x-cx,z-cz)<2200: tall.append([a[0]/10]+[round(v) for p in pts for v in p])
json.dump(tall,open('game3d/skyline.json','w'),separators=(',',':'))
print(len(tall),max(t[0] for t in tall))
m=ll(-75.1810,39.9656);c=ll(-75.1636,39.9526);d=math.atan2(c[1]-m[1],c[0]-m[0]);u=(math.cos(d),math.sin(d))
roads=[r[2:] for r in M['roads']]
def rd(x,z):
    return min(math.hypot(p[i]-x,p[i+1]-z) for p in roads for i in range(0,len(p),2) if abs(p[i]-x)<150 and abs(p[i+1]-z)<150)
for s in range(60,260,10):
    x,z=m[0]+u[0]*s,m[1]+u[1]*s
    nb=sum(1 for b in B if math.hypot(b[0]-x,b[1]-z)<30)
    print(s,round(x),round(z),'road',round(rd(x,z)),'bld',nb)
print('angle',d,'museum',m)
