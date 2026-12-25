import sys; sys.path.insert(0,'work')
from emu import *
import numpy as np
def rl(a): return emu.lib.desmume_memory_read_long(a)&0xffffffff
def go(n):
    emu.memory.write_short(0x2157770,rl(0x2157774)&0xffff); emu.memory.write_short(0x2157772,n); emu.memory.write_long(rl(0x2157778)+4,1)
if __name__=='__main__':
    p,t=int(sys.argv[1]),int(sys.argv[2]); opn(glob.glob('*Korean).nds')[0]); run(10); ref={}; out=[]
    for scene in(14,18,22):
        for off in [None]+list(range(0,0xa40,0x20))[p::t]:
            emu.savestate.load_file('work/st/k1m.dst'); run(3); b=rl(0x215895c)
            if off is not None:
                for q in range(0,0x20,4): emu.memory.write_long(b+off+q,0x01010101)
            go(scene); run(260); g=np.asarray(grab().convert('L').resize((128,192)),int)
            if off is None: ref[scene]=g
            else:
                d=np.abs(g-ref[scene]).mean()
                if d>.6: out.append((scene,hex(off),round(float(d),1)))
    print('결과',out)
