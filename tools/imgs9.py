"""결과 화면 제목: 원본 큰 글자 자리(17~30행)에 맞춰 다시 그림"""
import sys; sys.path.insert(0,'work')
from imgs2 import *
import shutil
def fresh(n):
    ob=F2(n); shutil.copy('work/new/'+ob.gf,'work/st/_t.bin'); ob.cg=CG(unlz(open('work/new/'+ob.gf,'rb').read()) if open('work/new/'+ob.gf,'rb').read(1)==b'\x10' else open('work/new/'+ob.gf,'rb').read()); return ob
n='RESULT_obj_down'; ob=fresh(n)
for o,t in(([8],'달성 시간'),([5,6],'최대 연격 수'),([4],'격파 수'),([0,1],'쓰러뜨린 무장')):
    H=ob.layer(33,o)[0].shape; bg=np.zeros(H,int); bg[13:18]=1; bg[18:]=2; bg[:,H[1]-1]=ob.layer(33,o)[0][:,H[1]-1]
    B(n,33,t,(0,0,H[1],H[0]),o,'S',15,CR,K_,bg,x='l',y=16,maxh=14,dx=4)
m='RESULT_obj_up'; o2=fresh(m); H=o2.layer(49,[5,6])[0].shape
B(m,49,'영웅의 시련',(0,0,72,32),[5,6],'S',15,CR,K_,np.where(o2.layer(49,[5,6])[0]<0,-1,0),x='l',y=16,maxh=14,dx=2)
if 'save' in sys.argv: ob.save(); o2.save()
# 능력치 화면의 특·비·오 아이콘
s=fresh('STATUS_down')
for c,t in((66,'특'),(67,'비'),(68,'오')):
    I,ref,pl=s.layer(c,[0]); v=pl[np.maximum(I,0)]
    bg=collections.Counter(np.r_[I[1,2:14],I[14,2:14]].tolist()).most_common(1)[0][0]; wh=int(collections.Counter(I[(v>200).all(2)].tolist()).most_common(1)[0][0])
    a=cover(t,'G',12)>0; h,w=a.shape; X=(16-w)//2; Y=(16-h)//2
    for j in range(1,15):
        for i in range(1,15): s.put(ref,i,j,wh if 0<=j-Y<h and 0<=i-X<w and a[j-Y,i-X] else int(bg))
if 'save' in sys.argv: s.save()
