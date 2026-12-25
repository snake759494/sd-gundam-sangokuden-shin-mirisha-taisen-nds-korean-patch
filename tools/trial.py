import sys; sys.path.insert(0,'work')
from probe import *
opn(glob.glob('*Korean).nds')[0]); run(10); ims=[]
for i in map(int,sys.argv[2:]):
    emu.savestate.load_file(f'work/st/q{i}.dst'); run(60); go(19); run(260); ims.append(grab())
sheet(ims,f'work/shots/{sys.argv[1]}.png',12)
