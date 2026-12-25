import sys; sys.path.insert(0,'work')
from probe import *
import time,random
v,png=sys.argv[1],sys.argv[2]; random.seed(3); opn(glob.glob('*Korean).nds')[0]); run(10); emu.savestate.load_file('work/st/q23.dst'); run(200)
sc=lambda: rl(0x2157774)&0xffff
L={'a':[0x23440b0],'b':[0x23440b2],'c':[0x2345bac],'d':[0x2345bae],'e':[0x231def6,0x231def8,0x231defa]}[v]
T=time.time(); ims=[]; last=None; tr=[6]; n=0
r=lambda a: rl(a&~3)>>(8*(a&2))&0xffff
while time.time()-T<170:
    if sc()==6:
        for a in L:
            if r(a)>1: emu.memory.write_short(a,1)
        press(random.choice(['LEFT','RIGHT','UP','DOWN']),14,1)
        for q in 'AAAX': press(q,4,8)
        n+=1
        if n%8: continue
    else: run(60); press("A",5,12) if len(tr)>1 else None
    g=grab(); w=np.asarray(g.convert('L').resize((64,96)),int)
    if last is None or np.abs(w-last).mean()>1.2: ims.append(g); last=w
    if sc()!=tr[-1]: tr.append(sc())
print('\n결',v,tr,len(ims),[r(a) for a in L]); sheet(ims[:48],f'work/shots/{png}.png',8)
