# un cliche pose par son affine courante, a cote de la reference au meme endroit : cmp.py ref cliche...
from blk import *
B=pickle.load(open(D+'/ba0.pkl','rb')); sol=B['sol']; q=np.asarray(ref(sys.argv[1])); cl=cv2.createCLAHE(3.0,(8,8)); HW=float(os.environ.get('HW','350'))
for n in map(int,sys.argv[2:]):
    i=IDX[n]; A=sol[i]; im=small(n); c=A[:,2]+ORG[:2]; x0,y1=c[0]-HW,c[1]+HW; N=900; R=2*HW/N
    P=np.array([[S,0,(S-1)/2-CEN[n][0]],[0,S,(S-1)/2-CEN[n][1]],[0,0,1]]); G=np.array([[A[0,0],A[0,1],A[0,2]+ORG[0]],[A[1,0],A[1,1],A[1,2]+ORG[1]],[0,0,1]]); Rr=np.array([[1/R,0,-x0/R],[0,-1/R,y1/R],[0,0,1]])
    o=cv2.warpAffine(cl.apply(im),(Rr@G@P)[:2],(N,N),flags=cv2.INTER_AREA)
    r0=int((RY1-y1)/0.5); c0=int((x0-RX0)/0.5); w=int(2*HW/0.5); rc=cl.apply(cv2.resize(np.ascontiguousarray(q[r0:r0+w,c0:c0+w]),(N,N),interpolation=cv2.INTER_AREA))
    k=np.indices((N,N))//150; m=((k[0]+k[1])%2==0)&(o>0)
    cv2.imwrite(W+'/cmp_%s_%d.jpg'%(M,n),np.hstack([o,np.where(m,o,rc)]),[cv2.IMWRITE_JPEG_QUALITY,78])
