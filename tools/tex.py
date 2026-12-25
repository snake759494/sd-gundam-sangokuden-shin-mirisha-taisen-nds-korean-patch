"""TEX0(nsbtx/nsbmd) 및 ntft 전수 시트"""
import struct,glob,os,sys,hashlib
import numpy as np
from PIL import Image,ImageDraw
def pal16(b):
    v=np.frombuffer(b[:len(b)//2*2],'<u2'); return np.stack([(v&31)*8,(v>>5&31)*8,(v>>10&31)*8],-1).astype(np.uint8)
def names(d,p):
    n=d[p+1]; q=p+struct.unpack_from('<H',d,p+6)[0]; sz,_=struct.unpack_from('<HH',d,q); e=q+4; nm=e+sz*n
    return [(d[nm+16*i:nm+16*i+16].split(b'\0')[0].decode('latin1'),d[e+sz*i:e+sz*i+sz]) for i in range(n)]
def tex(d):
    t=d.find(b'TEX0')
    if t<0: return
    tl,=struct.unpack_from('<H',d,t+12); td,=struct.unpack_from('<I',d,t+0x14); ti,=struct.unpack_from('<H',d,t+0xe)
    cd,ci=struct.unpack_from('<II',d,t+0x24); pi,=struct.unpack_from('<I',d,t+0x34); pd,=struct.unpack_from('<I',d,t+0x38)
    P=names(d,t+pi); T=names(d,t+ti); PD={a:struct.unpack_from('<H',b)[0]<<3 for a,b in P}
    for i,(n,b) in enumerate(T):
        pr,=struct.unpack_from('<I',b); of=(pr&0xffff)<<3; w=8<<(pr>>20&7); h=8<<(pr>>23&7); f=pr>>26&7
        c=[k for k in PD if k==n+'_pl' or k==n] or [k for k in PD if k.startswith(n[:12])] or ([P[i][0]] if i<len(P) else [])
        po=PD[c[0]] if c else 0
        if f==4 and c: po=PD[c[0]]
        yield n,w,h,f,d,t+(cd if f==5 else td)+of,t+pd+po,(t+ci+of//2 if f==5 else 0)
def dec(w,h,f,d,o,p,ci):
    N=w*h
    if f==7: 
        a=np.frombuffer(d[o:o+N*2],'<u2'); return pal16(a.tobytes()).reshape(h,w,3)
    P=pal16(d[p:p+512*(4 if f==5 else 1)]); P=np.pad(P,((0,max(0,1024-len(P))),(0,0)))
    if f==5:
        out=np.zeros((h,w,3),np.uint8); n=0
        for by in range(h//4):
            for bx in range(w//4):
                v,=struct.unpack_from('<I',d,o+n*4); q,=struct.unpack_from('<H',d,ci+n*2); n+=1
                C=pal16(d[p+(q&0x3fff)*4:p+(q&0x3fff)*4+8]).astype(int); C=np.pad(C,((0,4-len(C)),(0,0))); m=q>>14
                if m==0:C[3]=0
                elif m==1:C[2]=(C[0]+C[1])//2;C[3]=0
                elif m==3:C[2],C[3]=(C[0]*5+C[1]*3)//8,(C[0]*3+C[1]*5)//8
                for y in range(4):
                    for x in range(4): out[by*4+y,bx*4+x]=C[v>>(2*(y*4+x))&3]
        return out
    bp={1:8,2:2,3:4,4:8,6:8}[f]; b=np.frombuffer(d[o:o+N*bp//8],np.uint8)
    if len(b)<N*bp//8: return None
    if bp==4: I=np.stack([b&15,b>>4],-1).ravel()
    elif bp==2: I=np.stack([b>>s&3 for s in(0,2,4,6)],-1).ravel()
    else: I=b&31 if f==1 else b&7 if f==6 else b
    return P[I].reshape(h,w,3)
def sheet(L,pre,W=1400,H=1400):
    k=0;x=y=rh=0;S=Image.new('RGB',(W,H),(60,0,60));d=ImageDraw.Draw(S);dirty=0
    for t,a in L:
        m=Image.fromarray(a)
        if x+m.width>W: x=0;y+=rh+11;rh=0
        if y+m.height+11>H: S.save(f'work/shots/{pre}{k}.png');k+=1;S=Image.new('RGB',(W,H),(60,0,60));d=ImageDraw.Draw(S);x=y=rh=0
        S.paste(m,(x,y+10));d.text((x,y-1),t[:max(6,m.width//6)],fill=(0,255,0));x+=max(m.width,36)+2;rh=max(rh,m.height)
    S.save(f'work/shots/{pre}{k}.png');print(pre,k+1,'장',len(L))
if __name__=='__main__':
    import collections
    seen={};A=[];err=[]
    fs=glob.glob('work/ext/**/*.nsb[tm][xd]',recursive=True); part,tot=int(sys.argv[1]),int(sys.argv[2])
    for f in sorted(fs)[part::tot]:
        d=open(f,'rb').read()
        try:
            for n,w,h,fm,*r in tex(d):
                o=r[1]; k=hashlib.md5(d[o:o+max(64,w*h//4)]).digest()
                if k in seen: continue
                seen[k]=1; a=dec(w,h,fm,*r)
                if a is None: err.append((f,n)); continue
                A.append((os.path.basename(f)[:-6]+':'+n,a,k.hex(),fm))
        except Exception as e: err.append((f,repr(e)[:60]))
    import pickle; pickle.dump(A,open(f'work/st/tex{part}.pk','wb')); print(len(fs),len(A),'오류',len(err),err[:4])
