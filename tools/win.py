import sys; sys.path.insert(0,'work')
from probe import *
import time,random
# win.py 상태 저장 PNG 시드 [내HP주소 적HP주소,적HP주소..] : 이동하며 공격 → 결과까지
st,out,png,seed=sys.argv[1:5]; me=int(sys.argv[5],16) if len(sys.argv)>5 else 0x233e14e; en=[int(x,16) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else [0x235df36]
random.seed(int(seed)); opn(glob.glob('*Korean).nds')[0]); run(10); emu.savestate.load_file(f'work/st/{st}.dst'); run(5)
sc=lambda: rl(0x2157774)&0xffff
W=lambda a,v: emu.memory.write_short(a,v)
r=lambda a: rl(a&~3)>>(8*(a&2))&0xffff
T=time.time(); ims=[]; last=None; tr=[sc()]; f=0; dead=0; saved=0
while time.time()-T<50 and len(ims)<40:
    if sc()==6 and not dead:
        if r(me)<3000: W(me,3000)
        for a in en:
            if r(a)>1: W(a,1)
        d=random.choice(['LEFT','RIGHT','UP','DOWN'])
        press(d,3,1); press(d,random.randint(8,22),1)
        for q in 'AAAXB'[:random.randint(3,5)]: press(q,4,6)
        if all(r(a)==0 for a in en): dead=1; emu.savestate.save_file(f'work/st/{out}d.dst'); print('\n처치',time.time()-T)
    else:
        run(25); f+=1
        if f%3==0 and f>8: press('A',5,5)
        g=grab(); v=np.asarray(g.convert('L').resize((64,96)),int)
        if last is None or np.abs(v-last).mean()>1.2: ims.append(g); last=v
    if sc()!=tr[-1]: tr.append(sc())
print('\n결',seed,dead,tr,len(ims))
if dead: sheet(ims or [grab()],f'work/shots/{png}.png',9); emu.savestate.save_file(f'work/st/{out}.dst')
else: grab().save(f'work/shots/{png}.png')
