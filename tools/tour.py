import sys; sys.path.insert(0,'work')
from probe import *
ims=[]
opn(glob.glob('*Korean).nds')[0]); run(10)
for s,keys in ((13,['DOWN','DOWN','DOWN']),(20,['A','B']),(21,['DOWN','DOWN','RIGHT']),(22,['A','DOWN','X','R']),(25,['A','DOWN']),(26,['A','DOWN']),(14,['DOWN','A'])):
    emu.savestate.load_file('work/st/k1m.dst'); run(5); go(s); run(150); ims.append(grab())
    for k in keys: press(k,6,70); ims.append(grab())
sheet(ims[:40],'work/shots/tour.png',8)
