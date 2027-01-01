import json,os; exec(open('board2.py').read().split('L=[')[0])
L=[c('front',2.4,'멀리 안 가고 집 앞에서','아빠가 **끌어줌**ㅋㅋ'), c('down',2.6,'이 썰매 물어보실까 봐','**○○**에서 **○○원**',low=True), c('bus2',2.2,'썰매 타다 말고','갑자기 **버스 놀이**ㅋㅋ',low=True), c('back',2.6,'','다음 눈 오기 전에','썰매 정보 **저장**해두기',low=True)]
for i in (0,1): json.dump({'grade':'none','pos':'top','clips':L[i*2:i*2+2]},open(f'r{i}.json','w'),ensure_ascii=False)
json.dump({'grade':'none','pos':'top','clips':[c('clap',1.8,'','툭툭 털고 **바로 일어남**ㅋㅋ')]},open('r2.json','w'),ensure_ascii=False)
