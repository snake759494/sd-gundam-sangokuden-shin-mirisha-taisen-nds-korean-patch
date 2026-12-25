import sys; sys.path.insert(0,'work')
from mess import load
import collections,glob,os
def msgs(p):
    off,ids,t=load(p)
    for i,o in enumerate(off):
        yield i,list(t[o:(off[i+1] if i+1<len(off) else len(t))])
def ruby(m):
    out=[];k=0;bad=0
    while k<len(m):
        if m[k]==0xd:
            n=m[k+2]>>8; out+= m[k+3:k+3+n]; k+=3+n
        else: out.append(m[k]);k+=1
    return out
if __name__=='__main__':
    for p in sorted(glob.glob('work/ext/mess/*.dat')):
        n=os.path.basename(p)[:-4]; C=collections.Counter(); ex={}
        out=[]; tot=0
        for i,m in msgs(p):
            r=ruby(m); z=r[:-1] if r and r[-1]==0 else r+[ord('?')]
            s=''.join({10:'/'}.get(c) or (chr(c) if c>=32 else f'<{c:X}>') for c in z)
            for c in z:
                if c<32 and c!=10: C[c]+=1; ex.setdefault(c,[]).append(f'{i}:{s[:40]}')
            out.append(f'{i}\t{s}'); tot+=len(s)
        open(f'work/jp/{n}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
        print('##',n,tot,'uniq',len(set(x.split('\t')[1] for x in out)))
        for c in sorted(C): print('  ',hex(c),C[c],ex[c][:4])
