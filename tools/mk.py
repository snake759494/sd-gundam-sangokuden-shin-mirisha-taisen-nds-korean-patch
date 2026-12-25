import sys; sys.path.insert(0,'work')
from probe import *
opn(glob.glob('*Korean).nds')[0]); run(10); emu.savestate.load_file('work/st/k1m.dst'); run(3); b=rl(0x215895c)
for lo,hi in((0x680,0x780),(0x880,0x900)):
    for q in range(lo,hi,4): emu.memory.write_long(b+q,0xffffffff)
go(14); run(300); emu.savestate.save_file('work/st/u14.dst')
