import sys; sys.path.insert(0,'work')
from probe import *
import time
opn(glob.glob('*Korean).nds')[0]); run(10); emu.savestate.load_file('work/st/k1m.dst'); run(5); go(28); T=time.time(); ims=[]; tr=[]; n=0
while time.time()-T<55:
    run(240); n+=1; s=rl(0x2157774)&0xffff
    if not tr or tr[-1][0]!=s: tr.append((s,n*4))
    ims.append(grab())
    if len(tr)>1 and n>20 and tr[-1][0]!=28: 
        for _ in range(3): run(120); ims.append(grab())
        break
print('\n결',tr,len(ims)); k=max(1,len(ims)//40); sheet(ims[::k][:44],'work/shots/staff.png',11)
