# écrit couches.js : la liste des mosaïques (tiles/<année>/index.json) et leur marge (mission, date, détail)
import json,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
M={'1953':('IGN, mission 1953 CDP 3766, 1/5 000','9 août 1953','11 cm par pixel'),
   '1969':('IGN, mission 1969 CDP 7386, 1/8 000','1969 (jour non renseigné)','17 cm par pixel'),
   '1980':('IGN, mission 1980 FR 3170, 1/8 000','5 mars 1980','27 cm par pixel'),
   '1985':('IGN, mission 1985 FR 3833, 1/5 000','24 juillet 1985','17 cm par pixel'),
   '1987':('IGN, mission 1987 FR 4006 (couleur), 1/10 000','12 août 1987','28 cm par pixel'),
   '1994':('IGN, mission 1994 FR 5037 (couleur), 1/14 500','3 août 1994','41 cm par pixel'),
   '1999':('IGN, mission 1999 FR 9039 (couleur), 1/14 500','2 juillet 1999','41 cm par pixel')}
C={}
for a,(m,d,r) in M.items():
    idx=json.load(open(os.path.join(R,'tiles',a,'index.json')))
    C[a]=dict(mission=m,date=d,res=r,nz=max(int(k.split('/')[0]) for k in idx),idx=idx)
open(os.path.join(R,'couches.js'),'w').write('// Mosaïques disponibles ; idx : tuiles présentes (0 = JPEG pleine, 1 = WebP avec transparence). Fabriqué par fabrication/couches.py.\nwindow.COUCHES='+json.dumps(C,separators=(',',':'))+';\n')
z=json.load(open(os.path.join(R,'fabrication','zone.json')))['features'][0]['geometry']
rings=[z['coordinates'][0]] if z['type']=='Polygon' else [p[0] for p in z['coordinates']]
open(os.path.join(R,'zone.js'),'w').write("// Périmètre cartographié : les îlots situés, pour plus de la moitié, à moins de 500 m de l'axe qui va du bâtiment Copernic au bâtiment Bienvenüe, découpés le long des rues (IGN, BD TOPO), en Lambert-93\nwindow.ZONE="+json.dumps([[[round(x,1),round(y,1)] for x,y in r] for r in rings],separators=(',',':'))+';\n')
for a in C: print(a,C[a]['nz'],len(C[a]['idx']))
