import sys; sys.path.insert(0,'work')
from ed import *
MP='data/Pallette/Main_pal_ex.NCLR'
def FM(n,p=MP): 
    return F2(n,'data/OBJ',pal_=p)
def sync(n):
    """같은 셀을 쓰는 다른 형식(NCBR/NCGR) 파일에도 같은 그림을 넣음"""
    ob=FM(n); a=ob.gf; b=a[:-4]+('NCGR' if a.endswith('NCBR') else 'NCBR')
    if not os.path.exists(R+b): return
    o=CG(rd(b)); 
    for L in ob.C:
        for q in L:
            P=cellpix(ob.cg,[q],ob.mp); 
            try: Q=cellpix(o,[q],ob.mp)
            except Exception as e: print('동기화 불가',n,e); return
            for k,v in Q.items():
                if k in P and o.b8: o.d[v[3][0]]=P[k][0]
    os.makedirs('work/new/data/OBJ',exist_ok=True); open('work/new/'+b,'wb').write(bytes(o.d)); print('동기화',b)
if __name__=='__main__':
    from PIL import ImageDraw
    N=['chain_ex','chain_skill','main_btn_001','main_btn_003','main_btn_004','main_btn_005','main_cutin_003','main_cutin_004','main_cutin_005','main_cutin_007','main_mode_001','main_mode_002','main_mode_003','main_name_001','main_name_002','main_name_003','main_name_004','main_name_011','main_name_012','main_name_013','main_name_014','main_shikiri_002','main_win_001','main_win_002','main_yn_001','main_yn_011']
    it=[]
    for n in N:
        try:
            ob=FM(n); print(n,ob.gf,ob.cg.b8,ob.cg.bm,len(ob.C),[[(o['x'],o['y'],o['sz'][0],o['sz'][1],o['t'],o['pal']) for o in L[:6]] for L in ob.C[:4]])
            for c,L in enumerate(ob.C[:6]):
                if L: m=cellimg(ob.cg if len(sys.argv)>1 else ob.orig,L,ob.mp,ob.pal); it.append((n+':'+str(c),m.resize((m.width*2,m.height*2),0)))
        except Exception as e: print(n,repr(e))
    x=y=rh=0;pos=[]
    for t,m in it:
        if x+m.width>1400:x=0;y+=rh+14;rh=0
        pos.append((x,y,m,t));x+=max(m.width,90)+6;rh=max(rh,m.height)
    S=Image.new('RGB',(1400,y+rh+14),(40,0,60));d=ImageDraw.Draw(S)
    for x,y,m,t in pos:S.paste(m,(x,y+12));d.text((x,y),t[-14:],fill=(0,255,0))
    S.save('work/shots/n1.png');print(S.size)
