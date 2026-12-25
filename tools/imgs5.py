import sys; sys.path.insert(0,'work')
from bg import *
CR=(255,255,222);GO=(172,131,24)
L1='이동 (빠르게 2번 누르면 대시)'; NO='※ 그 외 버튼은 사용하지 않습니다'
TU={'TUTORIAL_03':[(50,46,247,L1),(50,70,200,'돌진 공격 (연타하면 연격)'),(50,93,90,'후퇴'),(16,156,164,'피격 중에 타이밍 맞춰'),(178,156,254,'로 다운 회피'),(16,178,215,NO)],
'TUTORIAL_18':[(50,46,120,'위아래로 이동'),(50,70,215,'진행 방향으로 길게 눌러 부스트'),(49,154,100,'점프'),(16,178,215,NO)],
'TUTORIAL_21a':[(50,154,120,'좌우로 이동'),(50,178,117,'부스트 이동'),(161,178,235,'부스트 해제')],
'TUTORIAL_21b':[(16,154,170,'점프 중에 타이밍 맞춰'),(80,178,240,'중 하나를 누르면 트릭!')],
'TUTORIAL_24a':[(50,46,234,L1),(50,129,78,'전진'),(114,129,145,'후퇴'),(50,153,152,'공격 (연타하면 연격)'),(50,178,160,'사격 (길게 눌러 모으기)')],
'TUTORIAL_24b':[(50,129,112,'강력한 사격'),(50,153,80,'방어'),(17,178,101,'맞붙었을 때'),(118,178,215,'연타로 상대를 밀어내기')]}
B={}
for n,L in TU.items():
    b=B[n]=BG(n); b.erase((8,2,80,28),org,(0,0,0),2); b.text('전술 지침','S',19,43,17,(255,123,0),(0,0,0),1,align='c',maxh=18)
    for x,y,x1,t in L: 
        b.erase((x-2,y-13,x1+2,min(192,y+10)),wht,None,2)
    for x,y,x1,t in L: b.text(t,'S',15,x,y+1,ow=1,soft=1,maxw=x1-x,maxh=15)
def moku(b):
    bar=b.org[:,60].copy(); dia=b.org[38,25].copy()
    for y in range(8,33):
        for x in range(2,42):
            if abs(x-25)+abs(y-23)<=20: b.img[y,x]=dia
            elif abs(x-29)+abs(y-25)<=21 and x>25: b.img[y,x]=0
            else: b.img[y,x]=bar[y]
    b.text('목적','NH',19,22,23,ow=2,align='c',maxh=18)
b=B['mm']=BG('BG_battle_minimap'); moku(b)
b=B['si']=BG('BG_situation_info_down'); moku(b)
for y,t in((50,'제한 시간'),(74,'영웅의 시련'),(98,'출현하는 무장')):
    b.erase((11,y-3,90,y),lambda a:np.ones(a.shape[:2],bool),None,0); b.img[y:y+19,11:89]=b.org[y:y+19,10][:,None]; b.text(t,'S',15,14,y+10,CR,maxh=14)
b=B['kou']=BG('BG_kou_up'); b.erase((12,0,114,23),lambda a:(a[...,0]>118)&(a[...,2]<70),(0,0,0),1); b.text('항우의 난 모드','NH',15,63,13,(0,0,0),GO,2,align='c',maxh=13)
b=B['pass']=BG('BG_pass_up'); b.erase((10,5,88,25),lambda a:(a[...,0]>118)&(a[...,2]<70),(0,0,0),1); b.text('암호','NH',15,49,14,(0,0,0),GO,2,align='c',maxh=13)
S=Image.new('RGB',(1560,1600))
for i,(k,b) in enumerate(B.items()):
    b.commit(); b.img=b.render(); S.paste(Image.fromarray(b.img[:192].astype(np.uint8)).resize((512,384),0),(i%3*520,i//3*400))
    if 'save' in sys.argv: b.save()
S.save('work/shots/bg2.png')
