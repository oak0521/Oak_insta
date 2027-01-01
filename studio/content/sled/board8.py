import json,os; exec(open('board2.py').read().split('L=[')[0].replace("'botscrim'}]*2","'botscrim'}]"))
L=[c('mitt',2.8,'두돌 손 시릴까 봐','썰매에 **유모차 장갑**','달아줬어요',big=True),
 c('side2',2.6,'방수 손가락 장갑은 거의 3세 이상','더 어린 아기 건 **안 보여서**'),
 c('strA',2.2,'유모차 끌 때 쓰는','**엄마 방한장갑**을',low=True), c('mitt2',2.1,'','썰매 손잡이에 **쏙**'),
 c('down',2.4,'양손 넣고 출발했더니','**딱이더라고요**ㅋㅋ',low=True),
 c('fall3',2.6,'신나게 타다가','**발라당**ㅋㅋㅋ'),
 c('laugh2',1.8,'우는 줄 알았더니','**웃고 있음**ㅋㅋ'),
 c('home',2.0,'이제 집에 가자니까…','**안 가**ㅠㅠ',low=True),
 c('back',2.6,'썰매는 모던하우스, 장갑은 유모차용','다음 눈 오기 전에 **저장**해두기')]
json.dump({'grade':'none','pos':'top','clips':[L[2],L[3]]},open('t0.json','w'),ensure_ascii=False); json.dump({'grade':'none','pos':'top','clips':[c('strB',2.2,'유모차 끌 때 쓰는','**엄마 방한장갑**을'),c('strB',2.2,'유모차 끌 때 쓰는','**엄마 방한장갑**을',low=True)]},open('t1.json','w'),ensure_ascii=False)
