# etirement des couleurs d'une mosaique deja rendue (voile atmospherique, dominante bleue) : ton.py annee [bas haut] (centiles)
# les memes courbes sont appliquees a toutes les tuiles de l'annee
import sys,os,json,cv2,numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tiles',sys.argv[1]); lo,hi=(float(v) for v in sys.argv[2:4]) if len(sys.argv)>3 else (0.5,99.5)
idx=json.load(open(R+'/index.json'))
def lire(k,t):
    p='%s/%s.%s'%(R,k,'webp' if t else 'jpg'); im=cv2.imread(p,cv2.IMREAD_UNCHANGED); return p,im
px=[]
for k,t in idx.items():
    if not k.startswith('4/'): continue
    p,im=lire(k,t); a=im[:,:,3]>0 if t else np.ones(im.shape[:2],bool); px.append(im[:,:,:3][a][::7])
px=np.concatenate(px); L=np.percentile(px,lo,0); H=np.percentile(px,hi,0); print('bas',L,'haut',H)
lut=np.stack([np.clip((np.arange(256)-L[c])/(H[c]-L[c])*254+1,1,255) for c in range(3)],1).astype(np.uint8)
for k,t in idx.items():
    p,im=lire(k,t)
    for c in range(3): im[:,:,c]=lut[im[:,:,c],c]
    cv2.imwrite(p,im,[cv2.IMWRITE_WEBP_QUALITY,88] if t else [cv2.IMWRITE_JPEG_QUALITY,88])
