import sys; sys.path.insert(0,'work')
import struct,glob,os,re,shutil,time
import ndspy.rom,ndspy.code
from PIL import Image,ImageDraw,ImageFont
from nftr import NFTR
from mess import load
from dump2 import msgs,ruby
from trans import JP,tr,KJ
OUT='work/new'
SRC=glob.glob('*(Japan).nds')[0]; DST=SRC.replace('(Japan)','(Korean)')
def enc(s):
    s=re.sub('<([0-9A-F]+)>',lambda m:chr(int(m[1],16)),s.replace('/','\n'))
    return [ord(c) for c in s]
def han(s):  # 전각 공백 → 반각(문장 중간)
    return s
_w0=NFTR(open('work/ext/LC12.NFTR','rb').read())
def wd(t,ko):
    n=0
    for c in re.sub('<[0-9A-F]+>','',t):
        o=ord(c)
        n+=12 if 0xac00<=o<=0xd7a3 else 5 if ko and o==32 else _w0.wid[_w0.map[o]][2] if o in _w0.map else 12
    return n
def pad(j,k):
    """~ 를 원문 같은 줄의 공백 뒤 글자와 같은 x좌표까지의 공백으로"""
    J=j.split('/');K=k.split('/'); assert len(J)==len(K),(j,k)
    for q,(a,b) in enumerate(zip(J,K)):
        if '~' not in b: continue
        m=re.match('(.*?[^ \u3000])([ \u3000]+)',a); h,t=b.split('~',1); d=wd(m[0],0)-wd(h,1)
        A=min(((abs(12*u+5*v-d)+(3 if 12*u+5*v<d else 0),v,u) for u in range(12) for v in range(1,6)))
        K[q]=h+'\u3000'*A[2]+' '*A[1]+t; LOG.append((K[q],d,12*A[2]+5*A[1]))
    return '/'.join(K)
LOG=[]
def wrap(k,W=106,mx=5):
    h,b=k.split('/',1); L=[''];
    for w in b.replace('/',' ').split(' '):
        t=(L[-1]+' '+w).strip()
        if wd(t,1)<=W: L[-1]=t
        else: L.append(w)
    # 낱말 단위로 넘치면 글자 단위로 채움
    if len(L)>mx:
        L=['']
        for c in b.replace('/',' '):
            if wd(L[-1]+c,1)>W and c not in '.,!?』」': L.append('')
            if not(c==' ' and L[-1]==''): L[-1]+=c
    if len(L)>mx: OVER.append((len(L),k))
    return h+'/'+'/'.join(L)
OVER=[]
use={}
def mess():
    os.makedirs(OUT+'/mess',exist_ok=True)
    for p in sorted(glob.glob('work/ext/mess/*.dat')):
        n=os.path.basename(p)[:-4]; off,ids,t=load(p); u=use.setdefault(n,set())
        if 'Rubi' in n:
            continue
        o2=[];T=[]
        for i,m in msgs(p):
            k=tr(JP[n][i]); o2.append(len(T))
            if k is None: x=ruby(m)
            else:
                if n in('MessMode','MessMenu') and '~' in k and not re.search('[~～]',JP[n][i]): k=pad(JP[n][i],k)
                if '／' in JP[n][i] and '/' not in JP[n][i]: k=k.replace('/','／')
                if n=='MessMode' and JP[n][i].startswith('■解説/'): k=wrap(k)
                x=enc(k)
                sp=[c for c in m if c in(10,0x2f)]
                if 0x2f in sp and len(sp)==k.count('/'):   # 원문에 글자로 있던 '/'
                    q=iter(sp); x=[next(q) if c==10 else c for c in x]
                tail=1 if m and m[-1]==0 else 0
                x+= [0]*tail
            T+=x; u|={c for c in x if c>31}
        d=open(p,'rb').read(); a,b,c=struct.unpack_from('<3I',d)
        r=struct.pack('<3I',a,b,c)+struct.pack(f'<{len(o2)}I',*o2)+d[a+4*len(o2):c]+struct.pack(f'<{len(T)}H',*T)
        open(f'{OUT}/mess/{n}.dat','wb').write(r)
        print(n,len(d),'→',len(r))
