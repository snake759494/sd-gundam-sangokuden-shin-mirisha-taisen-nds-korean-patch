import pickle,glob
from PIL import Image,ImageDraw
R={}
for f in glob.glob('work/st/ev*_*.pk'): R.update(pickle.load(open(f,'rb')))
print(len(R),'비정상',[(n,R[n][:3]) for n in sorted(R) if R[n][0]!='끝남'],'빈 대본',[n for n in sorted(R) if not R[n][2]])
A=[(n,g.crop((0,312,256,384))) for n in sorted(R) for g in R[n][3]]
W,H,C=256,72,6; k=0; per=C*24
for s in range(0,len(A),per):
    S=Image.new('RGB',(C*(W+2),24*(H+2)),(255,0,255)); d=ImageDraw.Draw(S)
    for i,(n,g) in enumerate(A[s:s+per]): x,y=i%C*(W+2),i//C*(H+2); S.paste(g,(x,y)); d.text((x+200,y+1),str(n),fill=(0,255,255))
    S.save(f'work/shots/ev{k}.png'); k+=1
print(len(A),k,'장')
