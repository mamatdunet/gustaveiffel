# image a 4 m avec une grille Lambert-93 de 200 m legendee, pour reperer des points a la main : grille.py image.png|ref:tag sortie.jpg [x0 y0 x1 y1]
import sys,os,numpy as np,cv2
W=os.environ.get('TRAVAIL','travail'); RX0,RY0,RX1,RY1=668400,6858300,671000,6861300
src,out=sys.argv[1:3]; bb=list(map(float,sys.argv[3:7])) if len(sys.argv)>6 else [RX0,RY0,RX1,RY1]
a=np.load(W+'/ref/%s.npy'%src[4:],mmap_mode='r') if src.startswith('ref:') else cv2.imread(src,0)
r=0.5 if src.startswith('ref:') else 1.0; Q=float(os.environ.get('Q','2'))
c=np.ascontiguousarray(a[int((RY1-bb[3])/r):int((RY1-bb[1])/r),int((bb[0]-RX0)/r):int((bb[2]-RX0)/r)])
c=cv2.cvtColor(cv2.resize(c,None,fx=r/Q,fy=r/Q,interpolation=cv2.INTER_AREA),cv2.COLOR_GRAY2BGR)
for x in range(int(np.ceil(bb[0]/200)*200),int(bb[2]),200):
    u=int((x-bb[0])/Q); cv2.line(c,(u,0),(u,c.shape[0]),(0,255,255),1); cv2.putText(c,str(x)[-4:],(u+2,14),0,0.45,(0,255,255),1)
for y in range(int(np.ceil(bb[1]/200)*200),int(bb[3]),200):
    v=int((bb[3]-y)/Q); cv2.line(c,(0,v),(c.shape[1],v),(0,255,255),1); cv2.putText(c,str(y)[-4:],(2,v-3),0,0.45,(0,255,255),1)
cv2.imwrite(out,c,[cv2.IMWRITE_JPEG_QUALITY,80])
