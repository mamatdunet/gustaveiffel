import json,cv2,numpy as np,sys,os
W=os.environ.get('TRAVAIL','travail')
TS=2048; EX=(652900,6859150,654500,6860900)
def mosaic(a,z=4):
    idx=json.load(open('tiles/%s/index.json'%a)); res=0.125*2**(6-z); W=int((EX[2]-EX[0])/res); H=int((EX[3]-EX[1])/res); big=np.zeros((H+2*TS,W+2*TS,3),np.uint8)
    for k,t in idx.items():
        zz,x,y=map(int,k.split('/'))
        if zz!=z: continue
        im=cv2.imread('tiles/%s/%s.%s'%(a,k,'webp' if t else 'jpg'),cv2.IMREAD_UNCHANGED)
        if im.ndim==2: im=cv2.cvtColor(im,cv2.COLOR_GRAY2BGR)
        c0=int((645000+x*TS*res-EX[0])/res)+TS; r0=int((EX[3]-(6868000-y*TS*res))/res)+TS
        if 0<=c0<=W+TS and 0<=r0<=H+TS: big[r0:r0+TS,c0:c0+TS]=im[:,:,:3]
    return big[TS:TS+H,TS:TS+W],res
if __name__=='__main__':
    A=['1934','1950','1960','1973','1985','1992','1997']; M={a:mosaic(a) for a in A}
    for a,(o,res) in M.items(): cv2.imwrite(W+'/ov_%s.jpg'%a,cv2.resize(o,None,fx=0.34,fy=0.34,interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,80])
    S=[('72',653637,6860316),('2',653858,6859797),('50-60',653708,6860186),('Freyssinet',653950,6859450),('gare',653480,6860380)]
    rows=[]
    for n,x,y in S:
        row=[]
        for a,(o,res) in M.items():
            c=o[int((EX[3]-y-150)/res):int((EX[3]-y+150)/res),int((x-150-EX[0])/res):int((x+150-EX[0])/res)].copy(); c=cv2.resize(c,(270,270)); cv2.putText(c,n+' '+a,(4,16),0,0.5,(0,255,255),1); cv2.circle(c,(135,135),6,(0,0,255),1); row.append(c)
        rows.append(np.hstack(row))
    cv2.imwrite(W+'/sites.jpg',np.vstack(rows),[cv2.IMWRITE_JPEG_QUALITY,80])
