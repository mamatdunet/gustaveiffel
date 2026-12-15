# choix des cliches d'une mission : ceux dont l'emprise touche la zone elargie
import json,sys,os
from shapely.geometry import shape
W=os.environ.get('TRAVAIL','travail')
zone=shape(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zone.json')))['features'][0]['geometry']).buffer(float(os.environ.get('MARGE','300')))
im=json.load(open(W+'/images.json')); key,d=sys.argv[1:3]
fs=[f for f in im if f['properties']['dataset_identifier']==key and shape(f['geometry']).buffer(0).intersects(zone)]
meta={}
for f in fs:
    p=f['properties']; g=f['geometry']; c=g['coordinates'][0] if g['type']=='Polygon' else g['coordinates'][0][0]
    meta[p['numero_image']]=dict(id=p['image_identifier'],date=p['date_cliche'],ori=p['orientation'],c=c,x=p['x'],y=p['y'])
os.makedirs(f'{W}/{d}/src',exist_ok=True); json.dump(meta,open(f'{W}/{d}/all.json','w')); print(d,len(meta),sorted(meta),sorted(set(m['date'] for m in meta.values())))
