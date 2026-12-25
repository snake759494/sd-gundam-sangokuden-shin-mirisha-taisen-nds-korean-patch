"""사용: go.py ROM(j|k) IN OUT PNG "명령;명령" — t x,y / k KEY / h KEY,n / w N / s(캡처) / r n,KEY"""
import sys; sys.path.insert(0,'work')
from emu import *
import time
rom,i,o,png,cmd=sys.argv[1:6]
opn(glob.glob('*Korean).nds' if rom=='k' else '*Japan).nds')[0]); run(10)
if i!='-': emu.savestate.load_file(f'work/st/{i}.dst'); run(5)
T0=time.time(); ims=[]
for c in cmd.split(';'):
    c=c.strip()
    if not c: continue
    if time.time()-T0>50: print('시간초과',c); break
    a=c[1:].strip()
    if c[0]=='t': x,y=map(int,a.split(',')); touch(x,y,8,30)
    elif c[0]=='k': press(a,6,30)
    elif c[0]=='h': k,n=a.split(','); press(k,int(n),2)
    elif c[0]=='w': run(int(a))
    elif c[0]=='s': ims.append(grab())
    elif c[0]=='r':
        n,k=a.split(',')
        for _ in range(int(n)): press(k,6,40); ims.append(grab())
if not ims: ims=[grab()]
if png!='-': sheet(ims,f'work/shots/{png}.png',min(6,len(ims)))
if o!='-': emu.savestate.save_file(f'work/st/{o}.dst')
print('소요',round(time.time()-T0,1))
