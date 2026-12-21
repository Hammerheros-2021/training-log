# Builds the app's body map assets from the anatomy renders:
#   p3/img/bodymap/{front,back}.webp  base figure, transparent background, faint lines on every muscle
#   p3/img/bodymap/{front,back}_g.png group map: red channel = Keel muscle group number (BM_M order), 0 = none
import cv2,numpy as np,json,re,sys
Z='/home/claude/zout/';F='/home/claude/zface/lean2/';OUT='/home/claude/training-log/p3/img/bodymap/'
KEYS=['quads','hams','calves','shins','adductors','glutes','gmed','hipflex','abs','obliques','lowback','lats','upback','delts','cuff','chest','arms','grip']
G={
 'delts':['Clavicular part of deltoid muscle','Acromial part of deltoid muscle','Scapular spinal part of deltoid muscle'],
 'chest':['Sternocostal head of pectoralis major muscle','Clavicular head of pectoralis major muscle','(Abdominal part of pectoralis major muscle)','Pectoralis minor muscle'],
 'arms':['Long head of biceps brachii','Short head of biceps brachii','Brachialis muscle','Coracobrachialis muscle','Long head of triceps brachii','Lateral head of triceps brachii','Medial head of triceps brachii','Anconeus muscle'],
 'grip':['Brachioradialis muscle','Palmaris longus muscle','Flexor carpi radialis','Humeral head of flexor carpi ulnaris','Ulnar head of flexor carpi ulnaris','Humero-ulnar head of flexor digitorum superficialis','Radial head of flexor digitorum superficialis','Superficial head of pronator teres','Flexor pollicis longus','Flexor digitorum profundus','Pronator quadratus','Extensor digitorum','Extensor carpi radialis longus','Extensor carpi radialis brevis','Humeral head of extensor carpi ulnaris','Ulnar head of extensor carpi ulnaris','Extensor digiti minimi','Abductor pollicis longus','Extensor pollicis longus','Extensor pollicis brevis','Extensor indicis'],
 'abs':['Rectus abdominis muscle','Linea alba','Pyramidalis muscle'],
 'obliques':['External abdominal oblique muscle','Internal abdominal oblique muscle','Serratus anterior muscle'],
 'hipflex':['Iliacus muscle','Psoas major','Pectineus muscle','Sartorius muscle','Tensor fasciae latae muscle'],
 'quads':['Rectus femoris muscle','Vastus medialis muscle','Vastus lateralis muscle','Vastus intermedius muscle'],
 'adductors':['Gracilis muscle','Adductor longus','Adductor magnus','Adductor brevis'],
 'shins':['Tibialis anterior muscle','Extensor digitorum longus','Extensor hallucis longus','Fibularis longus muscle','Fibularis brevis muscle','Fibularis tertius muscle'],
 'calves':['Soleus muscle','Medial head of gastrocnemius','Lateral head of gastrocnemius','Plantaris muscle','Calcaneal tendon','Flexor digitorum longus','Flexor hallucis longus'],
 'upback':['Descending part of trapezius muscle','Transverse part of trapezius muscle','Ascending part of trapezius muscle','Rhomboid major muscle','Rhomboid minor muscle','Levator scapulae muscle'],
 'cuff':['Infraspinatus muscle','Teres minor muscle','Teres major muscle','Supraspinatus muscle'],
 'lats':['Latissimus dorsi muscle'],
 'lowback':['Iliocostalis lumborum muscle','Longissimus thoracis muscle','Spinalis thoracis muscle','Multifidus muscle','Quadratus lumborum muscle','Iliocostalis thoracis muscle'],
 'gmed':['Gluteus medius muscle','Gluteus minimus muscle'],
 'glutes':['Gluteus maximus muscle'],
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
    hid=[k for k,n in idx.items() if n=='Head'];e&=~np.isin(ids,hid)
    ef=cv2.GaussianBlur(e.astype(np.float32),(0,0),.6)[...,None]
    b[...,:3]=b[...,:3]*(1-ef*.14)+ef*.14*np.array([1,1,1.0])
    gm=np.zeros(ids.shape,np.uint8)
    for k,n in idx.items():
        g=name2g.get(n)
        if g: gm[ids==k]=g
    return b,gm
bf,gf=load('front');bb,gb=load('back')
al=np.maximum(bf[...,3],bb[...,3]);ys,xs=np.where(al>.05)
y0,y1,x0,x1=max(0,ys.min()-6),ys.max()+6,max(0,xs.min()-6),xs.max()+6
for v,b,g in (('front',bf,gf),('back',bb,gb)):
    b=b[y0:y1,x0:x1];g=g[y0:y1,x0:x1]
    cv2.imwrite(OUT+f'{v}.webp',(np.clip(b,0,1)*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90])
    cv2.imwrite(OUT+f'{v}_g.png',np.dstack([np.zeros_like(g),np.zeros_like(g),g]))  # BGR: red = group
    present=sorted(set(np.unique(g))-{0});print(v,b.shape,[KEYS[i-1] for i in present])
