import cv2,numpy as np,json,sys,shutil
src,tag=sys.argv[1],sys.argv[2]   # gpt image base name in bm3, output tag
Z='/home/claude/zout/';O=f'/home/claude/zface/{tag}/';import os;os.makedirs(O,exist_ok=True)
for f in ['index.json','front_index.png','back_index.png','back_beauty.png']:shutil.copy(Z+f,O+f)
idx=json.load(open(Z+'index.json'));hid=[int(k) for k,v in idx.items() if v=='Head'][0]
I=cv2.imread(Z+'front_index.png',cv2.IMREAD_UNCHANGED);ids=I[...,2].astype(int)+I[...,1].astype(int)*256;ids[I[...,3]<128]=0
ys,xs=np.where(ids==hid);hx0,hx1,hy0,hy1=xs.min(),xs.max(),ys.min(),ys.max()
B=cv2.imread(Z+'front_beauty.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255
G=cv2.imread(f'/home/claude/bm3/{src}.png').astype(np.float32)/255;S=cv2.imread(f'/home/claude/bm3/{src}_sil.png',0).astype(np.float32)/255
# GPT head: top and chin
col=S[:,470:550].max(1);gtop=int(np.where(col>0)[0].min())
w=[(S[y]>0).sum() for y in range(gtop,gtop+260)]
# chin = narrowest neck row after the widest (ears) row
yw=gtop+int(np.argmax(w[:140]));gchin=yw+int(np.argmin(w[yw-gtop:yw-gtop+120]))-12
sc=(hy1-hy0)/(gchin-gtop)
gx=int(np.mean(np.where(S[gtop+40]>0)[0]))
if len(sys.argv)>3: gtop,gchin,gx=map(int,sys.argv[3:6]);sc=(hy1-hy0)/(gchin-gtop)
HH=gchin-gtop
x0,x1,y0,y1=max(0,int(gx-HH*0.9)),int(gx+HH*0.9),max(0,gtop-10),int(gchin+HH*0.45)
crop=G[y0:y1,x0:x1];sil=S[y0:y1,x0:x1]
crop=cv2.resize(crop,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);sil=cv2.resize(sil,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
h,w_=sil.shape;yy=np.arange(h)[:,None]/sc+y0
fade=np.clip((gchin+HH*0.42-yy)/(HH*0.34),0,1)**1.5      # long, soft fade down the neck into the traps
a=np.clip(sil*fade,0,1);a=cv2.GaussianBlur(a,(0,0),1.0)[...,None]
# colour match to the render's body grey (neck/shoulder area)
ref=B[hy1:hy1+120,hx0-40:hx1+40];rm=ref[...,3]>.9;R=ref[...,:3][rm]
Cm=crop[sil>.9];crop=(crop-Cm.mean(0))/(Cm.std(0)+1e-6)*R.std(0)*0.9+R.mean(0)
crop=np.clip(crop,0,1)
# place: top of head to mannequin top, centred
cx=(hx0+hx1)//2;ox=int(cx-(gx-x0)*sc);oy=int(hy0-(gtop-y0)*sc)
# remove mannequin head first
hm=(ids==hid).astype(np.uint8);hm=cv2.dilate(hm,np.ones((3,3),np.uint8))
B[...,3]=np.where(hm>0,0,B[...,3])
# neck band: drop thin slivers of the render's neck that poke out beside the new neck
nb0=hy0;nb1=int(hy1+(hy1-hy0)*0.55)
band=(B[nb0:nb1,:,3]>.5).astype(np.uint8)
opn=cv2.morphologyEx(band,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
cut=(band>0)&(opn==0)&(np.abs(np.arange(band.shape[1])-(hx0+hx1)/2)>(hx1-hx0)*0.30)[None,:];B[nb0:nb1,:,3][cut]=0
B[nb0:nb1,:,3]=cv2.GaussianBlur(B[nb0:nb1,:,3],(0,0),0.8)
H,W=B.shape[:2];ya,yb=max(0,oy),min(H,oy+h);xa,xb=max(0,ox),min(W,ox+w_)
cs=crop[ya-oy:yb-oy,xa-ox:xb-ox];as_=a[ya-oy:yb-oy,xa-ox:xb-ox]
reg=B[ya:yb,xa:xb]
# below the head the new neck may only sit on the body: phased in over the upper neck so there is no shelf
bodyA=cv2.GaussianBlur(cv2.erode(reg[...,3],np.ones((3,3),np.uint8)),(0,0),1.2)[...,None]
r0=hy1+(hy1-hy0)*0.04;r1=hy1+(hy1-hy0)*0.16
wr=np.clip((np.arange(ya,yb)-r0)/(r1-r0),0,1)[:,None,None]
as_=as_*(1-wr)+np.minimum(as_,bodyA)*wr
reg[...,:3]=reg[...,:3]*reg[...,3:4]*(1-as_)+cs*as_
reg[...,3:4]=np.maximum(reg[...,3:4]*(1-as_)+as_, reg[...,3:4]*(1-as_)+as_)
reg[...,:3]=reg[...,:3]/np.maximum(reg[...,3:4],1e-4)
B[ya:yb,xa:xb]=reg
cv2.imwrite(O+'front_beauty.png',(np.clip(B,0,1)*255).astype(np.uint8))
print(tag,'scale',round(sc,3),gtop,gchin)
