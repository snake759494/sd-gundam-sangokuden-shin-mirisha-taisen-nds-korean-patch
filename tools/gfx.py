import struct,glob,os,sys
from PIL import Image
R='work/ext/'
def unlz(d):
    if d[0]!=0x10: return d
    n=d[1]|d[2]<<8|d[3]<<16; o=bytearray(); p=4
    while len(o)<n:
        f=d[p];p+=1
        for i in range(8):
            if len(o)>=n: break
            if f&(0x80>>i):
                a,b=d[p],d[p+1];p+=2; l=(a>>4)+3; q=((a&15)<<8|b)+1
                for _ in range(l): o.append(o[-q])
            else: o.append(d[p]);p+=1
    return bytes(o)
def lz(d):
    """LZ10, VRAM 안전(거리>=2)"""
    n=len(d); o=bytearray(struct.pack('<I',n<<8|0x10)); T={}; i=0
    def add(i):
        if i+3<=n: T.setdefault(d[i:i+3],[]).append(i)
    while i<n:
        fp=len(o); o.append(0)
        for b in range(8):
            if i>=n: break
            bl=0;bq=0
            for q in reversed(T.get(d[i:i+3],[])[-60:]):
                if i-q>4096: break
                if i-q<2: continue
                l=3
                while l<18 and i+l<n and d[q+l]==d[i+l]: l+=1
                if l>bl: bl=l;bq=i-q
                if l==18: break
            if bl>=3:
                o[fp]|=0x80>>b; o+=bytes([(bl-3)<<4|(bq-1)>>8,(bq-1)&255])
                for k in range(bl): add(i+k)
                i+=bl
            else: o.append(d[i]); add(i); i+=1
    while len(o)%4: o.append(0)
    return bytes(o)
def rd(n): return unlz(open(R+n,'rb').read())
def sec(d,tag):
    p=struct.unpack_from('<H',d,12)[0]
    for _ in range(struct.unpack_from('<H',d,14)[0]):
        if d[p:p+4]==tag: return p
        p+=struct.unpack_from('<I',d,p+4)[0]
