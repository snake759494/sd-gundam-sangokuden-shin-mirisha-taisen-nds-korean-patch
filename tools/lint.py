import sys; sys.path.insert(0,'work')
from trans import *; from nftr import NFTR
FN={'MessScenario':'LC12_SC','MessMode':'LC12','MessMenu':'LC12_BT','MissionTxt':'LC12_BT','MessEvent':'LC12','MessStaffRoll':'LC12_SF','MessBTokugi':'LC12_BTOKUGI'}
def W(f,s):
    s=re.sub('<[^>]*>','',s); return sum(f.wid[f.map[ord(c)]][2] if ord(c) in f.map else 13 for c in s)
for n,fn in FN.items():
    a=NFTR(open(f'work/ext/{fn}.NFTR','rb').read()); b=NFTR(open(f'work/new/{fn}.NFTR','rb').read())
    g={}
    for i,s in JP[n].items():
        k=tr(s)
        if k is None: continue
        jl=s.split('/'); kl=k.split('/')
        if n=='MessMode' and 1384<=i<=1433: continue
        w1=max(W(a,x) for x in jl); w2=max(W(b,x) for x in kl)
        g[s]=(i,len(jl),len(kl),w1,w2,k)
    mx=max(v[3] for v in g.values()); big=[v for v in g.values() if v[4]>max(v[3],{'MessScenario':228,'MessMode':0}.get(n,0))+2]
    ln=[v for v in g.values() if v[2]>v[1] and v[2]>2]
    print('##',n,'원문최대',mx,'초과',len(big),'줄수증가',len(ln))
    for v in big[:int(sys.argv[1])]+ln[:15]: print('  ',v)
    if n=='MessScenario': print(max(v[4] for v in g.values()))