G={}
def glyph(ft,sz,ch,w,h,dx,dy):
    f=G.setdefault((ft,sz),ImageFont.truetype(f'work/{ft}.ttf',sz))
    im=Image.new('1',(w,h)); ImageDraw.Draw(im).text((dx,dy),ch,font=f,fill=1)
    return [[1 if im.getpixel((x,y)) else 0 for x in range(w)] for y in range(h)]
def shadow(r):
    h=len(r);w=len(r[0])
    return [[1 if r[y][x] else 2 if any(0<=y-b and 0<=x-a and r[y-b][x-a] for a,b in((1,0),(0,1),(1,1))) else 0 for x in range(w)] for y in range(h)]
FT={'LC12':['MessMode','MessEvent','MessDeBug','MessMenu'],'LC12_SC':['MessScenario'],'LC12_BT':['MessMenu','MissionTxt','MessName'],'LC12_BTOKUGI':['MessBTokugi'],'LC12_SF':['MessStaffRoll'],
 'LC10':['MessMode','MessEvent','MessDeBug','MessMenu'],'LC10_SC':['MessScenario'],'LC10_BT':['MessMenu','MissionTxt','MessName'],'LC10_BTOKUGI':['MessBTokugi']}
def fonts():
    for n,fs in FT.items():
        d=open(f'work/ext/{n}.NFTR','rb').read(); f=NFTR(d); big='12' in n
        need=set().union(*(use[x] for x in fs)); g={}
        for c,i in f.map.items():
            if c in need or ((c<0x3400 or c>=0xff00) and not (n in('LC12_BTOKUGI','LC10_BTOKUGI','LC12_SF') and 0x3040<=c<0x3100)): g[c]=(f.bits(i),f.wid[i])
        for c in need:
            if 0xac00<=c<=0xd7a3:
                if big: g[c]=(shadow(glyph('Galmuri11',12,chr(c),f.cw,f.ch,0,0)),(1,12,12))
                else: g[c]=(glyph('Galmuri9',10,chr(c),f.cw,f.ch,0,-1),(1,9,10))
        if 32 in g: r,(l,w,a)=g[32]; g[32]=(r,(0,w,5 if big else 4))
        miss=[chr(c) for c in need if c not in g]
        # 원본에 없는 글자는 그려 넣음
        for ch in miss:
            r=glyph('Galmuri11' if big else 'Galmuri9',12 if big else 10,ch,f.cw,f.ch,0,0 if big else -1)
            w=max([x+1 for q in r for x,v in enumerate(q) if v] or [4])
            g[ord(ch)]=(shadow(r) if big else r,(0,w,w+1))
        r=f.build(g,0x3000 if 0x3000 in g else 32)
        open(f'{OUT}/{n}.NFTR','wb').write(r)
        print(n,len(d),'→',len(r),'글자',len(g),'추가',''.join(miss))
def rom():
    r=ndspy.rom.NintendoDSRom.fromFile(SRC); k=0
    for dp,_,fs in os.walk(OUT):
        for x in fs:
            q=os.path.relpath(os.path.join(dp,x),OUT).replace('\\','/')
            if q=='arm9.bin': r.arm9=open(os.path.join(dp,x),'rb').read(); continue
            i=r.filenames.idOf(q)
            if i is None and q.startswith('ov'): i=int(q[2])
            r.files[i]=open(os.path.join(dp,x),'rb').read(); k+=1
    import ov1b
    o=r.loadArm9Overlays(); o[1].data=ov1b.build(OUT,glyph); r.files[r.filenames.idOf('data/Font/Font.NFTR')]=open(OUT+'/data/Font/Font.NFTR','rb').read()
    if os.path.exists('work/ov0k.bin'): o[0].data=open('work/ov0k.bin','rb').read(); r.files[o[0].fileID]=o[0].save(compress=True)
    r.files[o[1].fileID]=o[1].save(compress=True); r.arm9OverlayTable=ndspy.code.saveOverlayTable(o)
    import pack_rom; open(DST,'wb').write(pack_rom.pack(SRC,r.files,r.arm9OverlayTable)); print('롬 저장',k,os.path.getsize(DST))
if __name__=='__main__':
    mess(); fonts(); rom()
