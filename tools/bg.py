"""배경(타일맵) 그림의 글자 교체"""
import sys; sys.path.insert(0,'work')
from ed import *
import cv2
class BG:
    def __init__(s,n,d='2d',pal_=None,scr_=None,g=None):
        s.n=n; s.d=d; s.gf=g or cgf(d,n); s.cg=CG(rd(s.gf)); s.pal=np.array(pal(rd(pal_ or findpal(d,n))),float)
        e='.CNSC' if os.path.exists(R+d+'/'+n+'.CNSC') else '.NSCR'; s.sf=scr_ or d+'/'+n+e; s.sd=bytearray(rd(s.sf))
        i=max(s.sd.find(b'NRCS'),s.sd.find(b'SCRN')); k=s.sd.find(b'NRCS',0x10); s.W=int.from_bytes(s.sd[k+8:k+10],'little'); s.H=int.from_bytes(s.sd[k+10:k+12],'little'); s.o=k+0x14
        s.img=s.render(); s.org=s.img.copy()
    def ent(s,x,y): p=s.o+2*(y*(s.W//8)+x); return int.from_bytes(s.sd[p:p+2],'little'),p
    def tpix(s,e):
        t=np.array(s.cg.tile(e&1023) if (e&1023)<s.cg.n//s.cg.ts else [0]*64).reshape(8,8)
        if e&0x400:t=t[:,::-1]
        if e&0x800:t=t[::-1]
        return t
    def pl(s,e): p=e>>12; return s.pal[:256] if s.cg.b8 and len(s.pal)<=256 else s.pal[p*256:p*256+256] if s.cg.b8 else s.pal[p*16:p*16+16]
    def render(s):
        I=np.zeros((s.H,s.W,3))
        for y in range(s.H//8):
            for x in range(s.W//8): e,_=s.ent(x,y); I[y*8:y*8+8,x*8:x*8+8]=s.pl(e)[s.tpix(e)]
        return I
    def commit(s):
        nt=s.cg.n//s.cg.ts; E={}; T=[]; 
        def key(a): return a.astype(np.uint8).tobytes()
        ents=[]; 
        ch=(np.abs(s.img-s.org).sum(2)>0)
        use={}
        for y in range(s.H//8):
            for x in range(s.W//8):
                e,p=s.ent(x,y); b=ch[y*8:y*8+8,x*8:x*8+8]
                if b.any():
                    px=s.img[y*8:y*8+8,x*8:x*8+8].reshape(-1,3); best=None
                    for q in ([e>>12] if s.cg.b8 else range(min(16,len(s.pal)//16))):
                        P=s.pl(q<<12); D=((px[:,None]-P[None])**2).sum(2); D[:,0]=1e9; m=D.argmin(1); er=D.min(1).sum()+(0 if q==e>>12 else 300)
                        if best is None or er<best[0]: best=(er,q,m.reshape(8,8))
                    ents.append((p,best[1],best[2]))
                else: ents.append((p,e,None)); use[e&1023]=use.get(e&1023,0)+1
        free=[t for t in range(1 if not s.cg.b8 else 0,nt) if t not in use]
        # 안 쓰던 원본 타일 중 실제로 이 화면이 쓰던 것부터 사용
        was={s.ent(x,y)[0]&1023 for y in range(s.H//8) for x in range(s.W//8)}
        free=[t for t in free if t in was]+[t for t in free if t not in was]; have={}; n=0
        for p,q,t in ents:
            if t is None: continue
            f=None
            for fl,a in ((0,t),(0x400,t[:,::-1]),(0x800,t[::-1]),(0xc00,t[::-1,::-1])):
                if key(a) in have: f=have[key(a)]|fl; break
            if f is None:
                if not free: print('타일부족',s.n); break
                i=free.pop(0); n+=1; have[key(t)]=i; f=i
                for j,v in enumerate(t.reshape(-1).tolist()): s.puttile(i,j,v)
            v=f|(q<<12); s.sd[p:p+2]=v.to_bytes(2,'little')
        print(s.n,'새 타일',n,'남은',len(free),'원래 안쓰던 타일 사용',sum(1 for i in have.values() if i not in was))
    def puttile(s,i,j,v):
        c=s.cg
        if c.b8: c.d[c.o+i*64+j]=v
        else: q=c.o+i*32+j//2; c.d[q]=(c.d[q]&(0xf0 if j%2==0 else 0x0f))|(v<<(4*(j%2)))
    def save(s,OUT='work/new/'):
        os.makedirs(OUT+s.d,exist_ok=True)
        for f,b in((s.gf,bytes(s.cg.d)),(s.sf,bytes(s.sd))):
            raw=open(R+f,'rb').read(); open(OUT+f,'wb').write(lz(b) if raw[:1]==b'\x10' and raw[:4] not in(b'RGCN',b'RCSN') else b)
    # 그리기
    def erase(s,box,mask,fill=None,grow=1,rad=3):
        x0,y0,x1,y1=box; m=np.zeros((s.H,s.W),np.uint8); sub=s.img[y0:y1,x0:x1]; m[y0:y1,x0:x1]=mask(sub)
        m=cv2.dilate(m,np.ones((2*grow+1,)*2,np.uint8)) if grow else m; k=np.zeros_like(m); k[y0:y1,x0:x1]=m[y0:y1,x0:x1]
        if fill is not None: s.img[k>0]=fill
        else: s.img=np.where(k[...,None]>0,cv2.inpaint(s.img.astype(np.uint8),k,rad,cv2.INPAINT_TELEA).astype(float),s.img)
    def text(s,t,f,sz,x,y,fill=(255,255,255),out=(0,0,0),ow=1,ow2=0,align='l',maxw=None,maxh=None,soft=0,grad=None):
        """y = 글자 세로 중심"""
        a=cover(t,f,sz,maxw=maxw,maxh=maxh); r=ow+ow2+soft; P=np.pad(a,r); O=dil(P,ow); h,w=P.shape
        x0={'l':x-r,'c':x-w//2,'r':x-w+r}[align]; y0=int(round(y-h/2))
        S=dil(P,ow+soft) if soft else None
        for j in range(h):
            for i in range(w):
                X,Y=x0+i,y0+j
                if not(0<=X<s.W and 0<=Y<s.H): continue
                b=s.img[Y,X]; 
                if soft: b=b*(1-S[j,i]*.5)+np.array(out,float)*S[j,i]*.5
                o=min(1,O[j,i]*1.2); b=b*(1-o)+np.array(out,float)*o; c=P[j,i]; fc=np.array(grad((j-r)/max(1,h-2*r-1)) if grad else fill,float)
                s.img[Y,X]=b*(1-c)+fc*c
        return x0+w-r
def wht(a): return (a.min(2)>165)&(a.max(2)-a.min(2)<45)
def org(a): return (a[...,0]>120)&(a[...,2]<90)
