import sys; sys.path.insert(0,'work')
from ed import *
W_=(255,255,255);K_=(0,0,0);GO=(172,131,24)
def au(n,c,mn=4,d='2d',pals=None):
    ob=F2(n,d); r=[]
    for k,o in enumerate(ob.C[c]):
        P=cellpix(ob.orig,[o],ob.mp)
        if len({v[0] for v in P.values()})>=mn and (pals is None or o['pal'] in pals): r.append(k)
    return r
def M(n,c,t,f='NH',s=13,fill=K_,out=W_,ow=2,objs=None,mn=4,**k):
    k.setdefault('align','l'); objs=objs if objs is not None else au(n,c,mn); ob=F2(n)
    if not objs: print('글자층 없음',n,c); return
    I,ref,pl=ob.layer(c,objs)
    if 'box' in k and k.get('bg',0)==0:
        for (x,y) in ref: ob.put(ref,x,y,0)
        bx=k['box']; k.setdefault('use',set(I[I>0].tolist()))
    draw(ob,I,ref,pl,t,f,s,fill=fill,out=out,ow=ow,**k)
def PX(n,c,t,objs,x,y,fill,sh=None,box=None,bg=0,f='G',s=12,d='2d'):
    """픽셀 글꼴. box 지움, bg 색번호 또는 ('col',x)"""
    ob=F2(n,d); I,ref,pl=ob.layer(c,objs); H,W=I.shape; X0,Y0,X1,Y1=box or (0,0,W,H)
    N=I.copy(); N[Y0:Y1,X0:X1]= I[Y0:Y1,bg[1]][:,None] if isinstance(bg,tuple) else bg
    if t:
        a=cover(t,f,s)>0; h,w=a.shape
        if x=='c': x=X0+(X1-X0-w)//2
        if x=='r': x=X1-w-1
        for j in range(h):
            for i in range(w):
                if a[j,i] and sh is not None:
                    for u,v in((1,0),(0,1),(1,1)):
                        if j+v+y<H and i+u+x<W and not(j+v<h and i+u<w and a[j+v,i+u]): N[y+j+v,x+i+u]=sh
        for j in range(h):
            for i in range(w):
                if a[j,i]:
                    if 0<=y+j<H and 0<=x+i<W: N[y+j,x+i]=fill
                    else: print('넘침',n,c,t); return
    for (x_,y_) in ref:
        if N[y_,x_]!=I[y_,x_] and N[y_,x_]>=0: ob.put(ref,x_,y_,int(N[y_,x_]))
STG=['영웅 등장','황건적 토벌','격돌! 황천 디 오','군웅 집결','호뢰관 전투','낙양 화염','동탁의 최후','여포 재림','원술 황제군','수춘 공략','옥새의 어둠','불타는 유주','북방의 패권','전율의 폭장','어둠의 힘','형주 방위','이어 갈 희망','조운 단기 돌진','검에 혼을 담아','적벽대전','내일을 비추는 불꽃','천뢰화포','사마귀의 도끼','하늘을 나는 전신',
'홍련의 패장군','강동의 호랑이','호뢰관 전투','호뢰관 전투','강동 전투','관우 천리행','복룡, 하늘을 날다','결의의 충신','형주 침략','희망을 믿고','용호의 힘','적벽대전','인중여포','살아서 내일을 보라','아수라신권의 계승자']
NUM=[str(i) for i in range(1,25)]+['외%d'%i for i in range(1,13)]+['EX%d'%i for i in (1,2,3)]
ARMY=['유비군','조조군','손권군','동탁군','원술군','원소군','여포대','황건적','기타']
def menu():
    n='MENU_obj_down'
    for c,t in((16,'시나리오 모드'),(21,'프리 미션 모드'),(26,'항우의 난 모드'),(31,'무장 사전 모드'),(35,'옵션'),(40,'암호')):
        k=dict(box=(0,0,152,24)) if c in(26,31) else {}
        if k: H=F2(n).layer(c,au(n,c))[0].shape; k=dict(box=(0,0,H[1],25))
        M(n,c,t,maxh=12,**k)
    n='MENU_obj_up'; M(n,1,'모드 선택',objs=[0,1,2,3],out=GO,maxh=12,align='c')
    for c,t in((2,'시나리오 모드'),(3,'프리 미션 모드'),(4,'항우의 난 모드'),(5,'무장 사전 모드'),(6,'옵션'),(7,'암호')):
        H=F2(n).layer(c,None)[0].shape; M(n,c,t,'S',14,W_,K_,1,mn=2,box=(0,8,H[1],24) if c in(4,5) else (0,0,H[1],16),maxh=13)
    n='OPTION_up'; M(n,1,'옵션',objs=au(n,1),out=GO,maxh=12,align='c')
    for c,t in((2,'BGM 음량'),(3,'SE 음량'),(4,'음성 음량'),(5,'메시지 속도'),(6,'캐릭터 동작'),(7,'조작 설정'),(8,'기본값으로 되돌리기'),(9,'통상 공격'),(10,'기심 공격'),(11,'필살기'),(12,'방어'),(13,'캐릭터 교대'),(14,'타깃 전환'),(15,'캐릭터 동작 변경'),(16,'기본값')):
        H=F2(n).layer(c,None)[0].shape; M(n,c,t,'S',14,W_,K_,1,mn=2,box=(0,H[0]-16,H[1],H[0]),maxh=13)
    n='OPTION_down'
    for c,t in((9,'BGM 음량'),(20,'SE 음량'),(31,'음성 음량'),(42,'메시지 속도'),(53,'캐릭터 동작'),(64,'조작 설정'),(71,'기본값 복원')):
        ob=F2(n); objs=[k for k in au(n,c,3) if ob.C[c][k]['pal']==2]; PX(n,c,t,objs,0,8 if c not in(71,) else 8,13,14)
    for c,t in((90,'자동'),(92,'반자동'),(94,'수동'),(91,'자동'),(93,'반자동'),(95,'수동'),(139,'통상 공격'),(141,'기심 공격'),(143,'필살기'),(145,'방어'),(147,'캐릭터 교대'),(149,'타깃 전환'),(151,'캐릭터 동작 변경'),(140,'통상 공격'),(142,'기심 공격'),(144,'필살기'),(146,'방어'),(148,'캐릭터 교대'),(150,'타깃 전환'),(152,'캐릭터 동작 변경')):
        H=F2(n).layer(c,None)[0].shape; PX(n,c,t,None,2 if c>=139 else 'c',9 if H[0]>=32 else 2,13,14)
    F2(n); PX(n,132,'',[0],0,0,0); PX(n,132,'기본값',[1],'c',3,13,14,f='G9',s=10)
