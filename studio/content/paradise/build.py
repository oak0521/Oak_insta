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
    where = T(('edk', '세븐일레븐·무봉리순대국 있는 건물'), ('edL', 'IBC월드게이트'), ('ed', '마켓까지 걸어서 **5분**'))
    fee = T(('edk', 'IBC월드게이트 주차비'), ('edL', '20분 1,000원'), ('ed', '우리는 총 **8,000원**'), ('ed', '호텔은 1시간 1만 원'))
    wait = T(('ed', '1시간 기다리다 포기하고'), ('ed', '**근처 건물**에 댔어요'))
    market = T(('ed', '줄 설 시간에'), ('ed', '**마켓** 구경하고'))
    trip = T(('ed', '무료 자기부상열차 타고'), ('ed', '**공항 전시**까지 봤어요'))
    # 전 컷 원래 속도 (2026-12-25 피드백: 느리게 감은 컷이 너무 많음). 길이가 모자라면 슬로모션 대신 컷을 추가
    return [
        {'src': A + 'queue.mp4', 'start': 0, 'dur': 2.1, 'text': HOOKS[hook]},
        {'src': O + 'IMG_0228.MOV', 'start': 0, 'dur': 0.9, 'text': wait},
        {'src': O + 'IMG_0227.MOV', 'start': 0, 'dur': 1.1, 'text': wait, 'still': True},
        # 천장 컷(0240) 삭제: "무슨 장면인지 의미없어보여" (2026-12-26) → 마켓 가게 앞 시우(0287) + 자막을 위치/요금으로 분리
        {'src': A + 'shop.mp4', 'start': 0, 'dur': 1.9, 'text': where},
        {'src': O + 'IMG_0242.MOV', 'start': 0.2, 'dur': 2.7, 'crop': [0.17, 0.03, 0.54, 0.54], 'text': fee},
        {'src': A + 'face.mp4', 'start': 0, 'dur': 1.5, 'text': market},
        {'src': A + 'tree.mp4', 'start': 0.3, 'dur': 1.4, 'text': market, 'still': True},
        {'src': A + 'maglev.mp4', 'start': 0, 'dur': 1.4, 'text': trip},
        {'src': A + 'lantern.mp4', 'start': 0, 'dur': 1.2, 'text': trip, 'still': True},
        # 물 위 걷는 컷 = 영상 0351의 9.9초~ (2026-12-26 사용자: 사진 말고 영상으로)
        {'src': A + 'water.mp4', 'start': 0, 'dur': 1.6, 'text': trip, 'still': True},
        {'src': A + 'garden.mp4', 'start': 0, 'dur': 1.2, 'text': trip, 'still': True},
        {'src': A + 'queue.mp4', 'start': 0.4, 'dur': 1.7, 'text': T(('edL', '나올 때도'), ('edL', '**줄은 그대로**'))},
        {'src': O + 'IMG_0341.MOV', 'start': 0.6, 'dur': 2.2, 'text': T(('ed', '이번 주말 갈 사람한테'), ('edL', '**보내주세요**'))},
    ]


for k in HOOKS:
    json.dump({'grade': 'none', 'pos': 'top', 'clips': clips(k)}, open(f'{HERE}/2026-12-26_{k}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(k, sum(c['dur'] for c in clips(k)))
