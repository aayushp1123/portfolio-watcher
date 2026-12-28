import pyarrow.dataset as ds, pyarrow.compute as pc, pyarrow.fs as fs, json, collections, re
from shapely import wkb
from shapely.geometry import Point
from shapely.prepared import prep
exec(open('build.py').read().split("ints=")[0].split("lines=")[0])
s3=fs.S3FileSystem(anonymous=True,region='us-west-2')
W,S,E,N=-75.29,39.86,-74.95,40.14
f=(pc.field('bbox','xmin')<E)&(pc.field('bbox','xmax')>W)&(pc.field('bbox','ymin')<N)&(pc.field('bbox','ymax')>S)
d=ds.dataset('overturemaps-us-west-2/release/2026-12-16.0/theme=places/type=place/',filesystem=s3,format='parquet')
tb=d.to_table(filter=f,columns=['basic_category','taxonomy','confidence','geometry']);print(tb.num_rows,tb.schema.names)
# kinds used by the game, first match wins
K=[('school',r'school|college|university|education|preschool|day_care'),('worship',r'church|mosque|synagogue|temple|religious'),('hospital',r'hospital|medical_center|urgent_care'),('pharmacy',r'pharmacy|drugstore'),('gas',r'gas_station'),('auto',r'automotive|auto_|car_|tire'),('bank',r'bank|credit_union'),
('pizza',r'pizza'),('steak',r'sandwich|cheesesteak|deli'),('coffee',r'coffee|cafe|bakery|donut'),('bar',r'bar$|^bar|pub|brewery|liquor|beer|wine'),('food',r'restaurant|food'),('barber',r'barber|salon|beauty|nail|spa'),('grocery',r'grocery|convenience|supermarket|market'),('clothes',r'clothing|shoe|fashion|jewelry'),('phone',r'electronics|mobile|computer'),('flowers',r'florist|flower'),('smoke',r'tobacco|smoke|cannabis|vape'),('police',r'police'),('fire',r'fire_department|fire_station'),('library',r'library'),('museum',r'museum|theat|cinema|arts'),('gym',r'gym|fitness|martial'),('shop',r'store|shop|retail|laundr|dry_clean|bookstore')]
BASE=[k for k,_ in K]
NEW=[('laundry',r'laundr|dry_clean'),('books',r'book'),('hotel',r'hotel|motel|hostel|accommodation|apartment|condomin'),('hardware',r'hardware|home_improvement|lumber|building_supply|paint'),('market',r'supermarket|grocery_store'),('nails',r'nail')]
ORDER=BASE+[k for k,_ in NEW]
K=[(k,re.compile(r)) for k,r in NEW+K]
d=tb.to_pydict();out=collections.defaultdict(list);count=collections.Counter()
for bc,tx,conf,g in zip(d['basic_category'],d['taxonomy'],d['confidence'],d['geometry']):
    c=(tx or {}).get('primary') or bc
    if not c or (conf or 0)<.55: continue
    p=wkb.loads(g);x=(p.x-minx)*KX;y=(maxy-p.y)*KY
    if not zone.contains(Point(x,y)): continue
    for i,(k,r) in enumerate(K):
        if r.search(c):
            out[f'{int(x//1000)}_{int(y//1000)}']+=[round(x),round(y),ORDER.index(k)];count[k]+=1;break
json.dump(out,open('game3d/places.json','w'),separators=(',',':'))
print(ORDER);print(count,sum(count.values()))
