#!/usr/bin/env python3
"""파라다이스시티 2탄(무료 코스) 시안 JSON 생성
근거: studio/plan/2026-12-27_파라다이스2탄_기획.md
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
O = '../../../inbox/2026-12-25_파라다이스시티/'
A = O + 'anon/'
T = lambda *l: [{'t': '', 's': 'topscrim'}] + [{'t': t, 's': s} for s, t in l]

air = T(('edk', '인천공항 1터미널 1층 · 1월 31일까지'), ('ed', '공항에 내리면'), ('ed', '등불 전시도 **0원**'))
walk = T(('ed', '27개월 아이도'), ('ed', '**물 위 길** 건너고 정원 산책'))
mk = T(('edk', '파라다이스시티 · 11~20시'), ('ed', '**1월 3일까지**'), ('ed', '크리스마스마켓도 입장 0원'))
fee = T(('edk', '호텔 주차는 1시간 1만 원'), ('ed', '근처 **IBC월드게이트**에 대고'), ('ed', '총 **8,000원** 냈어요'))
end = T(('ed', '27개월이랑 직접 가보고'), ('ed', '낸 돈까지 다 적어요'), ('ed', '**팔로우**하고 다음 나들이 때 보세요'))
clips = [
    {'src': O + 'IMG_0337.MOV', 'start': 0.3, 'dur': 2.8, 'text': T(('edk', '인천공항 자기부상열차 · 파라다이스시티역 탑승'), ('edL', '이 열차, 아이랑'), ('edL', '타는 데 **0원**이에요'))},
    {'src': O + 'IMG_0363.MOV', 'start': 1.0, 'dur': 1.5, 'text': air},
    {'src': A + 'lantern.mp4', 'start': 0, 'dur': 1.2, 'text': air, 'still': True},
    {'src': A + 'water.mp4', 'start': 0, 'dur': 1.5, 'text': walk},
    {'src': O + 'IMG_0358.MOV', 'start': 0.1, 'dur': 1.4, 'text': walk, 'still': True},
    {'src': O + 'IMG_0338.MOV', 'start': 15.2, 'dur': 2.4, 'text': T(('edk', '월요일 운휴 · 10시~17시'), ('ed', '**35분에 한 대**라'), ('ed', '시간 맞춰 가세요'))},
    {'src': O + 'IMG_0242.MOV', 'start': 0.2, 'dur': 1.3, 'crop': [0.17, 0.03, 0.54, 0.54], 'text': mk},
    {'src': A + 'shop.mp4', 'start': 0, 'dur': 1.6, 'text': mk, 'still': True},
    {'src': A + 'queue.mp4', 'start': 0, 'dur': 2.0, 'text': fee},
    {'src': O + 'IMG_0227.MOV', 'start': 0, 'dur': 1.0, 'text': fee, 'still': True},
    {'src': O + 'IMG_0356.MOV', 'start': 0, 'dur': 1.8, 'text': end},
    {'src': A + 'garden.mp4', 'start': 0, 'dur': 1.1, 'text': end, 'still': True},
]
json.dump({'grade': 'none', 'pos': 'top', 'clips': clips}, open(f'{HERE}/draft.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(round(sum(c['dur'] for c in clips), 1))
