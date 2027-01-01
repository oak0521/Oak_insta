import json,os; exec(open('board2.py').read().split('L=[')[0])
L=[c('mitt',2.8,'두돌 눈썰매 준비물','맞는 장갑이 안 보여서','**이거** 달았어요',big=True),
 c('side2',2.6,'방수 손가락 장갑은 거의 3세 이상','털장갑은 **손 시릴까 봐**'),
 c('mitt2',2.6,'유모차 끌 때 쓰는 엄마 방한장갑을','썰매 손잡이에 **쏙**'),
 c('down',2.4,'손만 쏙 넣으면 되니까','**딱이더라고요**ㅋㅋ',low=True),
 c('fall3',2.6,'신나게 타다가','**발라당**ㅋㅋㅋ'),
 c('laugh2',1.8,'우는 줄 알았는데','**빵 터진** 거였음ㅋㅋ'),
 c('home',2.0,'이제 집에 가자니까…','**안 가**ㅠㅠ',low=True),
 c('back',2.6,'썰매는 모던하우스, 장갑은 유모차용','다음 눈 오기 전에 **저장**해두기')]
for i in range(4): json.dump({'grade':'none','pos':'top','clips':L[i*2:i*2+2]},open(f'n{i}.json','w'),ensure_ascii=False)
