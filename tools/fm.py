import sys; sys.path.insert(0,'work')
from probe import *
# fm.py 상태 아래횟수 [프리미션] : 출격 준비 메뉴까지
out,n=sys.argv[1],int(sys.argv[2]); opn(glob.glob('*Korean).nds')[0]); run(10); emu.savestate.load_file('work/st/u14.dst'); run(5)
if len(sys.argv)>3: press('B',6,100); press('DOWN',6,20); press('A',6,200)
for _ in range(n): press('DOWN',5,20)
press('A',6,100)
for _ in range(60):
    s=rl(0x2157774)&0xffff
    if s==17: break
    if s==15: run(60); press('A',6,100)
    elif s==18: break
    else: press('START',6,40); press('A',6,30)
run(100); emu.savestate.save_file(f'work/st/{out}.dst'); print('\n결',rl(0x2157774)&0xffff)
