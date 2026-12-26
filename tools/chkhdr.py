"""배포 전 검사: 바뀐 파일의 구획 수·크기가 실제와 같은지(다르면 실기에서만 멈춘다), 글꼴 글자 번호가 범위 안인지"""
import sys; sys.path.insert(0,'work')
import ndspy.rom,glob,struct
from gfx import unlz
from nftr import NFTR
J=ndspy.rom.NintendoDSRom.fromFile(glob.glob('*Japan).nds')[0]);K=ndspy.rom.NintendoDSRom.fromFile(glob.glob('*Korean).nds')[0])
def st(d):
    if d[4:6]!=b'\xff\xfe' or len(d)<16: return None
    p,n=struct.unpack_from('<2H',d,12); k=0; t=[]
    while p+8<=len(d):
        s=struct.unpack_from('<I',d,p+4)[0]
        if s<8: break
        t.append(bytes(d[p:p+4])); p+=s; k+=1
    return n-k,p-len(d),struct.unpack_from('<I',d,8)[0]-len(d),t if d[:4]!=b'RTFN' else 0
c=bad=0
for i,(a,b) in enumerate(zip(J.files,K.files)):
    if a==b or i<3: continue
    try: x,y=(st(unlz(z)) if z[:1]==b'\x10' else st(z) for z in(bytes(a),bytes(b)))
    except Exception as e: print('오류',i,J.filenames.filenameOf(i),e); bad+=1; continue
    c+=1
    if x!=y: bad+=1; print('다름',i,J.filenames.filenameOf(i),x,y)
    if b[:4]==b'RTFN':
        f=NFTR(bytes(b)); n=len(f.glyph)
        if any(g>=n or g not in f.wid for g in f.map.values()) or struct.unpack_from('<H',f.finf,10)[0]>=n: bad+=1; print('글자 번호 초과',i)
print('결 구조 검사',c,'개, 이상',bad)
