import json,os; S=os.getcwd()
def E(a,*l,low=False,big=False):
    sc=[{'t':'','s':'botscrim'}]*2 if low else [{'t':'','s':'topscrim'}]
    return sc+([{'t':a,'s':'edk'}] if a else [])+[{'t':x,'s':'edL' if big else 'ed'} for x in l]
def c(f,d,a,*l,low=False,big=False): return dict(src=f'{S}/cut/{f}.mp4',start=0,dur=d,pos='low' if low else 'top',text=E(a,*l,low=low,big=big))
L=[c('hook',2.9,'두돌의 인생 첫 눈썰매','신나게 타다가','**발라당**ㅋㅋㅋ',big=True),
 c('laugh',2.0,'울 줄 알았는데','누워서 **빵 터짐**ㅋㅋ'),
 c('clap',1.8,'','손에 묻은 눈만 **탁탁**'),
 c('down',2.5,'눈 온 날 집 앞 내리막길','끄는 건 **아빠 몫**ㅋㅋ',low=True),
 c('side',2.4,'준비물은 딱 하나','썰매는 ○○에서','**○○원**에 샀어요',low=True),
 c('bus',1.9,'','놀이터 버스에서 **까꿍**ㅋㅋ',low=True),
 c('home',2.1,'이제 집에 가자니까…','**안 가**ㅠㅠ',low=True),
 c('back',2.8,'썰매 정보는 캡션에 있어요','다음 눈 오기 전에','**저장**해두기')]
json.dump({'grade':'none','pos':'top','clips':L[:4]},open('p1.json','w'),ensure_ascii=False); json.dump({'grade':'none','pos':'top','clips':L[4:]},open('p2.json','w'),ensure_ascii=False)
