import cv2,numpy as np,json,re,base64
import sys
D=sys.argv[1] if len(sys.argv)>1 else '/home/claude/zout/'
OUT=sys.argv[2] if len(sys.argv)>2 else '/home/claude/zout/site/index.html'
idx={int(k):re.sub(r'\.(l|r)$','',v) for k,v in json.load(open(D+'index.json')).items()}
def hexc(h):h=h.lstrip('#');return np.array([int(h[4:6],16),int(h[2:4],16),int(h[0:2],16)],np.float32)/255
PINK,AMB,BLUE='#FF4FB4','#F2B84B','#7C88FF'
def gmask(ids,names):
    ks=[k for k,n in idx.items() if n in names];return np.isin(ids,ks)
def edges(m):
    e=np.zeros(m.shape,bool);e[1:]|=m[1:]!=m[:-1];e[:,1:]|=m[:,1:]!=m[:,:-1];return e
def comp(view,mode,groups):
    b=cv2.imread(D+f'{view}_beauty.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255;I=cv2.imread(D+f'{view}_index.png',cv2.IMREAD_UNCHANGED);ids=I[...,2].astype(int)+I[...,1].astype(int)*256;ids[I[...,3]<128]=0
    # fill small holes (e.g. neck notch) so background never shows through the body
    a8=(b[...,3]*255).astype(np.uint8);closed=cv2.morphologyEx(a8,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    closed2=cv2.morphologyEx(a8,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8));closed2[int(a8.shape[0]*.24):]=0;closed=np.maximum(closed,closed2)
    hole=((closed>128)&(a8<128)).astype(np.uint8)
    if hole.any():
        c8=(b[...,:3]*255).astype(np.uint8);c8=cv2.inpaint(c8,cv2.dilate(hole,np.ones((3,3),np.uint8)),7,cv2.INPAINT_TELEA)
        b[...,:3]=c8/255.;b[...,3]=np.maximum(b[...,3],closed/255.)
    # dark gaps in the neck and under the chin (inside of the model showing): paint over with surrounding grey
    lum0=cv2.cvtColor(b[...,:3].astype(np.float32),cv2.COLOR_BGR2GRAY);dk=((lum0<0.22)&(b[...,3]>0.5)).astype(np.uint8);dk[int(b.shape[0]*.24):]=0
    if dk.any():
        c8=(np.clip(b[...,:3],0,1)*255).astype(np.uint8);b[...,:3]=cv2.inpaint(c8,cv2.dilate(dk,np.ones((5,5),np.uint8)),9,cv2.INPAINT_TELEA)/255.
    ys0,xs0=np.where(b[...,3]>.05);x0=max(0,xs0.min()-14);x1=min(b.shape[1],xs0.max()+14);y0=max(0,ys0.min()-10);y1=min(b.shape[0],ys0.max()+10)
    b=b[y0:y1,x0:x1];ids=ids[y0:y1,x0:x1]
    rgb=b[...,:3];al=b[...,3:4];h,w=ids.shape
    lum=cv2.cvtColor(rgb,cv2.COLOR_BGR2GRAY)[...,None]
    out=rgb.copy()
    # faint anatomy lines everywhere
    ea=edges(ids)&(ids>0);ea=cv2.GaussianBlur(ea.astype(np.float32),(0,0),.6)[...,None]
    lc=np.array([1,1,1.0]) if mode=='dark' else np.array([.15,.17,.2])
    out=out*(1-ea*(.16 if mode=='dark' else .14))+lc*ea*(.16 if mode=='dark' else .14)
    anchors={}
    for name,(names,col,a) in groups.items():
        m=gmask(ids,names);c=hexc(col)
        mf=cv2.GaussianBlur(m.astype(np.float32),(0,0),.8)[...,None]
        tint=np.clip(c*(0.30+1.1*lum),0,1)
        out=out*(1-mf*a)+tint*(mf*a)
        e=edges(m)&(ids>0)|(edges(m)&m);e=cv2.dilate(e.astype(np.uint8),np.ones((2,2),np.uint8)).astype(np.float32)
        e=cv2.GaussianBlur(e,(0,0),.7)[...,None]
        out=out*(1-e*.95)+c*e*.95
        ys,xs=np.where(m&(np.arange(w)[None,:]<w//2)) ;ys2,xs2=np.where(m&(np.arange(w)[None,:]>=w//2))
        anchors[name]=((int(xs.mean()),int(ys.mean())) if len(xs) else None,(int(xs2.mean()),int(ys2.mean())) if len(xs2) else None)
    bg=np.array([9,11,14])/255. if mode=='dark' else np.array([244,242,240])/255.
    img=out*al+bg*(1-al)
    _,buf=cv2.imencode('.jpg',(np.clip(img,0,1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88])
    return 'data:image/jpeg;base64,'+base64.b64encode(buf).decode(),anchors,(w,h)
HIPF=['Psoas major','Iliacus muscle','Pectineus muscle']
CORE=['Rectus abdominis muscle','External abdominal oblique muscle']
HAMS=['Long head of biceps femoris','Short head of biceps femoris','Semitendinosus muscle','Semimembranosus muscle']
GLUT=['Gluteus maximus muscle','Gluteus medius muscle']
SCREENS=[
 ('Map, front','front','Hip flexors: none in 4 weeks','Last 4 weeks › · Strength ›',
  {'Hip flexors':(HIPF,PINK,.42),'Core':(CORE,AMB,.26)},
  [('R','Hip flexors','0','sets','Neglected',PINK,'Hip flexors'),('L','Core','6','sets','Light',AMB,'Core')]),
 ('Map, back','back','Hamstrings: none in 4 weeks','Last 4 weeks › · Strength ›',
  {'Hamstrings':(HAMS,PINK,.42),'Glutes':(GLUT,AMB,.26)},
  [('R','Hamstrings','0','sets','Neglected',PINK,'Hamstrings'),('L','Glutes','5','sets','Light',AMB,'Glutes')]),
 ('Rehab, knee','front','Knee rehab: today works','Week 2 of 6 › · Set by Evan ›',
  {'VMO':(['Vastus medialis muscle'],PINK,.42),'RF':(['Rectus femoris muscle'],BLUE,.3),'VL':(['Vastus lateralis muscle'],BLUE,.3)},
  [('R','Vastus medialis','Main','','Inner quad',PINK,'VMO'),('L','Rectus femoris','Also','','Front of thigh',BLUE,'RF'),('L','Vastus lateralis','Also','','Outer quad',BLUE,'VL')]),
]
def phone(title,view,head,meta,groups,cards,mode):
    src,anc,(w,h)=comp(view,mode,groups);dark=mode=='dark'
    tx='#EEF2F6' if dark else '#15181C';mu='#8D97A3' if dark else '#626B75'
    card='rgba(18,22,30,.86)' if dark else 'rgba(255,255,255,.94)';cs='rgba(255,255,255,.08)' if dark else 'rgba(0,0,0,.08)'
    svg=[];ys={'L':[],'R':[]}
    for side,nm,big,unit,word,col,g in cards:
        a=anc[g][1] if side=='R' else anc[g][0]
        cw,ch=206,128;x=-214 if side=='L' else w+10
        cy=a[1]
        while any(abs(cy-o)<ch+16 for o in ys[side]): cy+=ch+16
        ys[side].append(cy);y=cy-ch/2;ex=x+cw if side=='L' else x
        svg.append(f'<path d="M{ex},{cy} L{ex+(14 if side=="L" else -14)},{cy} L{a[0]},{a[1]}" stroke="{col}" stroke-opacity=".8" stroke-width="2.4" fill="none"/><circle cx="{a[0]}" cy="{a[1]}" r="7" fill="{col}" stroke="{"#0b0f14" if dark else "#fff"}" stroke-width="3"/>')
        svg.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="24" fill="{card}" stroke="{cs}" stroke-width="2"/>')
        svg.append(f'<text x="{x+18}" y="{y+34}" font-size="21" fill="{mu}" font-weight="500">{nm} ›</text>')
        svg.append(f'<text x="{x+18}" y="{y+78}" font-size="40" font-weight="650" fill="{tx}">{big}<tspan font-size="24" font-weight="500" fill="{mu}" dx="6">{unit}</tspan></text>')
        svg.append(f'<text x="{x+18}" y="{y+110}" font-size="21" font-weight="650" fill="{col}">{word}</text>')
    bgc='#0E0B09' if dark else '#F0F2F4'
    fr='on' if view=='front' else '';bk='on' if view=='back' else ''
    return f'''<div class="ph" style="--bg:{bgc};--tx:{tx};--mu:{mu}"><div class="top"><div><div class="cap">Body map</div><div class="hd">{head}</div></div><div class="sw"><span class="{fr}">Front</span><span class="{bk}">Back</span></div></div>
<div class="meta">{meta}</div><svg viewBox="-218 0 {w+436} {h}" class="fig"><image href="{src}" x="0" y="0" width="{w}" height="{h}"/>{''.join(svg)}</svg></div>'''
rows=''
for s in SCREENS:
    rows+=f'<h2>{s[0]}</h2><div class="row">'+''.join(f'<div class="col"><div class="lbl">{m.title()}</div>{phone(*s,m)}</div>' for m in ['dark','light'])+'</div>'
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Keel body map: real anatomy test</title>
<style>body{{margin:0;background:#0d0f13;color:#e9ecf1;font:14px/1.45 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;padding:24px 16px 48px}}
h1{{font-size:22px;margin:0 0 6px}}.intro{{color:#9aa1ad;max-width:820px;margin:0}}h2{{font-size:13px;text-transform:uppercase;letter-spacing:.06em;color:#c9ced6;margin:28px 0 10px}}
.row{{display:flex;flex-wrap:wrap;gap:16px}}.col{{width:360px}}.lbl{{font-size:12px;color:#9aa1ad;margin:0 0 6px}}
.ph{{width:360px;box-sizing:border-box;border-radius:22px;padding:16px 14px 10px;background:var(--bg);color:var(--tx);box-shadow:0 0 0 1px rgba(255,255,255,.07)}}
.top{{display:flex;justify-content:space-between;align-items:flex-start;gap:10px}}.cap{{font-size:10.5px;letter-spacing:.09em;text-transform:uppercase;color:var(--mu);font-weight:600}}
.hd{{font-weight:600;font-size:15px;margin-top:2px}}.sw{{display:flex;border-radius:10px;padding:2px;background:color-mix(in srgb,var(--tx) 8%,transparent)}}
.sw span{{font-size:12px;padding:5px 10px;border-radius:8px;color:var(--mu)}}.sw span.on{{background:color-mix(in srgb,var(--tx) 14%,transparent);color:var(--tx);font-weight:600}}
.meta{{font-size:12px;color:var(--mu);margin:6px 0 0}}.fig{{width:100%;display:block;font-family:Inter,system-ui,sans-serif}}.foot{{color:#7d8591;font-size:12px;margin-top:30px}}</style></head><body>
<h1>Body map: real anatomy, our own render</h1>
<p class="intro">Rendered here from the open Z-Anatomy model. Every line is the true edge of a named muscle, not a drawing. Colour is toned down: a soft tint plus a crisp outline only on the muscles that matter, with faint lines showing the rest. The rehab screen shows how a physio or S&amp;C coach picks exact muscles by name.</p>
{rows}<p class="foot">Anatomy model: Z-Anatomy, the libre 3D atlas of anatomy (CC BY-SA 4.0), based on BodyParts3D, The Database Center for Life Science (CC BY-SA 2.1 JP).</p></body></html>'''
open(OUT,'w').write(html);print(len(html))
