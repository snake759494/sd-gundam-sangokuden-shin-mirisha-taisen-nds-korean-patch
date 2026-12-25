import sys; sys.path.insert(0,'work')
from probe import *
import time,random
# roam.py 색인 초 : 전 방향으로 돌아다니며 싸우고, 하단 화면 중앙 배너/안내가 뜬 장면만 채집
i,sec=int(sys.argv[1]),float(sys.argv[2]); random.seed(i); opn(glob.glob('*Korean).nds')[0]); run(10); emu.savestate.load_file(f'work/st/q{i}.dst'); run(5)
sc=lambda: rl(0x2157774)&0xffff
r=lambda a: rl(a&~3)>>(8*(a&2))&0xffff
from ram import ram
u=ram(); me=[0x2000000+int(k)*4-12 for k in np.where((u[:-1]==0x12c096)&(u[1:]==0x12c096))[0]]; me=[(a,r(a)) for a in me if 300<r(a+2)<=r(a)]
T=time.time(); ims=[]; seen=[]; tr=[sc()]; d='RIGHT'; prev=None
while time.time()-T<sec and len(ims)<24:
    if sc()==6:
        for a,m in me: emu.memory.write_short(a+2,m)
        g0=grab().crop((0,30,256,170)); press(d,3,2); press(d,70,2); g1=grab(); v=np.asarray(g1.crop((0,0,256,190)).convert('L'),int)
        if prev is not None and np.abs(v-prev).mean()<.25: d=random.choice(['LEFT','RIGHT','UP','DOWN'])
        elif random.random()<.12: d=random.choice(['LEFT','RIGHT','UP','DOWN'])
        prev=v
        for q in random.choice(['AAAX','AAAB','B','AAL']): press(q,4,8)
    else: run(40); press('A',5,10)
    g=grab(); b=np.asarray(g.crop((20,204,236,300)).convert('L').resize((54,24)),int)
    if all(np.abs(b-s).mean()>14 for s in seen): seen.append(b); ims.append(g)
    if sc()!=tr[-1]: tr.append(sc())
print('\n결',i,tr,len(ims),len(me)); sheet(ims[:24],f'work/shots/r{i}.png',8)
