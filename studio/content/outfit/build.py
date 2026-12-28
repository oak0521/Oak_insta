#!/usr/bin/env python3
"""눈 오는 날 두돌 옷차림 3겹 릴스 (2026-12-28 월 20:00)
근거: studio/plan/2026-12-27_겨울옷차림_기획.md · 카시트 = AAP healthychildren.org
눈밭 컷은 studio/anonymize.py로 번호판을 가린 anon/*.mp4
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
D = '../../../inbox/2026-12-27_첫눈/'
M = '../../../inbox/2026-12-26_아기상어영화/'
P = '../../../inbox/2026-12-25_파라다이스시티/'
T = lambda *l: [{'t': '', 's': 'topscrim'}] + [{'t': t, 's': s} for s, t in l]
B = lambda *l: [{'t': '', 's': 'botscrim'}] + [{'t': t, 's': s} for s, t in l]
L = {'pos': 'low'}
CR = [0.1, 0.19, 0.8, 0.8]
belt = B(('ed', '벨트 먼저 채우고'), ('ed', '패딩은 **그 위에** 덮어주세요'))
# 카시트 컷은 겉옷 없이 셔츠만 입은 날(12/25) 것만 쓴다: 겉옷 위로 벨트를 맨 화면은 자막과 반대로 보임 (시뮬레이션 지적)
# 12/28 사용자: 다음 편에서 뭘 더 알려주는지가 영상 안에서 바로 보이게. 부탁은 팔로우 하나
nxt = T(('edk', '다음 편 · 인천공항 자기부상열차'), ('ed', '아이랑 **0원**, 몇 시에 타는지'), ('edL', '**팔로우**하고 이어 보세요'))
clips = [
    {'src': D + 'anon/hook3.mp4', 'start': 0, 'dur': 2.7, **L, 'text': B(('edk', '눈 오는 날 두돌 아기 옷'), ('edL', '두꺼운 패딩, 카시트에서는'), ('edL', '**벗겨야** 한대요'))},
    {'src': D + 'IMG_0470.mp4', 'start': 38.2, 'dur': 2.7, 'crop': CR, **L, 'text': B(('edk', '미국소아과학회 안내'), ('ed', '사고 때 패딩이 눌리면'), ('ed', '벨트 아래 **빈틈**이 생긴대요'))},
    {'src': D + 'anon/pad.mp4', 'start': 0.0, 'dur': 2.4, **L, 'text': B(('ed', '그래서 안에는 얇게 2겹'), ('ed', '**패딩만** 벗기면 돼요'))},
    {'src': M + 'raw/IMG_0455.MOV', 'start': 4.4, 'dur': 2.4, **L, 'text': B(('edk', '1겹 · 얇은 티'), ('ed', '더운 실내에서는'), ('ed', '**이것만** 입혀요'))},
    {'src': M + 'j/IMG_0460.jpg', 'dur': 2.2, 'crop': [0.30, 0.0, 0.54, 0.72], **L, 'text': B(('edk', '2겹 · 노스페이스 바람막이'), ('ed', '패딩을 벗겨도'), ('ed', '**2겹**이 남아요'))},
    {'src': D + 'IMG_0470.mp4', 'start': 26.4, 'dur': 2.3, 'crop': [0.1, 0.16, 0.8, 0.8], **L, 'text': B(('edk', '3겹 · 파타고니아 패딩'), ('ed', '눈 밟을 땐 입히고'), ('ed', '**차 타기 전에** 벗겨요'))},
    {'src': P + 'IMG_0228.MOV', 'start': 0, 'dur': 0.9, **L, 'text': belt},
    {'src': P + 'IMG_0227.MOV', 'start': 0, 'dur': 1.2, **L, 'still': True, 'text': belt},
    {'src': P + 'IMG_0337.MOV', 'start': 0.3, 'dur': 2.2, 'pos': 'top', 'text': nxt},
    {'src': P + 'anon/water.mp4', 'start': 0, 'dur': 1.4, 'pos': 'top', 'still': True, 'text': nxt},
]
json.dump({'grade': 'none', 'pos': 'low', 'clips': clips}, open(f'{HERE}/2026-12-28_main.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(round(sum(c['dur'] for c in clips), 1))
