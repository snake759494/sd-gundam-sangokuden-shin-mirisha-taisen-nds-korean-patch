import struct,glob,os
def load(p):
    d=open(p,'rb').read(); a,b,c=struct.unpack_from('<3I',d)
    off=struct.unpack_from(f'<{(b-a)//4}I',d,a); ids=struct.unpack_from(f'<{(c-b)//2}H',d,b)
    t=struct.unpack_from(f'<{(len(d)-c)//2}H',d,c)
    return off,ids,t
if __name__=='__main__':
    os.makedirs('work/jp',exist_ok=True)
    for p in sorted(glob.glob('work/ext/mess/*.dat')):
        off,ids,t=load(p); n=os.path.basename(p)[:-4]; out=[]; ctl={}
        for i,o in enumerate(off):
            e=off[i+1] if i+1<len(off) else len(t)
            s=''.join(chr(c) if c>=0x20 and not 0xd800<=c<0xf900 else {10:'\\n'}.get(c,f'<{c:X}>') for c in t[o:e])
            out.append(f'{i}\t{s}')
            for c in t[o:e]:
                if c<0x20 or 0xd800<=c<0xf900: ctl[c]=ctl.get(c,0)+1
        open(f'work/jp/{n}.txt','w',encoding='utf-8').write('\n'.join(out))
        print(n,'msgs',len(off),'ids',len(ids),'chars',len(t),'mono',all(x<=y for x,y in zip(off,off[1:])),{hex(k):v for k,v in ctl.items()})
