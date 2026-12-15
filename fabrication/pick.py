# cliche pose par son affine courante et reference, cote a cote avec grille (pixels de 1 m de l'emprise) : pick.py ref cliche [HW]
from blk import *
B=pickle.load(open(D+'/ba0.pkl','rb')); sol=B['sol']; q=np.asarray(ref(sys.argv[1])); cl=cv2.createCLAHE(3.0,(8,8)); HW=float(os.environ.get('HW','300')); N=int(os.environ.get('N','950'))
def grid(c,x0,y1,R,pas=50):
    c=cv2.cvtColor(c,cv2.COLOR_GRAY2BGR); gx0=x0-RX0; gy0=RY1-y1
    for x in range(int(np.ceil(gx0/pas)*pas),int(gx0+2*HW),pas):
        u=int((x-gx0)/R); cv2.line(c,(u,0),(u,N),(0,255,255),1); cv2.putText(c,str(x),(u+2,12),0,0.45,(0,255,255),1)
    for y in range(int(np.ceil(gy0/pas)*pas),int(gy0+2*HW),pas):
        v=int((y-gy0)/R); cv2.line(c,(0,v),(N,v),(0,255,255),1); cv2.putText(c,str(y),(2,v+12),0,0.45,(0,255,255),1)
    return c
for n in map(int,sys.argv[2:]):
    i=IDX[n]; A=sol[i]; im=small(n); c=A[:,2]+ORG[:2]
    if os.environ.get('C'): c=np.array(list(map(float,os.environ['C'].split(','))))+[RX0,0]; c[1]=RY1-c[1]
    x0,y1=c[0]-HW,c[1]+HW; R=2*HW/N
    P=np.array([[S,0,(S-1)/2-CEN[n][0]],[0,S,(S-1)/2-CEN[n][1]],[0,0,1]]); G=np.array([[A[0,0],A[0,1],A[0,2]+ORG[0]],[A[1,0],A[1,1],A[1,2]+ORG[1]],[0,0,1]]); Rr=np.array([[1/R,0,-x0/R],[0,-1/R,y1/R],[0,0,1]])
    o=cv2.warpAffine(cl.apply(im),(Rr@G@P)[:2],(N,N),flags=cv2.INTER_AREA)
    r0=int((RY1-y1)/0.5); c0=int((x0-RX0)/0.5); w=int(2*HW/0.5); rc=cl.apply(cv2.resize(np.ascontiguousarray(q[r0:r0+w,c0:c0+w]),(N,N),interpolation=cv2.INTER_AREA))
    cv2.imwrite(W+'/pk_%d.jpg'%n,np.hstack([grid(o,x0,y1,R),grid(rc,x0,y1,R)]),[cv2.IMWRITE_JPEG_QUALITY,80])
