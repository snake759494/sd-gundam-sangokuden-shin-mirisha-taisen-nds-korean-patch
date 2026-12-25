import re
for f,b in (('arm9d',0x2000000),('ov0',0x20481e0),('ov1',0x20481e0),('ov2',0x2158c80)):
    d=open(f'work/{f}.bin','rb').read()
    S=[]
    for m in re.finditer(rb'(?:[\x81-\x9f\xe0-\xea][\x40-\x7e\x80-\xfc]|[\x20-\x7e\n]){3,}\0',d):
        try: s=m.group()[:-1].decode('cp932')
        except: continue
        if len(re.findall('[\u3040-\u30ff\u4e00-\u9fff]',s))>=2: S.append((m.start()+b,s))
    U=[]
    for m in re.finditer(rb'(?:[\x20-\x7e\x0a]\0|[\x00-\xff][\x30\x4e-\x9f\xff]){3,}\0\0',d):
        s=m.group()[:-2].decode('utf-16le','replace')
        if len(re.findall('[\u3040-\u30ff]',s))>=2: U.append((m.start()+b,s))
    open(f'work/jp/bin_{f}.txt','w').write('\n'.join(f'{a:x}\t{s!r}' for a,s in S+U))
    print(f,'sjis',len(S),'u16',len(U))
