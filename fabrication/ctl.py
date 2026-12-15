# controle visuel : damier entre deux references a 0,5 m
import sys,numpy as np,cv2,os
W=os.environ.get('TRAVAIL','travail'); a,b,out=sys.argv[1:4]
A=np.load(W+'/ref/%s.npy'%a,mmap_mode='r'); B=np.load(W+'/ref/%s.npy'%b,mmap_mode='r')
wins=[(1500,1900),(2900,2300),(3000,3600),(4200,2700)] if len(sys.argv)<5 else [tuple(map(int,w.split(','))) for w in sys.argv[4:]]
L=[]
for r,c in wins:
    x=np.array(A[r:r+800,c:c+800]); y=np.array(B[r:r+800,c:c+800]); k=np.indices((800,800))//100; m=(k[0]+k[1])%2==0
    o=cv2.cvtColor(np.where(m,x,y),cv2.COLOR_GRAY2BGR); o[::100,:]=(0,0,255); o[:,::100]=(0,0,255); L.append(o)
cv2.imwrite(out,np.vstack([np.hstack(L[:2]),np.hstack(L[2:])]),[cv2.IMWRITE_JPEG_QUALITY,80])
