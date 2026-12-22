# Builds the app's body map assets from the anatomy renders:
#   p3/img/bodymap/{front,back}.webp  base figure, transparent background, faint lines on every muscle
#   p3/img/bodymap/{front,back}_g.png group map: red channel = Keel muscle group number (BM_M order), 0 = none
import cv2,numpy as np,json,re,sys
Z='/home/claude/zout/';F='/home/claude/zface/lean2/';OUT='/home/claude/training-log/p3/img/bodymap/'
KEYS=['quads','hams','calves','shins','adductors','glutes','gmed','hipflex','abs','obliques','lowback','lats','upback','delts','cuff','chest','arms','grip','neck','itb','feet']
G={
 'delts':['Clavicular part of deltoid muscle','Acromial part of deltoid muscle','Scapular spinal part of deltoid muscle'],
 'chest':['Sternocostal head of pectoralis major muscle','Clavicular head of pectoralis major muscle','(Abdominal part of pectoralis major muscle)','Pectoralis minor muscle'],
 'arms':['Long head of biceps brachii','Short head of biceps brachii','Brachialis muscle','Coracobrachialis muscle','Long head of triceps brachii','Lateral head of triceps brachii','Medial head of triceps brachii','Anconeus muscle'],
 'grip':['Dorsal interossei muscles of hand','Abductor digiti minimi of hand','Abductor pollicis brevis','Transverse head of adductor pollicis','Oblique head of adductor pollicis','Lumbrical muscles of hand','Superficial head of flexor pollicis brevis','Deep head of flexor pollicis brevis','Flexor digiti minimi of hand','Opponens digiti minimi muscle of hand','Opponens pollicis muscle','Palmar interossei muscles','Deep head of pronator teres','Brachioradialis muscle','Palmaris longus muscle','Flexor carpi radialis','Humeral head of flexor carpi ulnaris','Ulnar head of flexor carpi ulnaris','Humero-ulnar head of flexor digitorum superficialis','Radial head of flexor digitorum superficialis','Superficial head of pronator teres','Flexor pollicis longus','Flexor digitorum profundus','Pronator quadratus','Extensor digitorum','Extensor carpi radialis longus','Extensor carpi radialis brevis','Humeral head of extensor carpi ulnaris','Ulnar head of extensor carpi ulnaris','Extensor digiti minimi','Abductor pollicis longus','Extensor pollicis longus','Extensor pollicis brevis','Extensor indicis'],
 'abs':['Transversus abdominis muscle','Rectus abdominis muscle','Linea alba','Pyramidalis muscle'],
 'obliques':['External intercostal muscles','External abdominal oblique muscle','Internal abdominal oblique muscle','Serratus anterior muscle'],
 'hipflex':['Iliopectineal arch','Iliacus muscle','Psoas major','Pectineus muscle','Sartorius muscle','Tensor fasciae latae muscle'],
 'quads':['Rectus femoris muscle','Vastus medialis muscle','Vastus lateralis muscle','Vastus intermedius muscle'],
 'adductors':['Gracilis muscle','Adductor longus','Adductor magnus','Adductor brevis'],
 'shins':['Tibialis anterior muscle','Extensor digitorum longus','Extensor hallucis longus','Fibularis longus muscle','Fibularis brevis muscle','Fibularis tertius muscle'],
 'calves':['Popliteus muscle','Soleus muscle','Medial head of gastrocnemius','Lateral head of gastrocnemius','Plantaris muscle','Calcaneal tendon','Flexor digitorum longus','Flexor hallucis longus'],
 'upback':['Descending part of trapezius muscle','Transverse part of trapezius muscle','Ascending part of trapezius muscle','Rhomboid major muscle','Rhomboid minor muscle','Levator scapulae muscle'],
 'cuff':['Infraspinatus muscle','Teres minor muscle','Teres major muscle','Supraspinatus muscle'],
 'lats':['Serratus posterior inferior muscle','Latissimus dorsi muscle'],
 'lowback':['Rotatores','Iliocostalis lumborum muscle','Longissimus thoracis muscle','Spinalis thoracis muscle','Multifidus muscle','Quadratus lumborum muscle','Iliocostalis thoracis muscle'],
 'gmed':['Gluteus medius muscle','Gluteus minimus muscle'],
 'glutes':['Piriformis muscle','Obturator internus','Gluteus maximus muscle'],
 'neck':['Platysma','Sternocleidomastoid muscle','Splenius colli muscle','Splenius capitis muscle','Longus colli muscle'],
 'itb':['Iliotibial tract'],
 'feet':['Tendon of extensor digitorum longus','Dorsal interossei muscles of foot','Flexor digitorum brevis','Extensor digitorum brevis','Abductor digiti minimi of foot','Extensor hallucis brevis','Abductor hallucis','Oblique head of adductor hallucis','Transverse head of adductor hallucis','Quadratus plantae muscle','Flexor digiti minimi of foot','Medial head of flexor hallucis brevis','Lateral head of flexor hallucis brevis','(Opponens digiti minimi muscle of foot)','Plantar interossei muscles','Lumbrical muscles of foot'],
 'hams':['Long head of biceps femoris','Short head of biceps femoris','Semitendinosus muscle','Semimembranosus muscle'],
}
idx={int(k):re.sub(r'\.(l|r)$','',v) for k,v in json.load(open(Z+'index.json')).items()}
name2g={n:KEYS.index(g)+1 for g,ns in G.items() for n in ns}
def load(v):
    b=cv2.imread(F+f'{v}_beauty.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255
    I=cv2.imread(Z+f'{v}_index.png',cv2.IMREAD_UNCHANGED);ids=I[...,2].astype(int)+I[...,1].astype(int)*256;ids[I[...,3]<128]=0
    # the face composite changes the head's alpha: keep ids only where the body is
    # dark gaps in the neck: paint over
    lum=cv2.cvtColor(b[...,:3],cv2.COLOR_BGR2GRAY);dk=((lum<0.22)&(b[...,3]>0.5)).astype(np.uint8);dk[int(b.shape[0]*.24):]=0
    if dk.any():
        c8=(np.clip(b[...,:3],0,1)*255).astype(np.uint8);b[...,:3]=cv2.inpaint(c8,cv2.dilate(dk,np.ones((5,5),np.uint8)),9,cv2.INPAINT_TELEA)/255.
    # faint line on every muscle edge
    e=np.zeros(ids.shape,bool);e[1:]|=ids[1:]!=ids[:-1];e[:,1:]|=ids[:,1:]!=ids[:,:-1];e&=(ids>0)
    hid=[k for k,n in idx.items() if n=='Head'];e&=~cv2.dilate(np.isin(ids,hid).astype(np.uint8),np.ones((7,7),np.uint8)).astype(bool)
    e[:int(e.shape[0]*.205)]=False   # no lines on the new neck
    ef=cv2.GaussianBlur(e.astype(np.float32),(0,0),.6)[...,None]
    b[...,:3]=b[...,:3]*(1-ef*.14)+ef*.14*np.array([1,1,1.0])
    gm=np.zeros(ids.shape,np.uint8)
    for k,n in idx.items():
        g=name2g.get(n)
        if g: gm[ids==k]=g
    # the 3D model wraps some muscles in a sheet that hides them: give that area to the muscle underneath
    H,W=gm.shape;cx=W/2;yy,xx=np.mgrid[0:H,0:W];dx=np.abs(xx-cx)
    if v=='front':   # six-pack sits under the oblique sheath: centre band from ribs to pubis
        t=np.clip((yy-560)/(1010-560),0,1);band=(yy>=560)&(yy<=1010)&(dx<100-45*t)
        gm[band&(gm==KEYS.index('obliques')+1)]=KEYS.index('abs')+1
    else:            # lower back sits under the lats' fascia: centre band above the pelvis
        t=np.clip((yy-640)/(880-640),0,1);band=(yy>=640)&(yy<=880)&(dx<55+55*t)
        gm[band&(gm==KEYS.index('lats')+1)]=KEYS.index('lowback')+1
    # joint zones for the niggle picker (green channel): 1 knee, 2 ankle, 3 Achilles, 4 back of knee
    jm=np.zeros(ids.shape,np.uint8);al=b[...,3]>.5
    def ids_of(n):return [k for k,x in idx.items() if x==n]
    P=JOINTS[v]
    for code,cx_,cy_,r in P:
        cv2.circle(jm,(int(cx_),int(cy_)),int(r),int(code),-1)
    jm[~al]=0
    if v=='back':
        act=np.isin(ids,ids_of('Calcaneal tendon'))&al;act[:1680]=False;jm[act]=3
    return b,gm,jm
# joint centres from the anatomy: kneecaps on the front, ankles where shin meets foot; back of knee level with the kneecaps
def _cent(v,names,side):
    I=cv2.imread(Z+f'{v}_index.png',cv2.IMREAD_UNCHANGED);ids=I[...,2].astype(int)+I[...,1].astype(int)*256;ids[I[...,3]<128]=0
    ks=[k for k,x in idx.items() if x in names];m=np.isin(ids,ks);W=m.shape[1]
    m[:, :W//2]&=(side=='L');m[:, W//2:]&=(side=='R');ys,xs=np.where(m);return xs.mean(),ys.mean(),ys.min(),ys.max(),xs.min(),xs.max()
JOINTS={'front':[],'back':[]}
for sd in 'LR':
    x,y,y0_,y1_,x0_,x1_=_cent('front',['Patella'],sd);r=max(x1_-x0_,y1_-y0_)/2+6
    JOINTS['front'].append((1,x,y,r));JOINTS['back'].append((4,1000-x,y+6,r*0.9))
    fx,fy,fy0,_,_,_=_cent('front',G['feet'],sd);tx,_,_,ty1,_,_=_cent('front',['Tibia','Fibula'],sd)
    JOINTS['front'].append((2,(fx+tx)/2,fy0-4,20))
print(JOINTS)
bf,gf,jf=load('front');bb,gb,jb=load('back')
al=np.maximum(bf[...,3],bb[...,3]);ys,xs=np.where(al>.05)
y0,y1,x0,x1=max(0,ys.min()-6),ys.max()+6,max(0,xs.min()-6),xs.max()+6
for v,b,g,j in (('front',bf,gf,jf),('back',bb,gb,jb)):
    b=b[y0:y1,x0:x1];g=g[y0:y1,x0:x1];j=j[y0:y1,x0:x1]
    # the neck under the new head has no anatomy ids: give the bare neck (narrowest part, down to the shoulders) to 'neck'
    al=b[...,3]>.5;wid=al.sum(1);yn=150+int(np.argmin(np.where(wid[150:330]>0,wid[150:330],9999)))
    rows=np.zeros_like(al);rows[yn-(28 if v=='front' else 75):345]=True
    g=g.copy();g[rows&al&(g==0)]=KEYS.index('neck')+1
    cv2.imwrite(OUT+f'{v}.webp',(np.clip(b,0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90])
    cv2.imwrite(OUT+f'{v}_g.png',np.dstack([np.zeros_like(g),j,g]))  # BGR: red = group
    present=sorted(set(np.unique(g))-{0});print(v,b.shape,[KEYS[i-1] for i in present])
