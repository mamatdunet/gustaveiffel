# vues agrandies avec grille, pour reperer des points a l'oeil : loupe.py sortie  source,x0,y0,w,h,zoom,pas ...   (source : draft:m23 ou nom de reference)
import sys,os,cv2,numpy as np
W=os.environ['TRAVAIL']; L=[]
for a in sys.argv[2:]:
    s,x0,y0,w,h,f,pas=a.split(','); x0,y0,w,h,pas=int(x0),int(y0),int(w),int(h),int(pas); f=float(f)
    if s.startswith('draft:'): im=cv2.imread(W+'/'+s[6:]+'/draft.png',0); k=1
    else: im=np.load(W+'/ref/%s.npy'%s,mmap_mode='r'); k=2
    c=np.array(im[y0*k:(y0+h)*k,x0*k:(x0+w)*k]); c=cv2.resize(c,(int(w*f),int(h*f)),interpolation=cv2.INTER_AREA if f<k else cv2.INTER_CUBIC)
    c=cv2.cvtColor(cv2.createCLAHE(2.5,(6,6)).apply(c),cv2.COLOR_GRAY2BGR)
    for x in range(-(x0%pas)+pas,w,pas):
        cv2.line(c,(int(x*f),0),(int(x*f),c.shape[0]),(0,255,255),1); cv2.putText(c,str(x0+x),(int(x*f)+2,12),0,0.45,(0,255,255),1)
    for y in range(-(y0%pas)+pas,h,pas):
        cv2.line(c,(0,int(y*f)),(c.shape[1],int(y*f)),(0,255,255),1); cv2.putText(c,str(y0+y),(2,int(y*f)+12),0,0.45,(0,255,255),1)
    L.append(c)
H=max(c.shape[0] for c in L); L=[cv2.copyMakeBorder(c,0,H-c.shape[0],0,8,cv2.BORDER_CONSTANT) for c in L]
cv2.imwrite(sys.argv[1],np.hstack(L),[cv2.IMWRITE_JPEG_QUALITY,80])
