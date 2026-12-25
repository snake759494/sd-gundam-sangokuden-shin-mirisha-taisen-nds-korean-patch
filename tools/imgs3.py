import sys; sys.path.insert(0,'work')
from imgs1 import *
MM={'01':'누상촌','01s':'영천','02_B':'영천','02_R':'영천','02_Y':'영천','02ex3':'영천','02s':'형주/장판교','03':'야영지','03s':'적벽','04_B':'호뢰관','04_R':'호뢰관','04_Y':'호뢰관','04s':'적벽','05':'낙양','05s':'적벽','06':'미우성','07':'서주촌','08':'수춘성','09':'수춘성/성 안','10':'강동','11':'유주/역경루','12':'관도','13':'관도/결전장','14':'허창','15':'형주/죽림','16_B':'형주/죽림','16_R':'형주/죽림','17':'형주/장판교','18_B':'형주/장판교','18_Y':'형주/장판교','19_B':'적벽','19_Y':'적벽','20ex1':'낙양','20ex2':'낙양','21':'허창','22':'관도/결전장','23':'강동','24':'적벽','25':'형주/죽림'}
def mm():
    for k,t in MM.items():
        ob=F2('battle_minimap'+k); I,ref,pl=ob.layer(2,None); H,W=I.shape
        m=collections.Counter(I[I>0].tolist()).most_common(1)[0][0]
        z=I<=0; p=np.pad(z,1); nb=p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:]
        rim=set(I[nb&~z].tolist())-{m}; keep=np.zeros_like(z)
        q=np.pad(nb|z,2); keep=np.zeros_like(z)
        for a in range(5):
            for b in range(5): keep|=q[a:a+H,b:b+W]
        bg=np.where(z|(keep&np.isin(I,list(rim))),I,m)
        lum=pl.sum(1); inner=set(np.unique(I[~keep&~z]).tolist()); fill=max(inner,key=lambda v:lum[v] if (I[~keep]==v).sum()>60 else -1); dark=min((v for v in inner if (I==v).sum()>20),key=lambda v:lum[v])
        parts=t.split('/')
        if len(parts)==1: L=[(t,4,(6,0,49,H) if len(t)==3 else (4,14,52,H-6),42 if len(t)==3 else 46)]
        else: L=[(parts[0],0,(34,17,66,H),26),(parts[1],0,(1,50,33,H-1) if len(parts[1])>2 else (1,66,33,H-1),27)]
        cur=bg
        for s_,_,b,sz in L:
            N=draw(ob,I,ref,pl,s_,'S',sz,fill=pl[fill],out=pl[dark],ow=1,bg=cur,box=b,vert=True,valign='t' if len(parts)>1 else 'c',align='c',maxw=b[2]-b[0]-2,sp=1,use=inner)
            cur=cur.copy(); cur[b[1]:b[3],b[0]:b[2]]=N
        for y in range(H):
            for x in range(W):
                if (x,y) in ref and cur[y,x]>=0: ob.put(ref,x,y,int(cur[y,x]))
def ends():
    g=grads((255,255,215),(255,245,160),(255,215,60)); b=grads((8,123,205),(32,172,230),(120,230,255))
    for i,t in((1,'작전성공'),(2,'방위성공'),(3,' 승리 ')):
        for c,ch in zip((1,12,23,34),t):
            if ch==' ': continue
            ob=F2('battle_end%d'%i); I,ref,pl=ob.layer(c,None)
            wipe(ob,c); draw(ob,I,ref,pl,ch,'S',46,out=pl[1],ow=3,grad=g,box=(16,22,72,78),x=None,align='c',bg=0,maxh=44,maxw=44,use=set(range(1,16)))
    for i,t in((4,'작전 실패'),(5,'방위 실패'),(6,'패배')):
        ob=F2('battle_end%d'%i); I,ref,pl=ob.layer(11,None)
        draw(ob,I,ref,pl,t,'S',44,out=pl[1],ow=3,grad=b,bg=0,maxh=44,maxw=180,sp=2,use=set(range(1,16)),valign='b' if 0 else 'c')
def wipe(ob,c,objs=None):
    for k,o in enumerate(ob.C[c]):
        if objs is None or k in objs:
            for v in cellpix(ob.orig,[o],ob.mp).values():
                q,h=v[3]; ob.cg.d[q]=0 if ob.cg.b8 else ob.cg.d[q]&(0xf0 if not h else 0x0f)
if __name__=='__main__':
    mm();ends()
    from zz import Z
    Z('m2',[('battle_minimap'+k,2) for k in MM]+[('battle_end%d'%i,c) for i in(1,2,3) for c in(1,12,23,34)]+[('battle_end%d'%i,11) for i in(4,5,6)],z=2,which='c')
    if 'save' in sys.argv:
        for o in F2.ALL.values(): o.save()
