# telecharge, pour chaque mission candidate, le cliche le plus proche du centre de la zone
import json,sys,subprocess,os
from shapely.geometry import shape,Point
from concurrent.futures import ThreadPoolExecutor
C=Point(669880,6860160); im=json.load(open('images.json'))
def one(k):
    fs=[f for f in im if f['properties']['dataset_identifier']==k]
    f=min(fs,key=lambda f:shape(f['geometry']).centroid.distance(C)); p=f['properties']
    dst='essai/%s_%d.tif'%(k,p['numero_image'])
    if not os.path.exists(dst): subprocess.run(['curl','-s','-m','900','-o',dst,f"https://data.geopf.fr/telechargement/download/pva/{k}/{p['image_identifier']}.tif"])
    return dst,os.path.getsize(dst)
with ThreadPoolExecutor(4) as ex:
    for r in ex.map(one,sys.argv[1:]): print(*r,flush=True)
