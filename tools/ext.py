import ndspy.rom,glob,os
r=ndspy.rom.NintendoDSRom.fromFile(glob.glob('*(Japan).nds')[0])
def w(f,p):
    for i,n in enumerate(f.files):
        os.makedirs('work/ext/'+p,exist_ok=True); open('work/ext/'+p+n,'wb').write(r.files[f.firstID+i])
    for n,s in f.folders: w(s,p+n+'/')
w(r.filenames,'')
open('work/arm9.bin','wb').write(r.arm9)
import ndspy.code
a=r.loadArm9(); d=a.save(compress=False); open('work/arm9d.bin','wb').write(d)
print([(hex(s.ramAddress),hex(len(s.data))) for s in a.sections])
for k,o in r.loadArm9Overlays().items(): open(f'work/ov{k}.bin','wb').write(o.data); print(k,hex(o.ramAddress),hex(len(o.data)),hex(o.bssSize),o.compressed,o.fileID)
