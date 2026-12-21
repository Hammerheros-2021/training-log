import cv2,numpy as np
from regions import masks
ST={'delts':'ok','chest':'ok','arms':'ok','forearm':'ok','abs':'light','obliques':'light','hipflex':'neg','quads':'ok','adductors':'light','shins':'light','calves':'light'}
def hexc(h):h=h.lstrip('#');return np.array([int(h[4:6],16),int(h[2:4],16),int(h[0:2],16)],np.float32)/255  # BGR
TREAT={
 'heat': {'ok':('#2FE0A0',.80),'light':('#F2B84B',.75),'neg':('#FF3DAE',.95),'glow':True},
 'keel': {'ok':('#5B6CFF',.85),'light':('#8E99FF',.45),'neg':('#FF3DAE',.95),'glow':True},
 'gap':  {'ok':None,'light':('#F2B84B',.55),'neg':('#FF3DAE',.95),'glow':True},
}
CROP=(150,20,874,1490)  # x0,y0,x1,y1
def render(sex,treat,mode):
    im=cv2.imread(f'{sex}_front.png').astype(np.float32)/255
    sil=cv2.imread(f'{sex}_front_sil.png',0)
    ms=masks(sil)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    # contrast-stretch body luminance for tinting
    lum=np.clip((g-.25)/.5,0,1)[...,None]
    out=im.copy()
    # cool the base a touch
    T=TREAT[treat]
    glow=np.zeros_like(im)
    for k,m in ms.items():
        spec=T[ST[k]]
        if not spec: continue
        col=hexc(spec[0]);a=spec[1]
        mf=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),2.2)[...,None]*(sil[...,None]/255)
        dt=cv2.distanceTransform((m>0).astype(np.uint8),cv2.DIST_L2,5)
        dt=dt/(dt.max()+1e-6); dt=cv2.GaussianBlur(dt,(0,0),4)[...,None]
        hi=col*0.55+0.45  # lighter core of the same colour
        cc=col*(1-dt*0.55)+hi*(dt*0.55)
        tint=cc*(0.22+1.0*lum)+(lum**3)*0.22
        tint=np.clip(tint,0,1)
        out=out*(1-mf*a)+tint*(mf*a)
        if ST[k]=='neg' and T['glow']:
            gm=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),18)[...,None]
            glow+=gm*col*.9
    sf=cv2.GaussianBlur(sil.astype(np.float32)/255,(0,0),1.2)[...,None]
    h,w=sil.shape
    if mode=='dark':
        bg=np.zeros_like(im);yy,xx=np.mgrid[0:h,0:w]
        r=np.sqrt(((xx-512)/700)**2+((yy-620)/900)**2)
        base=np.array([0.10,0.075,0.055]) ; edge=np.array([0.035,0.025,0.02])
        t=np.clip(r,0,1)[...,None];bg=base*(1-t)+edge*t
        # rim light around body
        rim=cv2.GaussianBlur(sil.astype(np.float32)/255,(0,0),6)[...,None]
        bg=bg+rim*np.array([1.0,.85,.55])*0.10
    else:
        yy,xx=np.mgrid[0:h,0:w];r=np.sqrt(((xx-512)/700)**2+((yy-620)/900)**2)
        t=np.clip(r,0,1)[...,None];bg=np.array([0.97,0.965,0.955])*(1-t)+np.array([0.90,0.89,0.88])*t
        sh=cv2.GaussianBlur(sil.astype(np.float32)/255,(0,0),14)[...,None]
        sh=np.roll(sh,(10,8),(0,1));bg=bg*(1-sh*0.18)
        # lift the figure a little on light
        out=np.clip(out*1.08+0.03,0,1)
    comp=bg*(1-sf)+out*sf
    comp=1-(1-comp)*(1-np.clip(glow*(0.9 if mode=='dark' else 0.5),0,1))  # screen
    x0,y0,x1,y1=CROP
    comp=comp[y0:y1,x0:x1]
    comp=cv2.resize(comp,(int((x1-x0)*0.6),int((y1-y0)*0.6)),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'out/{sex}_{treat}_{mode}.jpg',(comp*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,86])
import os;os.makedirs('out',exist_ok=True)
for s in ['male','female']:
    for t in TREAT:
        for m in ['dark','light']: render(s,t,m)
