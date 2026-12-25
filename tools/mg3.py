import sys; sys.path.insert(0,'work')
from emu import *
from ram import ram
import numpy as np,time,random
png,seed,who=sys.argv[1],int(sys.argv[2]),sys.argv[3]; random.seed(seed); opn(glob.glob('*Korean).nds')[0]); run(900); press('START',8,150); press('DOWN',8,40); press('A',8,200); press('A',8,150); press('A',8,200)
for _ in range(12): press('A',8,60)
H=[]
def snap(): return ram().view('<u2').astype(int)
c=(p:=snap())==4000; T=time.time()
while time.time()-T<60:
    for _ in range(10): press('A',5,25)
    q=snap(); hit=np.where(c&(q!=4000)&(q<4000)&(q>=2000)&(q%10==0))[0]
    if len(hit): break
print('\n결',[(hex(0x2000000+int(i)*2),int(q[i])) for i in hit][:20])
i=int(hit[0]); print('결 근처',[(hex(0x2000000+x*2),int(q[x])) for x in range(i-3000,i+3000) if p[x]==4000])
best=[i]
b=0x21ed74a; O=[0x21ed86a,0x21ed9ea,0x21edb6a]; sel={'com':[],'all':[b]+O,'win':O,'lose':[b],'none':[],'draw':[]}[who]
for a in sel: emu.memory.write_short(a,50)
import builtins
T=time.time(); ims=[]; seen=[]
while time.time()-T<75:
    if who!='x':
        for a,v in zip([b]+O,{'draw':(0,0,0,0),'com':(0,0,0,900)}[who]): emu.memory.write_short(a,v)
    press('A',5,25); g=grab()
    v=np.asarray(g.convert('L').resize((32,48)),int)
    if all(np.abs(v-s).mean()>5 for s in seen): seen.append(v); ims.append(g)
print('결',len(ims)); sheet(ims[:24],f'work/shots/{png}.png',8)
