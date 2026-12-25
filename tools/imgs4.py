import sys; sys.path.insert(0,'work')
from imgs3 import *
CUT=dict(bunshu='폭염투무',choukou='조권옥련장',chouryou='열인대선륜',ganryou='금강류아',kakouen='옥라환',kakutou_n='격승추',kanu='귀아백렬격',k_kanu='귀아백렬격',kirei='여아강렬섬',kou='권패폭쇄',m_sonken='쌍호파인',r_chohi='폭렬대뇌사',ryofu='선풍대열참',ryubi='성룡참',shibai='풍익참',sonken='쌍호파인',sonsaku='천화강렬혼',sousou='대 홍련참',taisiji='강렬멸쇄진',chohi='폭렬대뇌사',choun='진공신',chousen='호접난무',kakouton='사류교참공',kannei='교아창영참',katate_n='파군참',koshin='예아격정참',koumei='폭황 열우',moukaku='신권폭쇄',r_ryubi='성룡참',ryomou='벽충열파',ryuhou='승룡참',shokou='화천루',shuyu='백려섬',sonken_papa='맹호수열패',souken_n='무한참',sousou2='대 홍련참',yari_n='선천창')
def cut():
    for n,t in CUT.items():
        ob=F2('battle_cut_'+n); cs=[5,18,31] if len(t)==3 else [5,18,44,57] if len(t)==4 else [5,18,31,44,57]
        for c,ch in zip(cs,t):
            if ch!=' ': glyph(ob,c,None,ch)
    ob=F2('battle_cut_shukuyu')
    for c,o,ch in((5,None,'비'),(18,[1],'사'),(18,[0],'문'),(31,None,'만'),(44,None,'다'),(57,None,'라')): glyph(ob,c,o,ch)
def glyph(ob,c,o,ch):
    I,ref,pl=ob.layer(c,o); pl=ob.pal[0:256]; pl=np.array(pl,float); wipe(ob,c,o)
    ys,xs=np.nonzero(I>0); cx=(xs.min()+xs.max())/2; cy=(ys.min()+ys.max())/2
    a=cover(ch,'NH' if 0 else 'S',56,maxw=min(50,I.shape[1]-6),maxh=50); a=np.pad(np.minimum(1,np.maximum(a,np.roll(a,1,1)*.7) if 0 else a),2); O=dil(a,2); h,w=a.shape
    px=int(max(0,min(I.shape[1]-w,round(cx-w/2)))); py=int(max(0,min(I.shape[0]-h,round(cy-h/2)))); cand=np.arange(225,240)
    for j in range(h):
        for i in range(w):
            if O[j,i]<.4 or (px+i,py+j) not in ref: continue
            v=225 if a[j,i]>.92 else 239 if a[j,i]<.08 else int(cand[((pl[cand]-255*(1-a[j,i]))**2).sum(1).argmin()])
            ob.put(ref,px+i,py+j,v)
