import sys; sys.path.insert(0,'work')
from bg import *
W_=(255,255,255); SH=(0,30,30)
def D(n): return BG(n,'data/BG','data/BG/'+n+'.NCLR',g='data/BG/'+n+'.NCGR')
k=D('main_kabe_001').org; out=[]
b=D('main_bg_001'); print('벽 일치',np.abs(b.org[120:180]-k[120:180]).mean())
for x0,y0,x1,y1 in((40,2,250,24),(174,84,202,110),(228,84,248,110)): b.img[y0:y1,x0:x1]=k[y0:y1,x0:x1]
for x,t in((58,'군세'),(110,'병력'),(151,'계략'),(192,'버린패'),(232,'남은패')): b.text(t,'NH',14,x,16,W_,SH,1,align='c',maxh=12,maxw=37)
b.text('남음','NH',14,176,101,W_,SH,1,maxh=12,maxw=26); b.text('장','NH',14,238,101,W_,SH,1,align='c',maxh=13)
out.append(b)
b=D('main_bg_003'); org_=b.org
P=D('main_bg_004').org
# 003 틀 안쪽: 줄 사이의 같은 위상(가로 64) 칸을 이용
def fillrow(y0,y1,x0,x1):
    for x in range(x0,x1):
        for q in (x+64,x+128,x-64):
            if 100<q<128 or x1<=q<128: b.img[y0:y1,x]=org_[y0:y1,q]; break
        else: b.img[y0:y1,x]=k[y0:y1,x]*.45
m0=[(80,100,14,86),(104,124,14,100),(127,147,14,86)]
for y0,y1,x0,x1 in m0+[(86,100,128,142),(110,124,128,142)]:
    r=org_[y0:y1,104:124]; q=k[y0:y1,104:124]; f=np.median((r.reshape(-1,3)+1)/(q.reshape(-1,3)+1),0); b.img[y0:y1,x0:x1]=k[y0:y1,x0:x1]*f
for y,t in((92,'공격 횟수'),(116,'계략 사용 횟수'),(139,'남은 병력')): b.text(t,'NH',14,16,y,W_,(0,0,0),1,maxh=12)
for y in(93,117): b.text('회','NH',13,133,y,W_,(0,0,0),1,align='c',maxh=12)
out.append(b)
b=D('title_bg_001'); b.text('SD건담 삼국전  나라뺏기 카드대전','S',14,128,183,W_,(40,0,0),1,align='c',maxh=12) if 0 else None
b.text('나라뺏기 카드대전','S',15,128,20,W_,(40,0,0),1,align='c',maxh=13) if 0 else b.text('나라뺏기 카드대전','S',14,196,180,W_,(40,0,0),1,align='c',maxh=12)
out.append(b)
b=BG('BG_title_up',pal_='2d/BG_title.CNCL'); b.text('SD건담 삼국전 - 신 미리샤 대전','S',14,128,185,W_,(0,0,0),1,align='c',maxh=11); out.append(b)
S=Image.new('RGB',(1040,800))
for i,b in enumerate(out):
    b.commit(); b.img=b.render(); S.paste(Image.fromarray(b.img[:192].astype(np.uint8)).resize((512,384),0),(i%2*520,i//2*400))
    if 'save' in sys.argv: b.save()
S.save('work/shots/n5.png')
