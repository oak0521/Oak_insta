#!/usr/bin/env python3
"""파라다이스시티 2탄(무료 코스) JSON 생성
근거: studio/plan/2026-12-27_파라다이스2탄_기획.md
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
O = '../../../inbox/2026-12-25_파라다이스시티/'
A = O + 'anon/'
J = '../../../inbox/2026-12-24_기차러버/'
T = lambda *l: [{'t': '', 's': 'topscrim'}] + [{'t': t, 's': s} for s, t in l]

air = T(('edk', '인천공항 1터미널 1층 · 1월 31일까지'), ('ed', '공항까지 타고 가면'), ('ed', '등불 전시도 **0원**'))
walk = T(('edk', '인천공항 1터미널 1층'), ('ed', '전시 안에 아이랑 걷는'), ('ed', '**물 위 길**도 있어요'))
mk = T(('edk', '파라다이스시티 · 11~20시'), ('ed', '**1월 3일까지**'), ('ed', '크리스마스마켓도 입장 0원'))
fee = T(('edk', '주차비 · 호텔은 1시간 1만 원'), ('ed', '저희는 **IBC월드게이트**에 대고'), ('ed', '총 **8,000원** 냈어요'))
end = T(('edk', '다음 편 · 기차 좋아하는 아이랑'), ('ed', '기차가 음료 주는 카페까지 **4곳**'), ('edL', '**팔로우**하고 이어 보세요'))
clips = [
    {'src': O + 'IMG_0337.MOV', 'start': 0.3, 'dur': 2.8, 'text': T(('edk', '인천공항 자기부상열차'), ('edL', '이 열차, 아이랑'), ('edL', '타는 데 **0원**이에요'))},
    {'src': O + 'IMG_0363.MOV', 'start': 1.0, 'dur': 1.5, 'text': air},
    {'src': A + 'lantern.mp4', 'start': 0, 'dur': 1.2, 'text': air, 'still': True},
    {'src': A + 'water.mp4', 'start': 0, 'dur': 1.9, 'text': walk},
    {'src': O + 'IMG_0358.MOV', 'start': 0.1, 'dur': 0.9, 'text': walk, 'still': True},
    {'src': O + 'IMG_0338.MOV', 'start': 15.2, 'dur': 2.7, 'crop': [0.1, 0.0, 0.8, 0.8], 'text': T(('edk', '자기부상열차 · 10시~17시'), ('ed', '**35분에 한 대**'), ('ed', '월요일은 쉬어요'))},
    {'src': O + 'IMG_0242.MOV', 'start': 0.2, 'dur': 1.3, 'crop': [0.17, 0.03, 0.54, 0.54], 'text': mk},
    {'src': A + 'shop.mp4', 'start': 0, 'dur': 1.6, 'text': mk, 'still': True},
    {'src': A + 'queue.mp4', 'start': 0, 'dur': 2.0, 'text': fee},
    {'src': O + 'IMG_0227.MOV', 'start': 0, 'dur': 1.0, 'text': fee, 'still': True},
    {'src': J + 'anon/cafe.mp4', 'start': 1.1, 'dur': 2.1, 'text': end},
    {'src': J + 'IMG_6645.MOV', 'start': 2.0, 'dur': 1.4, 'crop': [0.02, 0.12, 0.80, 0.80], 'blur': [[0.14, 0.635, 0.20, 0.06], [0.45, 0.635, 0.19, 0.06]], 'blur_r': 14, 'still': True, 'text': end},
]
json.dump({'grade': 'none', 'pos': 'top', 'clips': clips}, open(f'{HERE}/2026-12-29_main.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(round(sum(c['dur'] for c in clips), 1))
