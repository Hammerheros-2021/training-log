# Fix 132: niggle picker and mobility figure on the anatomy render; taps give the right muscle, side and joint
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kqharness import *
OUT=sys.argv[1] if len(sys.argv)>1 else None
fails=[]
def ok(c,m):
    print(('ok   ' if c else 'FAIL ')+m);c or fails.append(m)
# a point on the screen for key k (muscle or joint) on view v, in half h ('a' left of image, 'b' right)
PT="""((v,k,h)=>{const o=BM3_IMG[v];const cv=document.querySelector(`canvas[data-p3bp3=${v}]`);const xs=[],ys=[];
 for(let y=0;y<o.h;y+=2)for(let x=(h==='a'?0:Math.ceil(o.w/2));x<(h==='a'?Math.floor(o.w/2):o.w);x+=2){const q=(y*o.w+x)*4;if(p3bp3Key(o.gd[q],o.gd[q+1])===k){xs.push(x);ys.push(y)}}
 if(!xs.length)return null;const i=Math.floor(xs.length/2);const srt=xs.map((x,j)=>[x,ys[j]]).sort((a,b)=>a[1]-b[1]||a[0]-b[0]);const [x,y]=srt[i];
 cv.scrollIntoView({block:'center'});const r=cv.getBoundingClientRect();return [r.left+(x+.5)/o.w*r.width,r.top+(y+.5)/o.h*r.height]})"""
CASES=[('front','quads','a','Quad','Right'),('front','quads','b','Quad','Left'),('back','hams','a','Hamstring','Left'),('back','hams','b','Hamstring','Right'),
 ('front','knee','b','Knee','Left'),('front','ankle','a','Ankle','Right'),('back','achilles','a','Achilles','Left'),('back','bknee','b','Knee','Right'),
 ('front','feet','a','Foot','Right'),('back','itb','b','IT band','Right'),('front','neck','a','Neck / upper back','Both'),('front','abs','b','Abs','Both'),('back','cuff','a','Shoulder','Left')]
with browser() as b:
    for look in LOOKS:
        a=App(b,390,844).open();a.ev(SAMPLE);set_look(a,look);a.wait(400)
        a.ev("(()=>{P3NG={area:null,side:'Left',pain:3,note:''};p3NgSheet();return 1})()");a.wait(1500)
        ok(a.js("document.querySelectorAll('canvas[data-p3bp3]').length")==2,f'{look}: picker draws front and back')
        for v,k,h,area,side in CASES:
            a.ev("(()=>{P3NG={area:null,side:'Left',pain:3,note:''};p3NgSheet();return 1})()");a.wait(700)
            pt=a.ev(f"({PT})('{v}','{k}','{h}')")
            if not pt:ok(False,f'{look}: no point for {k}');continue
            a.pg.mouse.click(pt[0],pt[1]);a.wait(500)
            got=a.ev("(()=>[P3NG.area,P3NG.side])()");ok(got==[area,side],f'{look}: tap {v} {k} -> {got}')
        # pick right hamstring at 7/10 and check the canvas shows red on that side only
        a.ev("(()=>{P3NG={area:'Hamstring',side:'Right',pain:7,note:'',m:'hams'};p3NgSheet();return 1})()");a.wait(1200)
        red=a.ev("""(()=>{const cv=document.querySelector('canvas[data-p3bp3=back]');const d=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;const o=BM3_IMG.back;let L=0,R=0;
          for(let y=0;y<o.h;y+=4)for(let x=0;x<o.w;x+=4){const q=(y*o.w+x)*4;if(o.gd[q]!==BM3_KEYS.indexOf('hams')+1||o.gd[q+1])continue;const r=d[q],g=d[q+1];if(r>g+40){if(x<o.w/2)L++;else R++}}return [L,R]})()""")
        ok(red[1]>200 and red[0]<20,f'{look}: right hamstring tinted on the right only (left {red[0]}, right {red[1]})')
        if OUT:
            a.js("document.querySelector('.p3bp3').scrollIntoView({block:'start'})");a.wait(300);a.pg.screenshot(path=f'{OUT}/pick_{look}.png')
        a.ev("(()=>{p1Sheet(null);return 1})()");a.wait(300)
        # mobility figure
        a.ev("(()=>{const d=document.createElement('div');d.id='mobT';d.innerHTML=kqMobBody(['hips','ankles','upperback']);document.body.prepend(d);return 1})()");a.wait(1500)
        gr=a.ev("""(()=>{let n=0;document.querySelectorAll('#mobT canvas').forEach(cv=>{const d=cv.getContext('2d').getImageData(0,0,cv.width,cv.height).data;for(let p=0;p<d.length;p+=4)if(d[p+1]>d[p]+40&&d[p+3]>200)n++});return n})()""")
        ok(gr>300,f'{look}: mobility figure tints worked areas green ({gr})')
        ok(not a.errors,f'{look}: no page errors {a.errors[:2]}');a.close()
print(f"{len(fails)} fail(s)");sys.exit(1 if fails else 0)
