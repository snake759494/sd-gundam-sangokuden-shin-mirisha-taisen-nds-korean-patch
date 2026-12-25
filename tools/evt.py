import sys,time; sys.path.insert(0,'work')
from emu import *
import numpy as np, pickle
from PIL import ImageDraw
def rl(a): return emu.lib.desmume_memory_read_long(a)&0xffffffff
def cur(): return rl(0x2157774)&0xffff
part,tot,lo,hi,sec=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])
opn(glob.glob('*Korean).nds')[0]); run(10); T=time.time(); R={}
for n in range(lo+part,hi,tot):
    if time.time()-T>sec: print('남음',n); break
    emu.savestate.load_file('work/st/k1m.dst'); run(3)
    b=rl(0x215895c); emu.memory.write_short(b+0xf0,n)
    emu.memory.write_short(0x2157770,13); emu.memory.write_short(0x2157772,16); emu.memory.write_long(rl(0x2157778)+4,1)
    run(60); fr=[]; k=0; last=None; same=0; end='끝남'
    while 1:
        if cur()!=16: break
        run(26); g=grab(); v=np.asarray(g.crop((0,300,256,384)).convert('L').resize((64,21)),int)
        if last is None or np.abs(v-last).mean()>1.2: fr.append(g); same=0
        else: same+=1
        last=v; press('A',4,8); k+=1
        if same>25: end='멈춤'; break
        if k>260: end='김'; break
    R[n]=(end,k,len(fr),[fr[i] for i in sorted({len(fr)//8,len(fr)*3//8,len(fr)*5//8,len(fr)*7//8})] if fr else [])
pickle.dump(R,open(f'work/st/ev{lo}_{part}.pk','wb'))
