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
stamp = D(('edk', '기차 타고 떠나는 스탬프 여행'), ('ed', '기차 찾아다니면서'), ('ed', '**스탬프** 찍는 거 진짜 좋아했어요'))   # 사용자 12/30
ride = D(('edk', '야외 전시장'), ('ed', '옛날 기차가 줄줄이 있고'), ('ed', '**기차 얼굴**로 사진도 찍어요'))
wear = B(('edk', '실내 전시실에서는'), ('ed', '**기관사 옷** 입어보고'), ('ed', '기차 바퀴도 돌려봐요'))
fee = T(('edk', '월요일 휴관 · 주차 무료'), ('ed', '**48개월 미만 무료** (증명서)'), ('ed', '어른은 4,000원'))
end = D(('edk', '의왕역에서 걸어서 10분쯤'), ('ed', '3월 31일까지니까'), ('edL', '**저장**해두고 다녀오기'))

clips = [
    {'src': J + 'IMG_6709.MOV', 'start': 0, 'dur': 3.0, 'crop': [0.0, 0.0, 0.9, 0.9], 'text': hook},
    {'src': J + 'IMG_6709.MOV', 'start': 18.5, 'dur': 2.2, 'crop': [0.0, 0.0, 0.86, 0.86], 'text': drive},
    {'src': J + 'IMG_6645.MOV', 'start': 2.0, 'dur': 3.0, 'crop': WIN, 'blur': PL, 'blur_r': 14, 'text': win},
    {'src': J + 'IMG_6581.MOV', 'start': 2.4, 'dur': 1.5, 'text': stamp},
    {'src': J + 'IMG_6581.MOV', 'start': 9.6, 'dur': 1.3, 'text': stamp, 'still': True},
    {'src': P + 'IMG_6607.jpg', 'dur': 1.2, 'crop': [0.43, 0.0, 0.40, 0.533], 'text': stamp, 'still': True},   # 아빠 얼굴 크롭
    {'src': P + 'IMG_6579.jpg', 'dur': 1.4, 'text': ride},
    {'src': P + 'IMG_6597.jpg', 'dur': 1.6, 'text': ride, 'still': True},   # 계단 컷은 사용자 요청으로 제외(12/30)
    {'src': P + 'IMG_6698.jpg', 'dur': 1.3, 'pos': 'low', 'text': wear},
    {'src': P + 'IMG_6703.jpg', 'dur': 1.5, 'crop': [0.0, 0.0, 0.80, 1.0], 'pos': 'low', 'text': wear, 'still': True},   # 6706 영상은 "자동차바퀴" 표지판이라 쓰지 않음
    {'src': P + 'IMG_6675.jpg', 'dur': 3.0, 'crop': [0.0, 0.10, 0.52, 0.70], 'text': fee},
    {'src': J + 'IMG_6681.MOV', 'start': 0.4, 'dur': 2.8, 'text': end},
]
if __name__ == '__main__':
    json.dump({'grade': 'none', 'pos': 'top', 'clips': clips}, open(f'{HERE}/2027-01-04_main.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(round(sum(c['dur'] for c in clips), 1))
