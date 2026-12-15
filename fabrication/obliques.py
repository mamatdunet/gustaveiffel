import json,subprocess,os,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
im=json.load(open('images.json')); ks="CF0B-1075 CF00H-395 DUR000485 DUR000455 DUR003975 DUR004095 DUR002635 DUR005005 CF0H-3315 DUR002145 DUR007465".split()
J=[(f['properties']['dataset_identifier'],f['properties']) for f in im if f['properties']['dataset_identifier'] in ks]
def dl(j):
    k,p=j; dst=f"obl/{k}_{p['numero_image']}.tif"
    if not os.path.exists(dst):
        subprocess.run(['curl','-s','-m','900','-o',dst,f"https://data.geopf.fr/telechargement/download/pva/{k}/{p['image_identifier']}.tif"])
    return dst,p['date_cliche'][:10]
with ThreadPoolExecutor(4) as ex: R=list(ex.map(dl,J))
R.sort(); cells=[]
for f,d in R:
    a=cv2.imread(f,0)
    if a is None: continue
    h,w=a.shape; s=480/max(h,w); a=cv2.resize(a,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA); c=np.zeros((400,480),np.uint8); c[:min(400,a.shape[0]),:a.shape[1]]=a[:400]; cv2.putText(c,os.path.basename(f)[:-4]+' '+d,(4,16),0,0.5,255,1); cells.append(c)
for k in range(0,len(cells),16):
    g=cells[k:k+16]; g+=[np.zeros_like(g[0])]*(16-len(g)); cv2.imwrite(f'obl/planche_{k//16}.jpg',np.vstack([np.hstack(g[i:i+4]) for i in range(0,16,4)]),[cv2.IMWRITE_JPEG_QUALITY,72])
print(len(R))
