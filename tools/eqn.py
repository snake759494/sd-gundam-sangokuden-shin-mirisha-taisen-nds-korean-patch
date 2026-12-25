import sys; sys.path.insert(0,'work')
from probe import *
import time
# eq.py 이름 메뉴(1장비/2기심록) 멤버이동(R 횟수) 슬롯 시작 개수
nm,menu,mem,slot,st,n=sys.argv[1],*map(int,sys.argv[2:7])
opn(glob.glob('*Korean).nds')[0]); run(10); emu.savestate.load_file('work/st/Fm.dst'); run(3); b=rl(0x215895c)

for _ in range(mem): press('R',5,60)
for _ in range(menu): press('DOWN',5,20)
press('A',5,110)
for _ in range(slot): press('DOWN',5,20)
press('A',5,40); ims=[]; T=time.time()
for _ in range(st): press('DOWN',4,8)
for _ in range(n):
    if time.time()-T>60: break
    g=grab(); press('X',5,12); h=grab(); press('X',5,12)
    s=Image.new('RGB',(256,176)); s.paste(g.crop((0,212,256,312)),(0,0)) ; s.paste(g.crop((0,312,256,370)),(0,60)); s.paste(h.crop((0,312,256,370)),(0,118)); s=s.crop((0,0,256,176))
    ims.append(s); press('DOWN',4,14)
sheet(ims,f'work/shots/{nm}.png',7)
