"""원본 이미지 위에 바뀐 파일만 다시 채워 헤더(CRC 4C18)와 모든 고정 위치를 원본과 같게 유지한다.
로더(플래시카트 커널, nds-bootstrap)는 헤더 CRC로 게임을 식별하므로 헤더가 1바이트도 달라지면 안 된다."""
import struct
def pack(src,files,ovt):
    o=open(src,'rb').read(); b=bytearray(o)
    fnt,fns,fat,fas,ot,ots=struct.unpack_from('<6I',o,0x40); used=struct.unpack_from('<I',o,0x80)[0]
    F=[struct.unpack_from('<2I',o,fat+8*i) for i in range(fas//8)]; assert len(F)==len(files) and len(ovt)==ots
    data0=min(a for a,e in F if a>fat); new=[None]*len(F)
    low=[i for i,(a,e) in enumerate(F) if a<data0]      # 오버레이: arm7 앞, 제자리
    for i in low:
        a,e=F[i]; nxt=min([x for x,_ in F if x>a]+[x for x in(struct.unpack_from('<I',o,0x30)[0],) if x>a]); n=len(files[i]); assert a+n<=nxt,('오버레이가 원래 자리를 넘음',i)
        b[a:nxt]=files[i]+b'\xff'*(nxt-a-n); new[i]=(a,a+n)
    p=data0
    for i in sorted((i for i in range(len(F)) if i not in low),key=lambda i:F[i]):
        f=files[i]; p=(p+0x1ff)&~0x1ff; 
        b[p:p+len(f)]=f; q=(p+len(f)+0x1ff)&~0x1ff; b[p+len(f):q]=b'\xff'*(q-p-len(f)); new[i]=(p,p+len(f)); p+=len(f)
    end=(p+0x1ff)&~0x1ff; assert p<=used,('원본 크기를 넘음',hex(p),hex(used)); b[end:used]=b'\xff'*max(0,used-end)
    b[used:]=o[used:]                                    # 끝의 서명과 채움 그대로
    for i,x in enumerate(new): struct.pack_into('<2I',b,fat+8*i,*x)
    b[ot:ot+ots]=ovt
    a7,a7s=struct.unpack_from('<I',o,0x30)[0],struct.unpack_from('<I',o,0x3c)[0]
    assert len(b)==len(o) and b[:0x4000]==o[:0x4000] and b[0x4000:ot]==o[0x4000:ot] and b[a7:a7+a7s]==o[a7:a7+a7s] and b[fnt:fnt+fns]==o[fnt:fnt+fns]
    print('데이터 끝 %x / 한도 %x'%(p,used)); return bytes(b)
