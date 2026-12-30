#!/usr/bin/env python3
"""의왕 철도박물관 단독 릴스 (1/4 월 20:00 예정)
기획: studio/plan/2026-12-29_철도박물관_릴스_기획.md. 사실: 공식 공지 notice/322, page/information, page/experience (12/29 확인)
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
J = '../../../inbox/2026-10-11_철도박물관/'
P = J + 'j/'
T = lambda *l: [{'t': '', 's': 'topscrim'}] + [{'t': t, 's': s} for s, t in l]
WIN = [0.02, 0.12, 0.80, 0.80]
PL = [[0.14, 0.635, 0.20, 0.06], [0.45, 0.635, 0.19, 0.06]]   # 주차 차량 번호판

D = lambda *l: [{'t': '', 's': 'topscrim'}] + T(*l)   # 뒤에 글자·번호판이 있는 컷은 상단을 더 어둡게

B = lambda *l: [{'t': '', 's': 'botscrim'}] + [{'t': t, 's': s} for s, t in l]   # 자막을 아래에 (바퀴 표지판·번호판 안 가리게)

hook = D(('edk', '두돌이랑 간 의왕 철도박물관'), ('edL', '3월 31일 지나면'), ('edL', '**2030년**에나 다시 열어요'))
drive = D(('edk', '레버도 버튼도 진짜처럼'), ('ed', '기차 운전 3분쯤에'), ('ed', '**1,000원**이에요'))
win = T(('edk', '두돌이 15분쯤 앉아 있던 자리'), ('ed', '식당칸 창밖으로'), ('ed', '**진짜 기차**가 지나가요'))
stamp = D(('edk', '기차 타고 떠나는 스탬프 여행'), ('ed', '기차마다 찾아다니면서'), ('ed', '**스탬프** 꾹! 진짜 좋아했어요'))   # 사용자 12/30
sit = B(('ed', '**옛날 지하철**도 들어가서'), ('ed', '직접 앉아볼 수 있어요'))
walk = T(('edk', '식당칸도 들어가 봤어요'), ('ed', '테이블 사이로 **신나게** 걷는 중ㅋㅋ'))
ride = B(('edk', '야외 전시장'), ('ed', '알록달록 옛날 기차 옆'), ('ed', '**포토존**에서 손 흔들기'))
wear = B(('edk', '실내 전시실에서는'), ('ed', '**기관사 옷**도 입어봐요'))
docent = D(('edk', '평일 2번 · 주말 4번, 현장 선착순'), ('ed', '**해설사님**이 들려주는'), ('ed', '기차 이야기도 있어요'))   # page/experience 12/30 확인
shop = D(('edk', '간판부터 귀여운 매점'), ('ed', '**김밥 · 라면 · 커피** 있어요'))   # 간판 문구 그대로 (10/11 방문)
pres = T(('edk', '금 3시 · 주말 10시, 3시 (1시간씩)'), ('ed', '**대통령 전용 기차**도'), ('ed', '시간 맞추면 들어가봐요'))   # page/experience 12/30 확인: 금 15~16시, 토·일 10~11시·15~16시, 5명씩 약 5분, 눈비 오면 중단
fee = D(('edk', '월요일 휴관 · 주차 무료'), ('ed', '**48개월 미만 무료** (증명서)'), ('ed', '어른은 4,000원'))
end = B(('edk', '의왕역에서 걸어서 10분쯤'), ('ed', '3월 31일까지니까'), ('edL', '**저장**해두고 다녀오기'))

clips = [
    {'src': J + 'IMG_6709.MOV', 'start': 0, 'dur': 3.0, 'crop': [0.0, 0.0, 0.9, 0.9], 'text': hook},
    {'src': J + 'IMG_6709.MOV', 'start': 17.0, 'dur': 2.1, 'crop': [0.0, 0.0, 0.86, 0.86], 'text': drive},
    {'src': P + 'IMG_6574.jpg', 'dur': 2.0, 'crop': [0.37, 0.15, 0.60, 0.80], 'pos': 'low', 'text': sit},   # 6569는 눈이 반쯤 감겨 제외(사용자 12/30). 왼쪽 아빠 크롭
    {'src': J + 'walk.mp4', 'start': 0, 'dur': 2.0, 'text': walk},   # 연속 사진 IMG_6655~6672를 이어 붙임
    {'src': J + 'IMG_6645.MOV', 'start': 2.0, 'dur': 2.4, 'crop': WIN, 'blur': PL, 'blur_r': 14, 'text': win},
    {'src': P + 'IMG_6674.jpg', 'dur': 3.0, 'crop': [0.04, 0.01, 0.74, 0.987], 'text': pres},   # 안내판 '대통령특별동차'. 오른쪽 행인 크롭. 6676은 엄마·시우 눈이 감겨 보여 제외
    {'src': J + 'IMG_6581.MOV', 'start': 2.8, 'dur': 1.1, 'text': stamp},
    {'src': J + 'IMG_6581.MOV', 'start': 9.8, 'dur': 1.0, 'text': stamp, 'still': True},   # 스탬프북 든 컷은 표정이 어두워 제외(사용자 12/30)
    {'src': P + 'IMG_6579.jpg', 'dur': 0.9, 'pos': 'low', 'text': ride},
    {'src': P + 'IMG_6598.jpg', 'dur': 1.4, 'pos': 'low', 'text': ride, 'still': True},   # 손 흔드는 컷
    {'src': P + 'IMG_6689.jpg', 'dur': 1.2, 'crop': [0.115, 0.27, 0.42, 0.56], 'pos': 'low', 'text': wear},   # 아빠 얼굴 크롭
    {'src': P + 'IMG_6700.jpg', 'dur': 0.9, 'pos': 'low', 'text': wear, 'still': True},   # 얼굴 안 가린 컷
    {'src': J + 'IMG_6681.MOV', 'start': 0.4, 'dur': 2.2, 'text': docent},
    {'src': P + 'IMG_6639.jpg', 'dur': 2.0, 'crop': [0.0, 0.13, 0.65, 0.867], 'text': shop},
    {'src': P + 'IMG_6578.jpg', 'dur': 2.6, 'crop': [0.0, 0.0, 0.56, 0.747], 'text': fee},
    {'src': P + 'IMG_6670.jpg', 'dur': 2.4, 'pos': 'low', 'text': end},
]
if __name__ == '__main__':
    json.dump({'grade': 'none', 'pos': 'top', 'clips': clips}, open(f'{HERE}/2027-01-04_main.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(round(sum(c['dur'] for c in clips), 1))
