import sys; sys.path.insert(0,'work')
from probe import *
import time
# 스테이지: 목록에서 A -> (이벤트는 START/A로 넘김) -> 출격 -> 전투
side={3:['LEFT','RIGHT'],5:['LEFT','RIGHT'],11:['RIGHT'],15:['LEFT','RIGHT'],16:['RIGHT'],19:['LEFT','RIGHT'],20:['RIGHT']}
L=[(n,'') for n in range(1,25)]+[(n,k) for n in side for k in side[n]]
p,t=int(sys.argv[1]),int(sys.argv[2]); T=time.time()
opn(glob.glob('*Korean).nds')[0]); run(10)
sc=lambda: rl(0x2157774)&0xffff
for i,(n,k) in list(enumerate(L))[p:p+1]:
    emu.savestate.load_file('work/st/u14.dst'); run(5)
    for _ in range(n-1): press('DOWN',5,20)
    if k: press(k,5,30)
    ims=[grab()]; press('A',6,100); tr=[sc()]; done=0; t1=time.time(); n6=0
    while time.time()-t1<22 and len(ims)<12:
        s=sc()
        if s!=tr[-1]: tr.append(s)
        if s==17: ims.append(grab()); touch(207,147,8,30); run(100)
        elif s==15: run(60); ims.append(grab()); press('A',6,100)
        elif s==16: press('START',6,40); press('A',6,30)
        elif s==6:
            n6+=1; run(90)
            if n6%2: ims.append(grab())
            if n6>5: press('START',5,20)
            press('A',5,10)
        else: ims.append(grab()); press('A',6,60)
    emu.savestate.save_file(f'work/st/q{i}.dst')
    print('\n결',i,n,k,tr); sheet(ims,f'work/shots/s{i}.png',6)
