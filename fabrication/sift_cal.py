# calage par points SIFT : chaque cliche, redresse avec le calage courant, est apparie a une ou plusieurs references
# (orthophoto ancienne de l'IGN, vue actuelle, mosaique deja calee) ; les appariements coherents (RANSAC) deviennent des appuis.
# En campagne, la correlation des contours (st2/st3) echoue : bois et cultures changent d'aspect d'une annee a l'autre.
#   sift_cal.py depart.pkl arrivee.pkl ref[:poids[:resolution]] ...
# depart : ba0.pkl (affines du bloc) ou un calage precedent
import st2; from st2 import *
RR=0.5   # pas des references
def collect_sift(cams,REF,res=1.0,thr=None,w=1.0,ratio=0.8):
    thr=thr or 4.0*res; G=[]; stats={}
    sift=cv2.SIFT_create(nfeatures=20000,contrastThreshold=0.02); cl=cv2.createCLAHE(2.5,(8,8))
    for i,n in enumerate(NAMES):
        f=footprint(cams[i]); mn=np.maximum(np.floor(f.min(0)/10)*10-60,[RX0,RY0]); mx=np.minimum(np.ceil(f.max(0)/10)*10+60,[RX1,RY1])
        if (mx-mn).min()<300: stats[n]=-1; continue
        o,valid,nd=ortho(n,cams[i],(mn[0],mn[1],mx[0],mx[1]),res)
        rc=np.asarray(REF[int((RY1-mx[1])/RR):int((RY1-mn[1])/RR),int((mn[0]-RX0)/RR):int((mx[0]-RX0)/RR)])
        rc=cv2.resize(rc,(o.shape[1],o.shape[0]),interpolation=cv2.INTER_AREA)
        mo=(cv2.erode(valid.astype(np.uint8),np.ones((15,15),np.uint8))*255); mr=(cv2.erode((rc>0).astype(np.uint8),np.ones((15,15),np.uint8))*255)
        ka,da=sift.detectAndCompute(cl.apply(o),mo); kb,db=sift.detectAndCompute(cl.apply(rc),mr)
        if da is None or db is None or len(ka)<20 or len(kb)<20: stats[n]=0; continue
        fl=cv2.FlannBasedMatcher(dict(algorithm=1,trees=4),dict(checks=64))
        mm=[m for m in fl.knnMatch(da,db,k=2) if len(m)==2 and m[0].distance<ratio*m[1].distance]
        if len(mm)<12: stats[n]=0; continue
        pa=np.float32([ka[m[0].queryIdx].pt for m in mm]); pb=np.float32([kb[m[0].trainIdx].pt for m in mm])
        # d'abord une similitude large (le calage de depart peut etre faux de plusieurs dizaines de metres), puis une homographie serree
        A,inl=cv2.estimateAffinePartial2D(pa,pb,method=cv2.RANSAC,ransacReprojThreshold=4*thr,maxIters=5000,confidence=0.999)
        if A is None or inl.sum()<10: stats[n]=0; continue
        k=inl.ravel()>0; Hm,inh=cv2.findHomography(pa[k],pb[k],cv2.RANSAC,thr)
        if Hm is None: stats[n]=0; continue
        k2=np.where(k)[0][inh.ravel()>0]
        if len(k2)<8: stats[n]=0; continue
        # au plus un appui par carre de 25 m, pour ne pas surponderer les zones tres texturees
        seen=set()
        for j in k2:
            x,y=pa[j]; tx,ty=pb[j]; key=(int(x*res/25),int(y*res/25))
            if key in seen: continue
            seen.add(key)
            GX=mn[0]+(x+0.5)*res; GY=mx[1]-(y+0.5)*res
            px=project(cams[i][None],np.array([[GX-ORG[0],GY-ORG[1],float(demz(GX,GY))]]))[0]
            TX=mn[0]+(tx+0.5)*res; TY=mx[1]-(ty+0.5)*res
            G.append((n,px,np.array([TX,TY,float(demz(TX,TY))]),TX-GX,TY-GY,w))
        stats[n]=len(seen)
    d=np.array([[g[3],g[4]] for g in G]) if G else np.zeros((1,2))
    print('appuis',len(G),stats,'decalage median',np.round(np.median(d,0),1),'p90',round(float(np.percentile(np.linalg.norm(d,axis=1),90)),1),flush=True)
    return G
if __name__=='__main__':
    src,dst=sys.argv[1:3]; specs=[a.split(':') for a in sys.argv[3:]]
    if src=='ba0.pkl':
        B=pickle.load(open(D+'/ba0.pkl','rb')); FS[0]=1.0
        cams=np.array([cam_from_ground(GRID@A[:,:2].T+A[:,2]+ORG[:2]) for A in B['sol']])
    else:
        B=pickle.load(open(D+'/'+src,'rb')); cams=B['cams']; FS[0]=B.get('fs',1.0)
    rounds=[float(r) for r in os.environ.get('RES','2,1,0.5').split(',')]
    for k,res in enumerate(rounds):
        G=[]
        for sp in specs:
            tag=sp[0]; w=float(sp[1]) if len(sp)>1 else 1.0
            G+=collect_sift(cams,ref(tag),res=res,w=w)
        cnt=np.bincount([IDX[g[0]] for g in G],minlength=NC)
        zp=np.full(NC,np.median(cams[:,5])); zw_=np.where(cnt>=8,float(os.environ.get('ZPW','0.05')),5.0)
        out=run(cams,gcps=[(a,b,c,w) for a,b,c,_,_,w in G],zprior=zp,zpw=zw_,zw=ZW,stages=((60.,25),(10.,40),(3.,60)),gcp_w=GW,gcp_hub=8.0/GSD,verbose=1)
        stats(out,'tour %d (%.1f m)'%(k,res)); print('ecart appuis m: mediane %.2f p90 %.2f'%(np.median(out['gcp_err'])*GSD,np.percentile(out['gcp_err'],90)*GSD),'appuis par cliche',cnt.tolist(),flush=True)
        cams=out['cams']; out['cnt']=cnt; out['gcps']=G; out['fs']=FS[0]
        pickle.dump(out,open(D+'/'+dst,'wb'))