BN=dict(bachou='마초 블루 데스티니',bagengi='마원의 자쿠',bunshu='문추 가즈엘',chinkyu='진궁 메리크리우스',chohi='장비 건담',choukou='장합 자쿠Ⅲ',choun='조운 건담',chouryou='장료 겔구그',chousen='초선 큐베레이',enjutu='원술 즈사',enshou='원소 바우',ganryou='안량 가즈알',k_kanu='귀아장 관우 건담',kakouen='하후연 다라스',kakouton='하후돈 기로스',kannei='감녕 켐퍼',kanu='관우 건담',kayu='화웅 잔넥',kirei='기령 한마한마',koshin='호진 걍',kou='항우 턴X',kougai='황개 구프',koujun='고순 바이에이트',koumei='공명 리 가지',m_sonken='맹호장 손권 건담',moukaku='맹획 건담',r_chohi='뇌장 장비 건담',r_ryubi='용장 유비 건담',ryofu='여포 톨기스',ryomou='여몽 디제',ryubi='유비 건담',ryubi_gold='유비 건담',ryuhou='유방 유비 건담',shibai='사마의 사자비',shokou='손상향 가베라',shukuyu='축융 건담',shuyu='주유 백식',sonken='손권 건담',sonken_papa='손견 제피랜서스',sonsaku='손책 사이살리스',sousou='조조 건담',sousou2='홍련장 조조 건담',taisiji='태사자 돔',teni='전위 앗시마',toutaku='동탁 자쿠',enjutu_hei='부대병 (원술군)',enshou_hei='부대병 (원소군)',gou_hei='부대병 (손권군)',kiga_hei='부대병 (조조군)',koukin_hei='부대병 (황건적)',shou_hei='부대병 (유비군)',toutaku_hei='부대병 (동탁군)')
def bust():
    import colorsys
    for pre,cc,n,t in [(p,c,n,t) for p,c in(('BUST_sel_',1),('BUST_up_',4)) for n,t in BN.items()]:
        if not os.path.exists(R+f'2d/{pre}{n}.CNCE'): print('없음',pre+n); continue
        ob=F2(pre+n,pal_='2d/BUST_'+n+'.CNCL' if os.path.exists(R+'2d/BUST_'+n+'.CNCL') else None); I,ref,pl=ob.layer(cc,None); wipe(ob,cc); H,W=I.shape
        P=t.split(); k=2 if t.split()[0].endswith('장') and len(P)==3 or n=='ryuhou' else 1
        A=[]; 
        for i,w in enumerate(P):
            big=i<k; A.append(cover(w,'S',23 if big else 17,maxh=23 if big else 17))
            if i<len(P)-1: A.append(5 if i==k-1 else 4)
        tw=sum(a if isinstance(a,int) else a.shape[1] for a in A); hh=max(a.shape[0] for a in A if not isinstance(a,int)); C=np.zeros((hh,tw)); x=0
        for a in A:
            if isinstance(a,int): x+=a; continue
            C[hh-a.shape[0]:,x:x+a.shape[1]]=a; x+=a.shape[1]
        ys,xs=np.nonzero(I>0)
        if tw>W-6: C=cv2.resize(C,(W-6,hh),interpolation=cv2.INTER_AREA)
        tw=C.shape[1]; cx=(xs.min()+xs.max()+1)/2; px=int(max(0,min(W-tw-6,round(cx-tw/2-3)))); py=max(0,min(H-hh-6,int(round(25-hh/2-3))))
        use=sorted(set(I[I>0].tolist())); cnt=collections.Counter(I[I>0].tolist()); u=np.array(use); 
        def sc(v): r,g,b=pl[v]/255; h,s,l=colorsys.rgb_to_hsv(r,g,b); return s*l*min(1,cnt[v]/25)
        sat=pl[max(use,key=sc)]; blk=pl[min(use,key=lambda v:pl[v].sum()+(0 if cnt[v]>20 else 200))]
        a=np.pad(C,3); o1=dil(a,1); o2=dil(a,2+0,False); sh=np.roll(np.roll(o2,1,0),1,1); o2=np.maximum(o2,sh)
        g=grads((255,255,255),(255,255,255),255-(255-sat)*.45)
        for j in range(a.shape[0]):
            for i in range(a.shape[1]):
                if o2[j,i]<.35 and o1[j,i]<.35: continue
                col=blk*(1-min(1,o1[j,i]*1.2))+sat*min(1,o1[j,i]*1.2); col=col*(1-a[j,i])+g((j-3)/hh)*a[j,i]
                if (px+i,py+j) in ref: ob.put(ref,px+i,py+j,int(u[((pl[u]-col)**2).sum(1).argmin()]))
        if n=='ryubi_gold':
            s=cover('삼위일체','G',12)>0; w=u[pl[u].sum(1).argmax()]
            for j,i in zip(*np.nonzero(s)):
                if (72+i,0+j) in ref: ob.put(ref,72+i,j,int(w))
if __name__=='__main__':
    import cv2
    if sys.argv[1]=='cut':
        cut(); import cutsheet; cutsheet.sheet(0,'d0','cg');cutsheet.sheet(1,'d1','cg')
    else:
        bust(); from zz import Z
        Z('b1',[('BUST_sel_'+n,1) for n in BN if os.path.exists(R+'2d/BUST_sel_'+n+'.CNCE')],z=2,W=1300,which='c'); Z('b2',[('BUST_up_'+n,4) for n in BN if os.path.exists(R+'2d/BUST_up_'+n+'.CNCE')],z=2,W=1300,which='c')
    if 'save' in sys.argv:
        for o in F2.ALL.values(): o.save()
