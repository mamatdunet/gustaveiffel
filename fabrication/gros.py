# degrossissage : decalage de chaque cliche par correlation des contours a 2 m, grande fenetre ; corrige les affines de depart
import shutil,st2; from st2 import *
if not os.path.exists(D+'/ba0_brut.pkl'): shutil.copy(D+'/ba0.pkl',D+'/ba0_brut.pkl')
B=pickle.load(open(D+'/ba0.pkl','rb')); sol=B['sol'].copy()   # part de la position courante (apres sim.py ou manuel.py)
cams=np.array([cam_from_ground(GRID@A[:,:2].T+A[:,2]+ORG[:2]) for A in sol]); R={}
RES=float(os.environ.get('GRES','2.0')); TT=int(os.environ.get('GTT','90')); SR=int(os.environ.get('GSR','90'))
for tag in sys.argv[1:]:
    G=collect(cams,ref(tag),res=RES,step=40,Tt=TT,Sr=SR,minscore=0.2)
    for n in NAMES:
        d=np.array([[g[3],g[4]] for g in G if g[0]==n])
        if len(d)>=4:
            md=np.median(d,0); mad=np.median(np.abs(d-md),0); print(tag,n,len(d),np.round(md).tolist(),np.round(mad).tolist())
            if mad.max()<10 and (n not in R or len(d)>R[n][1]): R[n]=(md,len(d))
print('cliches recales',len(R),'/',NC)
if R:
    glob=np.median([v[0] for v in R.values()],0)
    for i,n in enumerate(NAMES):
        if n in R: sol[i][:,2]+=R[n][0]
        else: # voisin recale le plus proche, sinon decalage d'ensemble
            k=min(R,key=lambda m:np.linalg.norm(GC[m]-GC[n])); sol[i][:,2]+=R[k][0] if np.linalg.norm(GC[k]-GC[n])<600 else glob
    B['sol']=sol; pickle.dump(B,open(D+'/ba0.pkl','wb'))
