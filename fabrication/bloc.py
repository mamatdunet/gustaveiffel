# position d'ensemble d'un bloc mal place : on cherche la rotation, l'echelle et la translation du brouillon
# qui le font coller au mieux a une reference (contours a 4 m), puis on corrige toutes les affines de depart
import shutil; from draft import *
if not os.path.exists(D+'/ba0_brut.pkl'): shutil.copy(D+'/ba0.pkl',D+'/ba0_brut.pkl')
B=pickle.load(open(D+'/ba0_brut.pkl','rb')); sol=B['sol'].copy(); acc,best=draft(sol); K=4
rf=cv2.resize(np.asarray(ref(sys.argv[1])),(Wd//K,Hd//K),interpolation=cv2.INTER_AREA); fr=feat(rf)*(rf>0)
d=cv2.resize(acc,(Wd//K,Hd//K),interpolation=cv2.INTER_AREA); v=cv2.erode((cv2.resize((best>=0).astype(np.uint8),(Wd//K,Hd//K))>0).astype(np.uint8),np.ones((5,5),np.uint8))
fd=feat(d)*v; ys,xs=np.where(v>0); c=(float(xs.mean()),float(ys.mean())); P=300; frp=cv2.copyMakeBorder(fr,P,P,P,P,cv2.BORDER_CONSTANT,value=0)
res=[]
for ang in np.arange(-40,41,2.0):
    for sc in (0.7,0.8,0.9,1.0,1.1,1.2,1.35):
        Mr=cv2.getRotationMatrix2D(c,ang,sc); w=cv2.warpAffine(fd,Mr,(Wd//K,Hd//K)); m=cv2.warpAffine(v,Mr,(Wd//K,Hd//K))
        yy,xx=np.where(m>0); x0,x1,y0,y1=xx.min(),xx.max()+1,yy.min(),yy.max()+1; t=w[y0:y1,x0:x1]
        r=cv2.matchTemplate(frp,t/(np.linalg.norm(t)+1e-6),cv2.TM_CCORR); _,mx,_,loc=cv2.minMaxLoc(r); res.append((mx,ang,sc,loc[0]-P-x0,loc[1]-P-y0))
res.sort(reverse=True); print([tuple(round(float(x),3) for x in r) for r in res[:6]])
mx,ang,sc,dx,dy=res[0]
# transformation du raster a 4 m -> terrain : X=RX0+(x+.5)*K, Y=RY1-(y+.5)*K
Mr=np.vstack([cv2.getRotationMatrix2D(c,ang,sc),[0,0,1]]); Mr[0,2]+=dx; Mr[1,2]+=dy
G=np.array([[K,0,RX0+K/2-ORG[0]],[0,-K,RY1-K/2-ORG[1]],[0,0,1.]]); Tm=G@Mr@np.linalg.inv(G)   # terrain(centre sur ORG) -> terrain
for i in range(len(sol)):
    A=np.vstack([sol[i],[0,0,1]]); sol[i]=(Tm@A)[:2]
B['sol']=sol; pickle.dump(B,open(D+'/ba0.pkl','wb'))
acc2,_=draft(sol); on=cv2.resize(np.asarray(ref(sys.argv[1])),(Wd,Hd),interpolation=cv2.INTER_AREA)
cv2.imwrite(W+'/bloc_%s.jpg'%M,cv2.resize(np.hstack([acc2[900:2900,500:2300],on[900:2900,500:2300]]),None,fx=0.45,fy=0.45,interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,75])
