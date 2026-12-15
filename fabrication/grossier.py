# recalage grossier d'une mission entiere : les positions fournies par l'IGN sont parfois fausses en echelle et en place
# (1969 : environ 1,6 fois trop grandes). On cherche la similitude (echelle, rotation, translation) qui superpose au mieux
# le brouillon a plat (draft.py) a une reference, par correlation des images lissees a 4 m, puis on l'applique aux affines du bloc.
#   grossier.py reference   (ecrit ba0.pkl, l'ancien est garde dans ba0_ign.pkl)
from blk import *
import shutil
from draft import draft,RES as DR
def lisse(a):
    a=a.astype(np.float32); m=cv2.GaussianBlur(a,(0,0),12); s=np.sqrt(cv2.GaussianBlur((a-m)**2,(0,0),12))+4
    return (a-m)/s
if __name__=='__main__':
    tag=sys.argv[1]; Q=4.0; k=int(Q/DR)
    if not os.path.exists(D+'/ba0_ign.pkl'): shutil.copy(D+'/ba0.pkl',D+'/ba0_ign.pkl')
    B=pickle.load(open(D+'/ba0_ign.pkl','rb')); sol=B['sol'].copy()
    acc,best=draft(sol)
    d=cv2.resize(acc,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA).astype(np.float32); v=cv2.resize((best>=0).astype(np.float32),(d.shape[1],d.shape[0]),interpolation=cv2.INTER_AREA)>0.99
    r=cv2.resize(np.asarray(ref(tag)),(d.shape[1],d.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)
    H,Wd=d.shape; cy,cx=H/2,Wd/2; P=int(os.environ.get('PAD','80'))   # marge de recherche, en pixels de 4 m
    rp=cv2.copyMakeBorder(lisse(r),P,P,P,P,cv2.BORDER_CONSTANT,value=0); dl=lisse(d)
    # gabarit : le plus grand carre centre ou le brouillon est complet
    ys,xs=np.where(v); c=np.array([np.median(ys),np.median(xs)])
    res=[]
    for s in np.exp(np.arange(np.log(float(os.environ.get('SMIN','0.5'))),np.log(float(os.environ.get('SMAX','1.6'))),0.02)):
        for rot in np.arange(-6,6.01,1.5):
            M=cv2.getRotationMatrix2D((c[1],c[0]),rot,s)
            w=cv2.warpAffine(dl,M,(Wd,H)); vm=cv2.warpAffine(v.astype(np.uint8),M,(Wd,H))>0
            # zone utile du gabarit : rectangle plein autour du centre
            h2=60
            while h2<min(H,Wd)//2-2 and vm[int(c[0])-h2-5:int(c[0])+h2+5,int(c[1])-h2-5:int(c[1])+h2+5].all(): h2+=5
            if h2<60: continue
            t=w[int(c[0])-h2:int(c[0])+h2,int(c[1])-h2:int(c[1])+h2]
            sr=rp[int(c[0])-h2:int(c[0])+h2+2*P,int(c[1])-h2:int(c[1])+h2+2*P]
            if int(c[0])-h2<0 or int(c[1])-h2<0 or sr.shape[0]<t.shape[0]+2*P or sr.shape[1]<t.shape[1]+2*P: continue
            m=cv2.matchTemplate(sr,t,cv2.TM_CCOEFF_NORMED); _,mx,_,l=cv2.minMaxLoc(m)
            res.append((mx,s,rot,l[0]-P,l[1]-P,h2))
    res.sort(reverse=True); print('meilleurs',[tuple(np.round(x,3)) for x in res[:5]],flush=True)
    mx,s,rot,dx,dy,h2=res[0]
    # similitude en pixels de 4 m : x' = M x + (dx,dy) ; convertie en Lambert-93
    M=cv2.getRotationMatrix2D((c[1],c[0]),rot,s); M[:,2]+=[dx,dy]
    Ap=np.array([[Q,0,RX0],[0,-Q,RY1],[0,0,1.]]); T=Ap@np.vstack([M,[0,0,1]])@np.linalg.inv(Ap)   # sol -> sol
    for i in range(len(sol)):
        G=np.array([[sol[i][0,0],sol[i][0,1],sol[i][0,2]+ORG[0]],[sol[i][1,0],sol[i][1,1],sol[i][1,2]+ORG[1]],[0,0,1]]); G=T@G
        sol[i]=np.c_[G[:2,:2],G[:2,2]-ORG[:2]]
    print('similitude : echelle %.3f rotation %.1f deg translation %.0f %.0f m, correlation %.2f'%(s,rot,dx*Q,-dy*Q,mx))
    B['sol']=sol; pickle.dump(B,open(D+'/ba0.pkl','wb'))
