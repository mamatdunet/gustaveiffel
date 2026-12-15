# planche de controle : toutes les mosaiques sur le meme cadre (niveau 4, 50 cm) : apercu.py sortie.jpg
import json,cv2,numpy as np,sys,os
X0,Y1,TS=660000,6868000,2048; EX=(669100,6859500,670700,6860760)
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','tiles')
def mosaic(a,z=4):
    idx=json.load(open('%s/%s/index.json'%(R,a))); res=0.125*2**(6-z); W=int((EX[2]-EX[0])/res); H=int((EX[3]-EX[1])/res); big=np.zeros((H+2*TS,W+2*TS,3),np.uint8)
    for k,t in idx.items():
        zz,x,y=map(int,k.split('/'))
        if zz!=z: continue
        im=cv2.imread('%s/%s/%s.%s'%(R,a,k,'webp' if t else 'jpg'),cv2.IMREAD_UNCHANGED)
        if im.ndim==2: im=cv2.cvtColor(im,cv2.COLOR_GRAY2BGR)
        c0=int((X0+x*TS*res-EX[0])/res)+TS; r0=int((EX[3]-(Y1-y*TS*res))/res)+TS
        if 0<=c0<=W+TS and 0<=r0<=H+TS: big[r0:r0+TS,c0:c0+TS]=im[:,:,:3]
    return big[TS:TS+H,TS:TS+W]
if __name__=='__main__':
    L=[]
    for a in sorted(os.listdir(R)):
        o=cv2.resize(mosaic(a),(480,378),interpolation=cv2.INTER_AREA); cv2.putText(o,a,(8,28),0,0.9,(0,255,255),2); L.append(o)
    L+=[np.zeros_like(L[0])]*(-len(L)%4)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)]))