def result():
    n='RESULT_obj_up'; M(n,1,'전투 결과',objs=[0],out=GO,align='c',box=(0,4,64,24),maxh=12)
    def ttl(n,c0,out,o2):
        for i,t in enumerate(STG):
            c=c0+i; ob=F2(n); L=ob.C[c]; tx=[k for k,o in enumerate(L) if o['pal']==4]; nm=[k for k,o in enumerate(L) if o['pal']==3 and o['sz']!=(32,16) and len({v[0] for v in cellpix(ob.orig,[o],ob.mp).values()})>=9]
            pre=[k for k in nm if ob.C[c][k]['sz'][0]==16]
            I=ob.layer(c,tx)[0]; ys,xs=np.nonzero(I); 
            M(n,c,t,'S',16,W_,out,1,objs=tx,align='c',out2=o2,ow2=1,box=(0,6,I.shape[1],26),maxh=15)
            if i in(24,36): M(n,c,'외' if i==24 else 'EX','NH',15 if i==24 else 10,W_,K_,1,objs=pre,align='c',box=(0,0,16,32))
            if nm and i<24: J=ob.layer(c,nm)[0]; q=NUM[i]; M(n,c,q,'NH',18 if len(q)<2 else 16 if len(q)==2 else 12,W_,K_,2,objs=nm,align='c',box=(0,0,J.shape[1],J.shape[0]))
    ttl(n,2,K_,K_); ttl('SCENARIO_obj_up',10,(16,8,0),(74,57,49))
    CR=(246,246,205)
    M(n,49,'영웅의 시련','S',15,(255,255,222),K_,1,objs=[5,6],box=(0,8,72,31),valign='b',maxh=15)
    n='RESULT_obj_down'
    for o,t in(([8],'달성 시간'),([5,6],'최대 연격 수'),([4],'격파 수'),([0,1],'쓰러뜨린 무장')):
        H=F2(n).layer(33,o)[0].shape; M(n,33,t,'S',15,(255,255,222),K_,1,objs=o,box=(0,8,H[1],24 if len(o)<0 else 28),valign='c',maxh=14)
    M(n,53,'영웅도','S',17,None,K_,1,align='c',box=(0,6,64,30),maxh=16,grad=grads((255,255,180),(255,230,131),(255,197,32)),out2=K_,ow2=1)
def tab(ob,c,objs,t,y,x0=0,x1=97,col=97,s=14):
    I,ref,pl=ob.layer(c,objs); 
    fc=(255,255,222) if 'STATUS' not in ob.n else (255,255,222)
    draw(ob,I,ref,pl,t,'S',s,fill=fc,out=K_,ow=1,box=(x0,y,x1,y+22),bg=('col',col),x=6,align='l',y=7,maxh=14)
