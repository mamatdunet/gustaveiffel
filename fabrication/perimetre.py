# perimetre : ilots (decoupes par les routes de la BD TOPO) situes pour plus de moitie a moins de 500 m du segment Copernic - Bienvenue
import json,subprocess,os
from shapely.geometry import shape,LineString,mapping,box
from shapely.ops import polygonize,unary_union
A=(669649.2,6860064.2); B=(670110.3,6860255.2)   # 5 bd Descartes (Copernic), 20 bd Newton (Bienvenue)
seg=LineString([A,B]); z=seg.buffer(500); bb=z.buffer(400).bounds
def wfs(tn):
    fn='bdtopo_%s.json'%tn.split(':')[1]
    if not os.path.exists(fn):
        u=f"https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&TYPENAMES={tn}&BBOX={bb[0]},{bb[1]},{bb[2]},{bb[3]},EPSG:2154&OUTPUTFORMAT=application/json&SRSNAME=EPSG:2154&COUNT=10000"
        subprocess.run(['curl','-s','-m','300','-o',fn,u])
    return json.load(open(fn))['features']
R=[shape(f['geometry']) for f in wfs('BDTOPO_V3:troncon_de_route') if f['properties'].get('position_par_rapport_au_sol','0')=='0']
lines=unary_union([r for r in R]+[box(*bb).exterior])
blocks=list(polygonize(lines)); keep=[b for b in blocks if b.intersection(z).area>0.5*b.area]
# un ilot immense (bois, champ) n'est garde que dans les 500 m
big=[b for b in blocks if b.intersection(z).area<=0.5*b.area and b.intersection(z).area>40000]
Z=unary_union(keep+[b.intersection(z) for b in big]).buffer(1).buffer(-1).simplify(1)
if Z.geom_type=='MultiPolygon': Z=max(Z.geoms,key=lambda g:g.area)
from shapely.geometry import Polygon
Z=Polygon(Z.exterior).buffer(-35).buffer(35).simplify(1)
if Z.geom_type=="MultiPolygon": Z=max(Z.geoms,key=lambda g:g.area)
print('ilots',len(blocks),'gardes',len(keep),'grands',len(big),'surface ha',round(Z.area/1e4),Z.bounds)
json.dump({"type":"FeatureCollection","features":[{"type":"Feature","properties":{"nom":"Zone : îlots situés à moins de 500 m du bâtiment Copernic et du bâtiment Bienvenüe"},"geometry":mapping(Z)}]},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zone.json'),'w'))
