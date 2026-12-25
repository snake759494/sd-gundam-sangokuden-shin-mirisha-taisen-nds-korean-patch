import sys; sys.path.insert(0,'work')
from imgs1 import *
import cv2
def ni(pl,c,ex0=True):
    d=((pl-np.array(c,float))**2).sum(1); d[0]=1e9; return int(d.argmin())
def B(n,c,t,box,objs=None,f='G',s=12,fill=W_,ol=None,bg='mode',x='c',y=None,d='2d',**k):
    """영역 다시 쓰기. f가 G*이면 픽셀글꼴(테두리 ol), 아니면 draw"""
    ob=F2(n,d); I,ref,pl=ob.layer(c,objs); X0,Y0,X1,Y1=box; sub=I[Y0:Y1,X0:X1]
    cur=getattr(ob,'_cur',{}).setdefault((c,str(objs)),I.copy()) if hasattr(ob,'_cur') else None
    if cur is None: ob._cur={(c,str(objs)):I.copy()}; cur=ob._cur[c,str(objs)]
    if isinstance(bg,str) and bg=='mode': N=np.full(sub.shape,collections.Counter(sub[sub>=0].tolist()).most_common(1)[0][0])
    elif isinstance(bg,tuple): N=np.repeat(I[Y0:Y1,bg[1]][:,None],X1-X0,1)
    elif isinstance(bg,np.ndarray): N=bg.copy()
    else: N=np.full(sub.shape,bg)
    if f[0]=='G':
        a=cover(t,f,s)>0; h,w=a.shape
        if w>X1-X0: print('폭초과',n,c,t,w,X1-X0); a=cover(t,'G9',10)>0; h,w=a.shape
        px={'c':(X1-X0-w)//2,'l':1,'r':X1-X0-w-1}.get(x,x); py=(Y1-Y0-h+1)//2 if y is None else y
        fi=fill if isinstance(fill,int) else ni(pl,fill)
        if ol is not None:
            o=dil(np.pad(a.astype(float),1),1)>0
            for j,i in zip(*np.nonzero(o)):
                if 0<=py+j-1<N.shape[0] and 0<=px+i-1<N.shape[1]: N[py+j-1,px+i-1]=ni(pl,ol)
        for j,i in zip(*np.nonzero(a)):
            if 0<=py+j<N.shape[0] and 0<=px+i<N.shape[1]: N[py+j,px+i]=fi
        for j in range(N.shape[0]):
            for i in range(N.shape[1]):
                if (X0+i,Y0+j) in ref and N[j,i]>=0: ob.put(ref,X0+i,Y0+j,int(N[j,i]))
    else:
        full=np.zeros_like(I); full[Y0:Y1,X0:X1]=N
        k.setdefault('ow',1); al={'c':'c','l':'l','r':'r'}[x]; r=k['ow']+k.get('ow2',0)
        draw(ob,I,ref,pl,t,f,s,fill=fill,out=ol if ol is not None else K_,bg=full,box=box,x={'c':None,'l':0,'r':None}[x],align=al,y=y,use=set(np.unique(sub).tolist())-{0,-1}|set(k.pop('extra',[])),**k)
CR=(255,255,222); HL=(0x31,0x39,0x39)
WP=['한손검','양손검','창','격투']
def bugei():
    for n,c0 in(('BUGEI_obj_down',2),('EQUIP_obj_down',3)):
        for i in range(4): B(n,c0+i,WP[i],(21,3,60 if i<2 else 50,18),[1] if (n[0]=='B' and i<3) or (n[0]=='E' and i<3) else [0],ol=HL,x='l')
    n='EQUIP_obj_down'
    for i in range(3): B(n,7+i,'보조%d'%(i+1),(21,3,60,18),[0],ol=HL,x='l')
    IC=[('BUGEI_obj_down',20,'전'),('BUGEI_obj_down',21,'특'),('BUGEI_obj_down',22,'비'),('BUGEI_obj_down',23,'오'),('EQUIP_obj_down',24,'전')]
    for n,c,t in IC:
        big,objs=(18,[3,4]) if n[0]=='B' else (22,[3,4])
        o=F2(n); S,_,_=o.layer(c,[0]); I,ref,pl=o.layer(big,objs); w=(S==8)|(S==15)|(S==3)
        W=((pl[np.maximum(I,0)]>200).all(2))&(I>0); s8=(o.layer(c,[0])[2][np.maximum(S,0)]>200).all(2)&(S>0)
        best=max(((W[y:y+16,x:x+16]==s8).sum(),x,y) for y in range(I.shape[0]-15) for x in range(I.shape[1]-15) if W[y:y+16,x:x+16].any()); print(n,c,'짝',best,s8.sum())
        def ic(cell,ob_,x,y):
            I_,ref_,pl_=o.layer(cell,ob_); sub=I_[y:y+16,x:x+16]; bgv=collections.Counter(sub[1:15,1:15][~((pl_[np.maximum(sub[1:15,1:15],0)]>90).any(1 if 0 else 2))].tolist()).most_common(1)[0][0] if cell!=c else collections.Counter(np.r_[sub[1,2:14],sub[14,2:14]].tolist()).most_common(1)[0][0]
            a=cover(t,'G',12)>0; h,w_=a.shape; X=(16-w_)//2; Y=(16-h)//2
            wh=int(collections.Counter(sub[(pl_[np.maximum(sub,0)]>200).all(2)].tolist()).most_common(1)[0][0])
            for j in range(1,15):
                for i in range(1,15):
                    if (x+i,y+j) in ref_: v=wh if (0<=j-Y<h and 0<=i-X<w_ and a[j-Y,i-X]) else bgv; o.put(ref_,x+i,y+j,int(v))
        ic(c,[0],0,0)
        if best[0]>235: ic(big,objs,best[1],best[2])
    for n,c in(('BUGEI_obj_down',89),('EQUIP_obj_down',136)): B(n,c,'상세',(23,1,50,13),[0])
    for n,c in(('BUGEI_obj_down',90),('EQUIP_obj_down',137)): B(n,c,'해제',(22,1,47,13),[0])
def member():
    n='MEMBERchange_down'; k=dict(x='l')
    b2=lambda b:(b[0],b[1]-8,b[2],b[3]-8)
    for t,b in(('공격력',(142,12,178,24)),('방어력',(142,24,178,36)),('기량',(142,36,178,48)),('체력',(32,24,58,36)),('필살',(32,36,58,48))): B(n,5,t,b2(b),[2,3,4,5],fill=9,**k)
    for i in range(4): B(n,7+i,WP[i],(17,0,F2(n).layer(7+i,None)[0].shape[1],16),None,ol=HL,x='l',bg=0)
    M(n,15,'정렬','S',17,W_,K_,1,objs=[0],align='c',box=(0,0,64,32),maxh=17)
    B(n,32,'멤버 결정',(1,13,56,25),None); B(n,33,'해제',(27,2,52,14),None); B(n,34,'그림전환',(28,2,78,14),None); B(n,35,'상반신',(26,2,78,14),None)
    ob=F2(n); I,ref,pl=ob.layer(36,None); a=cover('참가','NH',21,1,vert=True,maxw=20,maxh=46)>.5; h,w=a.shape
    for y in range(8,56):
        for x in range(7,25): 
            j=y-(64-h)//2; i=x-(32-w)//2; ob.put(ref,x,y,5 if 0<=j<h and 0<=i<w and a[j,i] else 3)
    for i,t in enumerate(ARMY):
        for n,c in(('MEMBERchange_down',37+i),('STATUS_down',11+i)):
            if n[0]=='S' and i>7: continue
            t2=t
            ob=F2(n); o=[k for k,q in enumerate(ob.C[c]) if q['sz']==(64,32)]
            M(n,c,t2,'S',21,W_,K_,1,objs=o,align='c',box=(0,3,64,31),maxh=22)
    n='MEMBERchange_down'
    for o,t in(([12,13],'원소군'),([10,11],'원술군'),([0,1],'여포대'),([2,3],'기타'),([8,9],'유비군'),([6,7],'조조군'),([4,5],'손권군'),([14,15],'동탁군')):
        H=F2(n).layer(51,o)[0].shape; M(n,51,t,'NB',12,(139,139,139),K_,1,objs=o,align='c',box=(0,0,H[1],16),maxh=13)
    ob=F2(n)
    for k,o in enumerate(ob.C[70]):
        if o['x']==min(q['x'] for q in ob.C[70]) : M(n,70,'유','NB',12,(139,139,139),K_,1,objs=[k],align='c',box=(0,0,16,16),maxh=13)
def etc():
    n='PASS_obj_down'; B(n,17,'뒤로',(17,3,50,28),None); B(n,18,'다음',(17,3,50,28),None); B(n,19,'결정',(8,3,46,28),None)
    PX(n,0,'다음',[0],'c',2,11 if 0 else int(F2(n).layer(0,[0])[0].max())); PX(n,0,'뒤로',[1],'c',2,int(F2(n).layer(0,[1])[0].max()))
    n='SAVE_obj_up'; ob=F2(n); I,ref,pl=ob.layer(9,None)
    bg=np.zeros_like(I); red=collections.Counter(I[5:12,5:35].ravel().tolist()).most_common(1)[0][0]
    for y in range(48):
        for x in range(48):
            r=((x-19.5)**2+(y-20)**2)**.5
            if r<18.3: bg[y,x]=red
            elif r<19.6: bg[y,x]=I[1:3,14:26].max() if 0 else collections.Counter([v for v in I[0:3,12:28].ravel().tolist() if v>0]).most_common(1)[0][0]
    draw(ob,I,ref,pl,'제패','NH',22,fill=W_,out=(150,60,20),ow=2,bg=bg,vert=True,maxw=26,maxh=43,x=8,align='l',y=1)
    B(n,10,'쉬움',(36,2,79,17),None,bg=('col',36))
    n='SCENARIO_obj_down'; B(n,3,'최고 기록',(33,8,91,28),None,'S',15,CR,K_,('col',91),maxh=14); B(n,5,'진행도',(24,12,60,33),None,bg=('col',62),y=5)
    ob=F2(n); I,ref,pl=ob.layer(4,None); rgb=pl[np.maximum(I,0)].astype(np.uint8)
    rows=[(27,44,'달성 시간'),(48,65,'최대 연격 수'),(69,86,'격파 수'),(90,107,'쓰러뜨린 무장'),(111,128,'영웅의 시련'),(134,153,'영웅도')]
    m=np.zeros(I.shape,np.uint8)
    for a,b,t in rows: m[a:b,22:97]=1
    # 선 행은 원본 유지
    q=rgb.astype(float).copy()
    for a,b,t in rows:
        for y in range(a,b):
            for x in range(22,97): q[y,x]=pl[I[y,x+ (97-x)//2*0+0]] 
    bg=I.copy()
    for a,b,t in rows: bg[a:b,22:97]=I[4:4+b-a,22:97]
    for a,b,t in rows: B(n,4,t,(22,a,97,b),None,'S',15,W_,K_,bg[a:b,22:97],x='l',maxh=14,extra=list(range(1,16)))
    for i in range(24): 
        t=NUM[i]; ob=F2(n); o=[k for k,q in enumerate(ob.C[44+i]) if q['pal']==1 and q['sz']==(32,32)]; M(n,44+i,t,'NH',18 if i<9 else 16,W_,K_,2,objs=o,align='c',box=(0,0,32,32))
    for c,t in((68,'외'),(80,'EX')):
        o=[k for k,q in enumerate(F2(n).C[c]) if q['pal']==1 and q['sz']==(16,32)]; M(n,c,t,'NH',15 if t=='외' else 10,W_,K_,1,objs=o,align='c',box=(0,0,16,32))
    n='STATUS_down'; B(n,33,'장비',(4,0,32,24),[5,6],'S',15,CR,K_,('col',3),y=7,maxh=14); B(n,33,'기심',(4,0,32,24),[2,3],'S',15,CR,K_,('col',3),y=7,maxh=14); B(n,33,'필살기',(4,0,50,32),[0],'S',15,CR,K_,('col',3),y=7,maxh=14)
    n='SAVE_obj_up'; o=[19,20,21,23,24]
    for i,t in enumerate(('캐릭터 수집률','장비품 수집률','기심 수집률')): B(n,5,t,(5,i*24,118,i*24+24),o,'S',15,CR,K_,('col',2),x='l',y=6,maxh=15)
    ob=F2(n); I,ref,pl=ob.layer(5,[0,6]); bg=I.copy()
    for y in range(0,34):
        for x in range(4,57):
            if x<I.shape[1] and y<I.shape[0]: bg[y,x]=1 if y>30-(x-6)*.18 else 0
    X=min(57,I.shape[1]); B(n,5,'기록',(4,4,X,34),[0,6],'NH',21,K_,(189,189,189),bg[4:34,4:X],ow=2,maxh=22)
    n='title_obj_down'; ob=F2(n)
    for o,t in(([3,4,5],'메인 게임'),([0,1,2],'나라뺏기 카드대전')): 
        I,ref,pl=ob.layer(32,o); M(n,32,t,'NH',16,K_,pl[15],2,objs=o,align='c',box=(0,0,I.shape[1],I.shape[0]),maxh=14 if len(o)==3 and t[0]=='메' else 16)
    n='jyunbi_menu_up'
    for t,b in(('공격력',(112,4,147,16)),('방어력',(112,16,147,28)),('기심',(112,28,147,40)),('체력',(1,16,25,28)),('필살',(1,28,25,40))): B(n,9,t,b,[0,1,2,3],bg=0,x='l')
    for i in range(4): B(n,25+i,WP[i],(17,0,F2(n).layer(25+i,None)[0].shape[1],16),None,ol=HL,x='l',bg=0)
    ob=F2(n); I,ref,pl=ob.layer(24,None); bg=I.copy(); bg[0:8,6:66]=0; bg[8:38,8:62]=14; bg[7,12:50]=14
    B(n,24,'출격',(6,0,66,39),None,'S',30,None,K_,bg[0:39,6:66],grad=grads((255,205,0),(255,172,0),(255,115,0)),maxh=30,ow=1)
    M('SITUATION_obj_up',1,'전장 상황',objs=[0,1],out=GO,align='c',maxh=13,s=14); M('DICTIONARY_up_obj',1,'무장 사전 모드',objs=[14,15,16],out=GO,align='c',maxh=13,s=14)
    n='RESULT_obj_down'
    for o,t in(([8],'달성 시간'),([5,6],'최대 연격 수'),([4],'격파 수'),([0,1],'쓰러뜨린 무장')):
        H=F2(n).layer(33,o)[0].shape; B(n,33,t,(0,0,H[1],H[0]),o,'S',15,CR,K_,('col',H[1]-1),x='l',y=9,maxh=14)
    B('RESULT_obj_up',49,'영웅의 시련',(0,0,72,32),[5,6],'S',14,CR,K_,0,x='l',y=9,maxh=13)
def battle():
    n='battle_obj_down'
    M(n,72,'연격','NH',16,None,(139,32,16),2,align='c',objs=[0,1],box=(0,0,32,24),grad=grads((255,255,238),(255,230,189),(255,180,106)),maxh=17)
    for c,t in((94,'전투 복귀'),(99,'기심록'),(105,'조작 설정'),(111,'철수')):
        ob=F2(n); o=[k for k,q in enumerate(ob.C[c]) if q['sz']!=(64,32)]; I,ref,pl=ob.layer(c,o); e=analyze(I,pl)[1]; M(n,c,t,'NH',14,1,e,2,objs=o,align='c',box=(0,2,I.shape[1],24),maxh=13)
    for c,t in((127,'개'),(129,'시')): 
        ob=F2(n); I,ref,pl=ob.layer(c,None); M(n,c,t,'S',38,None,(106,32,0),3,objs=list(range(len(ob.C[c]))),align='c',grad=grads((255,205,60),(255,164,0),(255,115,0)),maxh=36,box=(0,0,I.shape[1],I.shape[0]))
    M(n,133,'시간','NH',12,W_,K_,1,objs=[1],align='c',maxh=12)
    for c,t in((170,'자동'),(171,'반자동'),(172,'수동')): B(n,c,t,(16,0,47,16),None,'G9',10,fill=(0xb4,)*3,bg=('col',15),y=5)
    B(n,203,'전술 지침',(3,0,57,24),[7,8,9,10],'S',15,(246,246,205),K_,('col',1),x='c',y=7,maxh=14)
def ends():
    pass
if __name__=='__main__':
    if 'save' in sys.argv: menu();result();scen();save();jyunbi()
    bugei();member();etc();battle()
    from zz import Z
    L=[('MEMBERchange_down',c) for c in(5,34,36,70)]+[('SCENARIO_obj_down',4)]+[('STATUS_down',33),('RESULT_obj_down',33),('RESULT_obj_up',49)]+[('jyunbi_menu_up',c) for c in(9,24,25,28)]+[('jyunbi_menu_down',72)]+[('battle_obj_down',c) for c in(170,171,172,203)]
    Z('r1',L,z=2,W=1400,which='c')
    if 'save' in sys.argv:
        for o in F2.ALL.values(): o.save()
