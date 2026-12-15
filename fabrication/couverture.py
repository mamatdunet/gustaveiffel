# couverture du secteur par mission : part de la zone couverte, nombre de cliches, echelle
import json,collections
from shapely.geometry import shape,LineString
from shapely.ops import unary_union
zone=LineString([(669649.2,6860064.2),(670110.3,6860255.2)]).buffer(500)
ds={f['properties']['dataset_identifier']:f['properties'] for f in json.load(open('datasets.json'))['features']}
im=json.load(open('images.json')); G=collections.defaultdict(list)
for f in im: G[f['properties']['dataset_identifier']].append(f)
R=[]
for k,fs in G.items():
    p=ds.get(k,{}); 
    if p.get('oblique'): continue
    gs=[shape(f['geometry']).buffer(0) for f in fs]; gs=[g for g in gs if g.intersects(zone)]
    if not gs: continue
    cov=unary_union(gs).intersection(zone).area/zone.area
    R.append((p.get('dataset_idta','?'),k,len(gs),round(cov,2),sorted(set(f['properties']['date_cliche'][:10] for f in fs))[:2]))
for r in sorted(R): print(*r)
