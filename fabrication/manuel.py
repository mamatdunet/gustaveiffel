# position d'ensemble d'un bloc a partir de quelques points reperes a l'oeil : manuel.py ref  xb,yb,xr,yr ...
# (xb,yb) dans le brouillon, (xr,yr) dans la reference, en pixels de 1 m comptes depuis le coin nord-ouest de l'emprise de travail
import shutil; from draft import *
if not os.path.exists(D+'/ba0_brut.pkl'): shutil.copy(D+'/ba0.pkl',D+'/ba0_brut.pkl')
B=pickle.load(open(D+'/ba0_brut.pkl','rb')); sol=B['sol'].copy()
P=np.float32([list(map(float,a.split(','))) for a in sys.argv[2:]])
a=P[:,0]+1j*P[:,1]; b=P[:,2]+1j*P[:,3]; am=a-a.mean(); z=(np.conj(am)*(b-b.mean())).sum()/(np.abs(am)**2).sum(); t=b.mean()-z*a.mean(); Mr=np.array([[z.real,-z.imag,t.real],[z.imag,z.real,t.imag]]); print('echelle',np.hypot(Mr[0,0],Mr[0,1]),'rotation',np.degrees(np.arctan2(Mr[1,0],Mr[0,0])),'residus',np.round(np.linalg.norm(P[:,:2]@Mr[:,:2].T+Mr[:,2]-P[:,2:],axis=1),1))
Mr=np.vstack([Mr,[0,0,1]]); G=np.array([[1,0,RX0+0.5-ORG[0]],[0,-1,RY1-0.5-ORG[1]],[0,0,1.]]); Tm=G@Mr@np.linalg.inv(G)
for i in range(len(sol)): sol[i]=(Tm@np.vstack([sol[i],[0,0,1]]))[:2]
B['sol']=sol; pickle.dump(B,open(D+'/ba0.pkl','wb'))
acc2,bb=draft(sol); on=cv2.resize(np.asarray(ref(sys.argv[1])),(Wd,Hd),interpolation=cv2.INTER_AREA)
k=np.indices(acc2.shape)//100; m=((k[0]+k[1])%2==0)&(bb>=0); o=np.where(m,cv2.createCLAHE(3.0,(8,8)).apply(acc2),on)
cv2.imwrite(W+'/bloc_%s.jpg'%M,cv2.resize(o[900:2700,800:2200],None,fx=0.8,fy=0.8,interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,75])
