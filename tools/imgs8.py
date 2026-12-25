"""3D 효과 텍스처(zzz_text)와 critical_effe"""
import sys; sys.path.insert(0,'work')
from tex import *
from ed import cover,dil
import collections
F='work/ext/3d/effect/common.nsbtx'; d=bytearray(open(F,'rb').read())
O=0x108dc; PO=0x1220c; w,h=64,128
P=pal16(d[PO:PO+32]); b=np.frombuffer(bytes(d[O:O+w*h//2]),np.uint8); I=np.stack([b&15,b>>4],-1).reshape(h,w).copy(); I0=I.copy()
c=open('work/ext/2d/critical_effe.ntft','rb').read(); cp=pal16(open('work/ext/2d/critical_effe.ntfp','rb').read()); cp=np.pad(cp,((0,max(0,16-len(cp))),(0,0))); C=np.frombuffer(c,np.uint8); C=(np.stack([C&15,C>>4],-1) if len(c)==8192 else C).reshape(128,128).copy(); C0=C.copy()
if __name__=='__main__' and 'info' in sys.argv:
    S=Image.new('RGB',(1300,1040)); S.paste(Image.fromarray(P[I]).resize((512,1024),0),(0,0)); S.paste(Image.fromarray(cp[C]).resize((768,768),0),(520,0)); S.save('work/shots/z.png')
    print([(i,p.tolist()) for i,p in enumerate(P)])
    for y in range(8): print(y,[collections.Counter(I[y*16:y*16+16,x:x+32].ravel().tolist()).most_common(6) for x in(0,32)],[ (np.argwhere(I[y*16:y*16+16,x:x+32]>0).min(0).tolist(),np.argwhere(I[y*16:y*16+16,x:x+32]>0).max(0).tolist()) if (I[y*16:y*16+16,x:x+32]>0).any() else 0 for x in(0,32)])
    for x0,y0,x1,y1 in((0,0,48,48),(48,0,96,48),(0,48,48,100)):
        q=C[y0:y1,x0:x1]; z=np.argwhere(q!=C[127,127]); print(z.min(0),z.max(0),[(v,k,cp[v].tolist()) for v,k in collections.Counter(q.ravel().tolist()).most_common(14)])
if __name__=='__main__' and 'info' not in sys.argv:
    OV=[('회복',0,0,3,0),('아군',0,1,3,0),('완치',0,2,3,0),('체력',0,3,3,0),('공격',0,4,7,0),('난무',0,5,7,0),('방어',0,6,2,0),('필살',0,7,2,0),('무적',1,0,5,1),('기',1,1,5,1),('획득',1,2,7,0)]
    for t,cx,cy,out,dark in OV:
        n=len(t); I[16:32,48][I[16:32,48]==5]=0 if t=='기' else I[16:32,48][I[16:32,48]==5]
        I[cy*16:cy*16+16,cx*32:cx*32+16*n]=0
        for i,ch in enumerate(t):
            a=cover(ch,'GB',12); a=np.pad(a,1); o=dil(a,1); H,W=a.shape; X=cx*32+i*16+(16-W+1)//2; Y=cy*16+1+(15-H)//2
            for y in range(H):
                for x in range(W):
                    if a[y,x]>.5: I[Y+y,X+x]=(14 if y<H//2 else 15) if dark else (4 if y<H*.62 else 9)
                    elif a[y,x]>.28: I[Y+y,X+x]=13 if dark else 11
                    elif o[y,x]>.28: I[Y+y,X+x]=out
    # 断→단 斬→참 破→파
    for ch,x0,y0,x1,y1,ram,ou in(('단',0,0,48,48,[5,9,12,14],15),('참',50,0,96,48,[4,8,11,13],15),('파',0,51,49,95,[1,1,2,3],6)):
        C[y0:y1,x0:x1]=0; a=cover(ch,'S',44,maxw=x1-x0-5,maxh=y1-y0-5); a=np.pad(a,2); o=dil(a,1,False); o2=dil(a,2); H,W=a.shape; X=x0+(x1-x0-W)//2; Y=y0+(y1-y0-H)//2
        for y in range(H):
            for x in range(W):
                v=a[y,x]
                C[Y+y,X+x]=ram[0] if v>.8 else ram[1] if v>.5 else ram[2] if v>.25 else (ram[3] if o[y,x]>.4 and ou==15 else ou if o2[y,x]>.4 else C[Y+y,X+x])
    S=Image.new('RGB',(1300,1040)); S.paste(Image.fromarray(P[I]).resize((512,1024),0),(0,0)); S.paste(Image.fromarray(cp[C]).resize((768,768),0),(520,0)); S.save('work/shots/z.png')
    if 'save' in sys.argv:
        d[O:O+w*h//2]=(I[:,::2]|I[:,1::2]<<4).astype(np.uint8).tobytes()
        os.makedirs('work/new/3d/effect',exist_ok=True); open('work/new/3d/effect/common.nsbtx','wb').write(d)
        open('work/new/2d/critical_effe.ntft','wb').write((C[:,::2]|C[:,1::2]<<4).astype(np.uint8).tobytes())
