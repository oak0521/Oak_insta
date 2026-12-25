#!/usr/bin/env python3
"""파라다이스시티 주차 릴스 JSON 생성 (본편 + 훅만 다른 체험용)
근거: studio/plan/2026-12-25_파라다이스시티_주차_릴스_기획.md
소스는 studio/anonymize.py로 얼굴·번호판을 가린 inbox/2026-12-25_파라다이스시티/anon/*.mp4
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
A = '../../../inbox/2026-12-25_파라다이스시티/anon/'
O = '../../../inbox/2026-12-25_파라다이스시티/'
T = lambda *l: [{'t': '', 's': 'topscrim'}] + [{'t': t, 's': s} for s, t in l]

HOOKS = {
    'main': T(('edk', '크리스마스 당일 파라다이스시티'), ('edL', '교통경찰이'), ('edL', '여기서부터 **3시간**이래요')),
    'trial': T(('edk', '크리스마스 당일'), ('edL', '파라다이스시티'), ('edL', '주차 줄 **3시간**?!'), ('ed', '우린 이렇게 피했어요')),
}


def clips(hook):
    info = T(('edk', '세븐일레븐·무봉리순대국 있는 건물'), ('edL', 'IBC월드게이트'), ('ed', '20분 1,000원, 총 **8,000원**'),
             ('ed', '호텔은 1시간 1만 원'), ('ed', '마켓까지 걸어서 5분'))
    end = T(('ed', '나올 때도 줄은 그대로'), ('edL', '이번 주말 갈 사람한테'), ('edL', '**보내주세요**'))
    trip = T(('ed', '무료 자기부상열차 타고'), ('ed', '**공항 전시**까지 봤어요'))
    return [
        {'src': A + 'queue.mp4', 'start': 0.7, 'dur': 2.7, 'speed': 0.52, 'text': HOOKS[hook]},
        {'src': O + 'IMG_0228.MOV', 'start': 0, 'dur': 1.8, 'speed': 0.6, 'text': T(('ed', '이미 **1시간** 기다렸는데…'))},
        {'src': O + 'IMG_0227.MOV', 'start': 0, 'dur': 1.8, 'speed': 0.6, 'text': T(('ed', '그래서 호텔 말고'), ('ed', '**근처 건물**에 댔어요'))},
        {'src': O + 'IMG_0242.MOV', 'start': 0.05, 'dur': 4.0, 'speed': 0.75, 'crop': [0.17, 0.03, 0.54, 0.54], 'text': info},
        {'src': A + 'siwoo.mp4', 'start': 0, 'dur': 1.5, 'text': T(('ed', '줄 설 시간에'), ('ed', '**마켓** 구경하고'))},
        {'src': A + 'tree.mp4', 'start': 0.3, 'dur': 1.4, 'text': T(('ed', '줄 설 시간에'), ('ed', '**마켓** 구경하고')), 'still': True},
        {'src': A + 'maglev.mp4', 'start': 0, 'dur': 1.5, 'text': trip},
        {'src': A + 'lantern.mp4', 'start': 0, 'dur': 1.4, 'text': trip, 'still': True},
        {'src': A + 'garden.mp4', 'start': 0, 'dur': 1.4, 'text': trip, 'still': True},
        {'src': A + 'queue.mp4', 'start': 0, 'dur': 3.5, 'speed': 0.6, 'text': end},
    ]


for k in HOOKS:
    json.dump({'grade': 'none', 'pos': 'top', 'clips': clips(k)}, open(f'{HERE}/2026-12-26_{k}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(k, sum(c['dur'] for c in clips(k)))
