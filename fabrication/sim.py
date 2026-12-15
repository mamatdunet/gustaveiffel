# position de depart de chaque cliche par reconnaissance de details (SIFT) avec une reference deja calee ;
# les cliches non reconnus heritent d'un voisin par les points de liaison
import shutil; from blk import *
if not os.path.exists(D+'/ba0_brut.pkl'): shutil.copy(D+'/ba0.pkl',D+'/ba0_brut.pkl')
GUIDE=float(os.environ.get('GUIDE','0'))   # si >0 : on part de la position courante et on ne compare qu'aux details situes a moins de GUIDE metres
B=pickle.load(open(D+('/ba0.pkl' if GUIDE else '/ba0_brut.pkl'),'rb')); sol=B['sol'].copy()
from scipy.spatial import cKDTree
RR=float(os.environ.get('SRES','1.0')); MININ=int(os.environ.get('MININ','14'))
gsd=float(np.median(np.sqrt(np.abs(np.linalg.det(sol[:,:,:2]))))); k=max(1,RR/gsd/S)   # reduction supplementaire de l'image reduite
cl=cv2.createCLAHE(3.0,(8,8)); sift=cv2.SIFT_create(nfeatures=20000,contrastThreshold=0.02)
def desc(im,m=None):
    kp,d=sift.detectAndCompute(cl.apply(im),m); d=d/(d.sum(1,keepdims=True)+1e-7); return np.float32([q.pt for q in kp]),np.sqrt(d).astype(np.float32)
REFS=[]
for tag in sys.argv[1:]:
    r=np.asarray(ref(tag)); r=cv2.resize(r,None,fx=0.5/RR,fy=0.5/RR,interpolation=cv2.INTER_AREA) if RR!=0.5 else r; p,d=desc(r,(r>0).astype(np.uint8)*255); REFS.append((tag,p,d)); print(tag,len(p),flush=True)
ok={}
for i,n in enumerate(NAMES):
    im=small(n); fr=[v/S for v in T['fr'][n]]; m=mask(im,fr)
    ims=cv2.resize(im,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA); ms=cv2.resize(m,(ims.shape[1],ims.shape[0]),interpolation=cv2.INTER_NEAREST)
    p,d=desc(ims,ms); best=None
    for tag,pr,dr in REFS:
        if GUIDE:
            src0=p*k*S+(k*S-1)/2-CEN[n]; gp=src0@sol[i][:,:2].T+sol[i][:,2]+ORG[:2]; rp=np.c_[RX0+(pr[:,0]+0.5)*RR,RY1-(pr[:,1]+0.5)*RR]
            g=[]
            for q,cand in enumerate(cKDTree(rp).query_ball_point(gp,GUIDE)):
                if len(cand)<2: continue
                dd=np.linalg.norm(dr[cand]-d[q],axis=1); o=np.argsort(dd)
                if dd[o[0]]<0.85*dd[o[1]]: g.append(cv2.DMatch(q,cand[o[0]],float(dd[o[0]])))
        else:
            mt=cv2.FlannBasedMatcher(dict(algorithm=1,trees=4),dict(checks=96)).knnMatch(d,dr,k=2); g=[a for a,b in mt if a.distance<0.8*b.distance]
        if len(g)<MININ: continue
        src=np.float32([p[a.queryIdx] for a in g])*k*S+(k*S-1)/2-CEN[n]   # px d'origine, centres
        dst=np.float32([pr[a.trainIdx] for a in g]); dst=np.c_[RX0+(dst[:,0]+0.5)*RR,RY1-(dst[:,1]+0.5)*RR]-ORG[:2]
        A,inl=cv2.estimateAffinePartial2D(src*np.float32([1,-1]),dst.astype(np.float32),method=cv2.RANSAC,ransacReprojThreshold=4.0,maxIters=20000,confidence=0.999)   # l'axe y de l'image descend, celui du terrain monte
        if A is None: continue
        A=A.copy(); A[:,1]*=-1
        ni=int(inl.sum()); sc=np.sqrt(abs(np.linalg.det(A[:,:2])))
        if ni>=MININ and 0.5*gsd<sc<2*gsd and (best is None or ni>best[0]): best=(ni,A,tag,len(g),sc)
    if best: ok[i]=best[1]; print(n,'reconnu sur',best[2],best[0],'/',best[3],'echelle',round(float(best[4]),4),flush=True)
    else: print(n,'non reconnu',flush=True)
# propagation par les liaisons
for _ in range(NC):
    for (a,b),(ia,ib) in T['pairs'].items():
        for x,y,ix,iy in ((a,b,ia,ib),(b,a,ib,ia)):
            if IDX[x] in ok and IDX[y] not in ok:
                Sx,_=cv2.estimateAffinePartial2D(PTS[y][iy].astype(np.float32),PTS[x][ix].astype(np.float32),method=cv2.RANSAC,ransacReprojThreshold=30.0)   # y -> x
                Ax=ok[IDX[x]]; ok[IDX[y]]=np.c_[Ax[:,:2]@Sx[:,:2],Ax[:,:2]@Sx[:,2]+Ax[:,2]]; print(y,'herite de',x)
print('cliches places',len(ok),'/',NC)
for i,A in ok.items(): sol[i]=A
B['sol']=sol; B['places']=sorted(ok); pickle.dump(B,open(D+'/ba0.pkl','wb'))