def pal(d):
    p=sec(d,b'TTLP'); n=struct.unpack_from('<I',d,p+16)[0]; o=p+8+struct.unpack_from('<I',d,p+20)[0]
    n=min(n,len(d)-o) if n else len(d)-o
    v=struct.unpack_from(f'<{n//2}H',d,o); bpp=struct.unpack_from('<I',d,p+8)[0]
    return [((c&31)*255//31,(c>>5&31)*255//31,(c>>10&31)*255//31) for c in v]
class CG:
    def __init__(s,d):
        s.d=bytearray(d); p=sec(d,b'RAHC'); s.h,s.w,s.bpp,_,s.map,s.fl,s.n,s.o=struct.unpack_from('<HHIHHIII',d,p+8)
        s.o+=p+8; s.b8=s.bpp==4; s.ts=64 if s.b8 else 32; s.bm=s.fl&0xff
    def data(s): return s.d[s.o:s.o+s.n]
    def tile(s,i):
        t=s.d[s.o+i*s.ts:s.o+(i+1)*s.ts]
        if len(t)<s.ts: t=t+bytes(s.ts-len(t))
        return list(t) if s.b8 else [x for b in t for x in(b&15,b>>4)]
    def put(s,i,px):
        if s.b8: b=bytes(px)
        else: b=bytes(px[k]|px[k+1]<<4 for k in range(0,64,2))
        s.d[s.o+i*s.ts:s.o+(i+1)*s.ts]=b
SZ={0:[(8,8),(16,16),(32,32),(64,64)],1:[(16,8),(32,8),(32,16),(64,32)],2:[(8,16),(8,32),(16,32),(32,64)]}
def cells(d):
    p=sec(d,b'KBEC'); n,at,off,mp=struct.unpack_from('<HHII',d,p+8); out=[]; b=p+8+off; s=16 if at&1 else 8
    for i in range(n):
        c,_,o=struct.unpack_from('<HHI',d,b+i*s); q=b+n*s+o; L=[]
        for k in range(c):
            a0,a1,a2=struct.unpack_from('<3H',d,q+k*6)
            y=a0&255; y-=256 if y>127 else 0; x=a1&511; x-=512 if x>255 else 0
            L.append(dict(x=x,y=y,sz=SZ.get(a0>>14,SZ[0])[a1>>14],hf=a1>>12&1 if not a0>>8&1 else 0,vf=a1>>13&1 if not a0>>8&1 else 0,t=a2&1023,pal=a2>>12,b8=a0>>13&1,rs=a0>>8&3,pos=q+k*6))
        out.append(L)
    return out,mp&7
def cellpix(cg,L,mp):
    """→ {(x,y):(색번호,팔레트,OBJ번호,(타일,위치))}"""
    P={}; sh=mp if mp<4 else 0
    for k in range(len(L)-1,-1,-1):
        o=L[k]; w,h=o['sz']; bs=o['t']<<sh
        for y in range(h):
            for x in range(w):
                sx=w-1-x if o['hf'] else x; sy=h-1-y if o['vf'] else y
                if cg.bm: # 비트맵
                    i=sy*w+sx; q=cg.o+bs*32+(i if cg.b8 else i//2); 
                    if q>=len(cg.d): continue
                    v=cg.d[q] if cg.b8 else (cg.d[q]>>4*(i&1))&15; ref=(q,i&1)
                else:
                    if o['b8']!=int(cg.b8): pass
                    st=bs if not cg.b8 else (bs//2 if True else bs)
                    if mp==4: # 2D 매핑
                        t=o['t']+(sy//8)*32//(1)+(sx//8)*(2 if cg.b8 else 1); q=cg.o+t*32
                    else: q=cg.o+bs*32+((sy//8)*(w//8)+sx//8)*cg.ts
                    i=(sy&7)*8+(sx&7); q+=i if cg.b8 else i//2
                    if q>=len(cg.d): continue
                    v=cg.d[q] if cg.b8 else (cg.d[q]>>4*(i&1))&15; ref=(q,i&1)
                if v or (o['x']+x,o['y']+y) not in P: P[(o['x']+x,o['y']+y)]=(v,o['pal'],k,ref)
    return P
def cellimg(cg,L,mp,pl,bg=(90,90,90)):
    P=cellpix(cg,L,mp)
    if not P: return Image.new('RGB',(8,8),bg)
    x0=min(k[0] for k in P);y0=min(k[1] for k in P);x1=max(k[0] for k in P);y1=max(k[1] for k in P)
    im=Image.new('RGB',(x1-x0+1,y1-y0+1),bg)
    for (x,y),(v,p,_,_) in P.items():
        if v:
            c=v+((p*256 if len(pl)>256 else 0) if cg.b8 else p*16); im.putpixel((x-x0,y-y0),pl[c] if c<len(pl) else (255,0,255))
    return im
def scr(d):
    p=sec(d,b'NRCS'); w,h,cm,fm,n=struct.unpack_from('<HHHHI',d,p+8); return w,h,cm,p+20,n
def scrimg(cg,sd,pl):
    w,h,cm,o,n=scr(sd); im=Image.new('RGB',(w,h)); px=im.load()
    aff=n==w*h//64
    for i in range(w*h//64):
        v=sd[o+i] if aff else struct.unpack_from('<H',sd,o+i*2)[0]
        t=v&1023 if not aff else v; pp=0 if cg.b8 or aff else v>>12
        if cg.b8 and not aff: pp=0
        T=cg.tile(t)
        for y in range(8):
            for x in range(8):
                c=T[(7-y if v>>11&1 and not aff else y)*8+(7-x if v>>10&1 and not aff else x)]+pp*16
                px[(i%(w//8))*8+x,(i//(w//8))*8+y]=pl[c] if c<len(pl) else (255,0,255)
    return im
