"""현재 롬을 새로 부팅해 해금된 시나리오 목록/모드 선택 상태를 만든다: boot.py [J]"""
import sys; sys.path.insert(0,'work')
from probe import *
J=len(sys.argv)>1; pre='j' if J else ''
opn(glob.glob('*Japan).nds' if J else '*Korean).nds')[0])
emu.savestate.load_file; run(900); ims=[]
for k in('START','A'): press(k,8,150); ims.append(grab())
sc=lambda: rl(0x2157774)&0xffff
print('\n결 장면',sc(),hex(rl(0x215895c)))
for _ in range(14):
    if sc()==13: break
    press('A',8,130); ims.append(grab())
print('\n결 장면',sc())
emu.savestate.save_file(f'work/st/{pre}k1m.dst')
sheet(ims,f'work/shots/boot{pre}.png',8)
