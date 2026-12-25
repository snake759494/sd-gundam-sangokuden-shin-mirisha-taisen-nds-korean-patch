"""미니게임(나라뺏기 카드대전) 그림"""
import sys; sys.path.insert(0,'work')
from mini import *
from imgs3 import wipe,grads
W_=(255,255,255);K_=(0,0,0)
def R(n,c,t,box,f='S',s=17,fill=W_,ol=(0,0,64),ow=1,bg='mode',x='c',y=None,sp=0,maxh=None,p=MP,fi=None,**k):
    """box 안을 바탕색(행별 col / 단색)으로 지우고 글자. 좌표는 셀 왼쪽 위 기준"""
    ob=FM(n,p); I,ref,pl=ob.layer(c,None); X0,Y0,X1,Y1=box; H,W=I.shape; X1=min(X1,W);Y1=min(Y1,H); sub=I[Y0:Y1,X0:X1]
    if isinstance(bg,list): N=np.repeat(np.array(bg[Y0:Y1])[:,None],X1-X0,1)
    elif isinstance(bg,tuple): N=np.repeat(I[Y0:Y1,bg[0]][:,None],X1-X0,1)
    elif bg=='mode': N=np.full(sub.shape,collections.Counter(sub[sub>0].tolist()).most_common(1)[0][0]); 
    else: N=np.zeros_like(sub)
    use=np.array(sorted(set(sub[sub>0].tolist()))); 
    if t:
        a=cover(t,f,s,sp,maxw=X1-X0-2*ow-1,maxh=maxh or Y1-Y0-2*ow); hh=a.shape[0]; a=np.pad(a,ow); o=dil(a,ow) if ow else a*0; h,w=a.shape
        px={'c':(X1-X0-w)//2,'l':0,'r':X1-X0-w}[x]; py=(Y1-Y0-h+1)//2 if y is None else y
        for j in range(h):
            for i in range(w):
                yy,xx=py+j,px+i
                if not(0<=yy<N.shape[0] and 0<=xx<N.shape[1]): continue
                b=pl[N[yy,xx]] if N[yy,xx]>0 else None; q=min(1,o[j,i]*1.2)
                if b is None:
                    if q<.35: continue
                    b=np.array(ol,float)
                else: b=b*(1-q)+np.array(ol,float)*q
                fc=np.array(fi((j-ow)/max(1,hh-1)) if fi else fill,float); col=b*(1-a[j,i])+fc*a[j,i]
                if a[j,i]<.02 and q<.05: continue
                N[yy,xx]=use[((pl[use]-col)**2).sum(1).argmin()]
    cnt=uniq(ob,c) if k.get('chk') else None
    for j in range(N.shape[0]):
        for i in range(N.shape[1]):
            if (X0+i,Y0+j) in ref and (cnt is None or cnt[ref[X0+i,Y0+j]]==1): ob.put(ref,X0+i,Y0+j,int(N[j,i]))
def bgv(ob): pass
def full(n,c): I=FM(n).layer(c,None)[0]; return (0,0,I.shape[1],I.shape[0])
def uniq(ob,c):
    cnt=collections.Counter()
    for o in ob.C[c]:
        for v in cellpix(ob.orig,[o],ob.mp).values(): cnt[v[3]]+=1
    return cnt
def U(n,c,box):
    """반복 타일(테두리 채움)을 피해 쓸 수 있는 가로 구간"""
    ob=FM(n); I,ref,_=ob.layer(c,None); cnt=uniq(ob,c); X0,Y0,X1,Y1=box; ok=[all((x,y) in ref and cnt[ref[x,y]]==1 for y in range(Y0,Y1)) for x in range(X0,X1)]
    best=(0,0);s0=None
    for x,v in enumerate(ok+[False]):
        if v and s0 is None:s0=x
        if not v and s0 is not None: best=max(best,(x-s0,s0)); s0=None
    return (X0+best[1],Y0,X0+best[1]+best[0],Y1)
def band(n,c,b,h=15):
    ob=FM(n); I,ref,_=ob.layer(c,None); cnt=uniq(ob,c); ok=[y for y in range(b[1],b[3]) if all((x,y) in ref and cnt[ref[x,y]]==1 for x in range(b[0]+2,b[2]-2))]
    return max(0,(min(ok)+max(ok)+1-h)//2-b[1])
def era(n,c,x0,x1):
    ob=FM(n); I,ref,pl=ob.layer(c,None); cnt=uniq(ob,c); L=pl[np.maximum(I,0)]; g=L[...,1]
    bc=[]
    for y in range(I.shape[0]):
        v=[int(q) for x,q in enumerate(I[y,12:I.shape[1]-12]) if q>0 and pl[q][1]<60 and pl[q][0]>40]; bc.append(collections.Counter(v).most_common(1)[0][0] if v else 1)
    for y in range(6,27):
        for x in range(x0,x1):
            if (x,y) in ref and cnt[ref[x,y]]==1: ob.put(ref,x,y,bc[y])
    return bc
SK=['삼대 군사','지장','아버지의 원수','백화요란','무용의 수염','유비군 총공격','조조군 총공격','손권군 총공격','여포대 총공격','왼눈을 앗은 사나이','상 기마대','기가 기마대','굉 기마대','여포 기마대','교육 담당','호뢰관의 군사','용장 유비','홍련장 조조','맹호장 손권','여포 적토마','유비','조조','손권','여포']
Y_=(255,255,0)
def allm():
    for i,t in enumerate(['다음 전투의 카드가 매우 좋아졌다.','다음 전투의 카드가 좋아졌다.','다음 전투의 카드가 조금 좋아졌다.','공격력이 올랐다.','병력이 회복되었다.','적군의 계략 포인트를 줄였다.','다음 전투에서 적의 공격이 줄어든다.']): line('chain_ex',i,t)
    for i,t in enumerate(SK): line('chain_skill',i,t+(' 효과로' if len(t)<10 and i!=2 else ' 효과'))
    line('chain_skill',24,'천옥개 발현!')
    def bt(n,c,t,x0,x1):
        b=U(n,c,(x0,14,x1,22)); b=(b[0],5,b[2],27); y=band(n,c,b); ob=FM(n); W=ob.layer(c,None)[0].shape[1]
        w=cover(t,'NH',15).shape[1]
        if b[2]-b[0]<w: print('좁음',n,c,t,b,w)
        R(n,c,t,b,'NH',15,Y_ if c%2 and not(n=='main_btn_004' and c==3) or (n=='main_btn_004' and c==4) else W_,(60,0,0),1,bg=era(n,c,x0,x1),maxh=13,y=y,chk=1)
    for c,t in((0,'혼자 하기'),(2,'함께 하기'),(4,'게임 방법'),(6,'공격기 목록'),(8,'끝내기'),(10,'대전 상대 모집'),(12,'대전 상대 찾기'),(24,'다음')):
        for k in(0,1): bt('main_btn_001',c+k,t,13,FM('main_btn_001').layer(c+k,None)[0].shape[1]-13)
    for n,c,t,a,b in(('main_btn_001',18,'뒤로',30,95),('main_btn_001',20,'시작',11,69),('main_btn_001',22,'뒤로',11,54),('main_btn_003',0,'철수',11,51),('main_btn_003',2,'계략',11,51),('main_btn_003',4,'징병',11,51),('main_btn_003',6,'공격 개시!',30,111),('main_btn_004',0,'뒤로',11,54),('main_btn_004',3,'시작',11,69),('main_btn_005',0,'다음',40,103)):
        for k in(0,1): bt(n,c+k,t,a,b)
    for n,c,t in[('main_mode_001',i,t) for i,t in enumerate(['나라뺏기 카드대전 메뉴','통신 플레이','대전자','모집자','게임 방법','공격기 목록','옥새 룰렛','최종 결과'])]+[('main_mode_002',0,'공격력'),('main_mode_003',0,'군세 선택')]:
        b=U(n,c,(36,14,222,22)); b=(b[0],3,b[2],28); y=band(n,c,b,17); w=cover(t,'NH',17).shape[1]+3
        if b[2]-b[0]<w: print('좁음',n,c,t,b,w)
        R(n,c,t,b,'NH',17,W_,(0,0,50),1,bg=(38,),maxh=15,y=y,chk=1)
    for k,(t,a,b,o) in enumerate((('유비군',(170,235,255),(30,120,230),(0,0,60)),('조조군',(255,200,190),(235,30,30),(60,0,0)),('손권군',(255,255,200),(230,190,20),(60,40,0)),('여포대',(230,190,255),(130,50,210),(30,0,50)))):
        for n in('main_name_00%d'%(k+1),'main_name_01%d'%(k+1)):
            H=full(n,0); R(n,0,t,H,'NH',19 if n[-2]=='0' else 16,None,o,2 if n[-2]=='0' else 1,bg=0,fi=grads(a,a,b),maxh=19 if n[-2]=='0' else 16)
    H=full('main_shikiri_002',0); R('main_shikiri_002',0,'다시 시작',H,'S',46,W_,(20,20,190),3,bg=0,maxh=44)
    R('main_win_001',0,'승리!!',full('main_win_001',0),'S',24,None,(60,30,0),1,bg=0,fi=grads((255,255,200),(255,200,60),(200,110,20)),maxh=26)
    R('main_win_002',0,'무승부',full('main_win_002',0),'S',22,None,(20,20,60),1,bg=0,fi=grads((255,255,255),(200,210,255),(130,140,210)),maxh=26)
    n='main_yn_001'; NV=(0,0,64)
    line(n,0,'계략을 쓸까요?',(0,0,120,24)); line(n,0,'계략 소비',(0,24,62,48)); line(n,1,'출진할까요?'); line(n,2,'게임을 끝낼까요?')
    n='main_yn_011'; R(n,0,'예',(26,71,60,88),'S',15,W_,NV,1); R(n,0,'아니요',(98,71,142,88),'S',15,W_,NV,1)
    for n,t in(('main_cutin_003','공격 개시'),('main_cutin_004','전체 공격'),('main_cutin_005','집중 공격'),('main_cutin_007','계략 발동')):
        ob=FM(n); I,ref,pl=ob.layer(0,None); m=collections.Counter(I[I>0].tolist()).most_common(6); print(n,[(v,k,pl[v].astype(int).tolist()) for v,k in m])
        R(n,0,t,full(n,0),'S',42,pl[[v for v,_ in m if pl[v][2]>200][0]] if any(pl[v][2]>200 for v,_ in m) else pl[m[1][0]],pl[m[0][0]],2,bg=0,maxh=40)
def clean(ob,c,x): return x<14
def line(n,c,t,box=None):
    ob=FM(n); I,ref,pl=ob.layer(c,None); H,W=I.shape; b=box or (0,0,W,H); X0,Y0,X1,Y1=b
    m=collections.Counter(I[Y0:Y1,X0:X1][I[Y0:Y1,X0:X1]>0].tolist()).most_common(1)[0][0]
    for y in range(Y0,Y1):
        for x in range(X0,X1):
            if (x,y) in ref: ob.put(ref,x,y,m)
    X1=min([x for x in range(X0,X1) if any((x,y) not in ref for y in range(Y0+8,Y0+23))]+[X1])
    a=cover(t,'S',16,maxw=X1-X0-3,maxh=15); h,w=a.shape; use=np.array(sorted(set(I[I>0].tolist()))); py=Y0+8+(16-h)//2
    for j in range(h):
        for i in range(w):
            p=(X0+1+i,py+j)
            if p in ref and a[j,i]>.05: ob.put(ref,*p,int(use[((pl[use]-(pl[m]*(1-a[j,i])+255*a[j,i]))**2).sum(1).argmin()]))
            elif a[j,i]>.5: print('밖',n,c,t,p); return
if __name__=='__main__':
    allm()
    if 'save' in sys.argv:
        for o in list(F2.ALL.values()): o.save(); sync(o.n)
    x=y=rh=0;pos=[]
    L=[('chain_ex',c) for c in range(7)]+[('chain_skill',c) for c in range(25)]+[('main_btn_001',c) for c in list(range(14))+list(range(18,26))]+[('main_btn_003',c) for c in range(8)]+[('main_btn_004',c) for c in(0,1,3,4)]+[('main_btn_005',c) for c in(0,1)]+[('main_mode_001',c) for c in range(8)]+[(n,0) for n in('main_mode_002','main_mode_003','main_name_001','main_name_002','main_name_003','main_name_004','main_name_011','main_name_012','main_name_013','main_name_014','main_shikiri_002','main_win_001','main_win_002','main_yn_001','main_yn_011','main_cutin_003','main_cutin_004','main_cutin_005','main_cutin_007')]+[('main_yn_001',1),('main_yn_001',2)]
    for n,c in L:
        ob=FM(n); m=cellimg(ob.cg,ob.C[c],ob.mp,ob.pal); m=m.resize((m.width*2,m.height*2),0)
        if x+m.width>1400:x=0;y+=rh+4;rh=0
        pos.append((x,y,m));x+=m.width+6;rh=max(rh,m.height)
    S=Image.new('RGB',(1400,y+rh+4),(40,0,60))
    for x,y,m in pos:S.paste(m,(x,y))
    S.save('work/shots/n4.png');print(S.size)