def scen():
    n='SCENARIO_obj_up'; M(n,1,'시나리오 모드',objs=[0,1,2],out=GO,maxh=12,align='c'); M(n,49,'프리 미션 모드',objs=[0,1,2,3,4],out=GO,maxh=12,align='c')
    for c,t in((3,'타깃 격파'),(4,'적 세력 진압'),(5,'지점 도달'),(6,'일대일'),(7,'방위전'),(8,'기마전'),(9,'수상전')):
        PX(n,c,t,None,'r' ,8,11,None)
def save():
    n='SAVE_obj_up'
    for c,t in((2,'데이터 로드'),(3,'복사'),(4,'삭제')):
        H=F2(n).layer(c,None)[0].shape; M(n,c,t,out=GO,maxh=12,box=(0,H[0]-16 if H[0]<=24 else 8,H[1],H[0] if H[0]<=24 else 24),align='c')
    for n,cs in(('SAVE_obj_down',(5,6)),('system_window',(4,5)),('system_window2',(4,5))):
        for c in cs:
            PX(n,c,'주의',None,17,5,3,1,(14,2,45,17),('col',47))
def jyunbi():
    n='jyunbi_menu_down'
    J=('멤버 변경','장비 변경','기심록','전장 상황','능력치 확인')
    for c0,j in((22,0),(32,1),(42,2),(52,3),(62,4)):
        H=F2(n).layer(c0,au(n,c0))[0].shape; M(n,c0,J[j],box=(0,3,H[1],H[0]),maxh=13,s=14)
    for c in(78,79,80,81,82):
        ob=F2(n); H=ob.layer(c,au(n,c))[0].shape; M(n,c,J[c-78],box=(0,3,H[1],H[0]),maxh=13,s=14)
    M(n,84,'출격',objs=[0,1,2,3],s=17,align='c',maxh=16)
    M(n,72,'출격',objs=[4,5],box=(0,0,64,16),align='c',maxh=13,s=14)
    n='jyunbi_menu_up'
    for c,t in((4,'출격 준비 메뉴'),(5,'기심록'),(6,'장비 변경'),(7,'멤버 변경'),(8,'능력치 확인'),(20,'기심록'),(21,'장비 변경'),(22,'멤버 변경'),(23,'능력치 확인')):
        H=F2(n).layer(c,au(n,c,5))[0].shape; M(n,c,t,out=GO,mn=5,box=(0,3,H[1],H[0]),maxh=13,s=14,align='l')
    for c,t in((25,'한손검'),(26,'양손검'),(27,'창'),(28,'격투')): weap(n,c,t)
    PX(n,15,'교체',None,'c',3,6,2)
def weap(n,c,t,objs=None,x=20,y=3,fill=8,bg=6):
    pass
if __name__=='__main__':
    menu();result();scen();save();jyunbi()
    import view
    for k,o in F2.ALL.items(): pass
    def sh(n,cs,W=1200):
        ob=F2(n); it=[]
        for c in cs: it+=[cellimg(ob.orig,ob.C[c],ob.mp,ob.pal),cellimg(ob.cg,ob.C[c],ob.mp,ob.pal)]
        return it
    its=[]
    for n,cs in(('MENU_obj_down',(16,26,45,47)),('MENU_obj_up',range(1,8)),('OPTION_down',(98,15,132,133,134,91,93,95,140,142,144,146,148,150,152)),('OPTION_up',range(1,17)),('RESULT_obj_up',list(range(1,41))+[49]),('RESULT_obj_down',(33,53)),('SCENARIO_obj_up',[1]+list(range(3,49))+[49]),('SAVE_obj_up',(2,3,4)),('SAVE_obj_down',(5,6)),('system_window',(4,)),('system_window2',(5,)),('jyunbi_menu_down',(17,22,28,72,81,84,86)),('jyunbi_menu_up',(4,5,6,7,8,15,20,21,22,23))):
        its+=[(n[:7],m) for m in sh(n,cs)]
    x=y=rh=0;W=1500;pos=[]
    for n,m in its:
        if x+m.width>W:x=0;y+=rh+3;rh=0
        pos.append((x,y,m));x+=m.width+4;rh=max(rh,m.height)
    S=Image.new('RGB',(W,y+rh),(40,0,60))
    for x,y,m in pos:S.paste(m,(x,y))
    for i in range(0,S.height,900): S.crop((0,i,W,min(S.height,i+900))).save(f'work/shots/e{i//900}.png')
    print(S.size)
