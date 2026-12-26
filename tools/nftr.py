import struct
class NFTR:
    def __init__(s,d):
        s.d=d; s.hdr=d[:16]; p=16; s.maps=[]; s.wid={}
        fi=d.find(b'FNIF'); s.finf=d[fi:fi+struct.unpack_from('<I',d,fi+4)[0]]
        pg,pw,pm=struct.unpack_from('<3I',s.finf,16); s.enc=s.finf[15]
        s.cw,s.ch,s.cs,s.base,s.maxw,s.bpp,s.rot=struct.unpack_from('<BBHbBBB',d,pg)
        n=(struct.unpack_from('<I',d,pg-4)[0]-16)//s.cs
        s.glyph=[d[pg+8+i*s.cs:pg+8+(i+1)*s.cs] for i in range(n)]
        while pw:
            a,b,nx=struct.unpack_from('<HHI',d,pw)
            for i in range(a,b+1): s.wid[i]=struct.unpack_from('<bBb',d,pw+8+(i-a)*3)
            pw=nx
        s.map={}; s.mt=[]
        while pm:
            a,b,t,_,nx=struct.unpack_from('<HHHHI',d,pm); s.mt.append((hex(a),hex(b),t))
            if t==0:
                g0=struct.unpack_from('<H',d,pm+12)[0]
                for c in range(a,b+1): s.map[c]=g0+c-a
            elif t==1:
                for c in range(a,b+1):
                    g=struct.unpack_from('<H',d,pm+12+(c-a)*2)[0]
                    if g!=0xffff: s.map[c]=g
            else:
                k=struct.unpack_from('<H',d,pm+12)[0]
                for i in range(k):
                    c,g=struct.unpack_from('<HH',d,pm+14+i*4); s.map[c]=g
            pm=nx
    def bits(s,g):
        v=int.from_bytes(s.glyph[g],'big'); L=s.cs*8; m=(1<<s.bpp)-1
        return [[(v>>(L-s.bpp*(y*s.cw+x+1)))&m for x in range(s.cw)] for y in range(s.ch)]
    def pack(s,rows):
        v=0
        for r in rows:
            for x in r: v=v<<s.bpp|x
        return (v<<(s.cs*8-s.cw*s.ch*s.bpp)).to_bytes(s.cs,'big')
    def build(s,glyphs,default=0):
        """glyphs: {code:(rows,(l,w,a))}"""
        cs=sorted(glyphs); gl=b''.join(s.pack(glyphs[c][0]) for c in cs)
        wd=b''.join(struct.pack('<bBb',*glyphs[c][1]) for c in cs)
        pad=lambda b:b+b'\0'*(-len(b)%4)
        g=pad(struct.pack('<BBHbBBB',s.cw,s.ch,s.cs,s.base,s.maxw,s.bpp,s.rot)+gl)
        w=pad(struct.pack('<HHI',0,len(cs)-1,0)+wd)
        mp=pad(struct.pack('<HHHHI',0,0xffff,2,0,0)+struct.pack('<H',len(cs))+b''.join(struct.pack('<HH',c,i) for i,c in enumerate(cs)))
        f=bytearray(s.finf); q=16+len(f); pg=q+8; pw=pg+len(g)+8; pm=pw+len(w)+8
        struct.pack_into('<3I',f,16,pg,pw,pm)
        struct.pack_into('<H',f,10,cs.index(default) if default in glyphs else 0)
        o=bytes(f)+b'PLGC'+struct.pack('<I',len(g)+8)+g+b'HDWC'+struct.pack('<I',len(w)+8)+w+b'PAMC'+struct.pack('<I',len(mp)+8)+mp
        h=bytearray(s.hdr); struct.pack_into('<I',h,8,16+len(o)); struct.pack_into('<H',h,14,4)  # 구획 수: 게임이 이 수만큼 돌므로 실제와 같아야 한다(다르면 실기에서 멈춤)
        return bytes(h)+o
