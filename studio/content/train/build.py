#!/usr/bin/env python3
"""기차러버 4곳 릴스 (본편 + 첫 자막만 다른 체험용)
기획: studio/plan/2026-12-24_기차러버_릴스_기획.md v2 (12/26 사용자 승인)
12/27 v2: "너무 시우 위주라 시설이 안 보여" 피드백 → 시설·체험 컷 위주로 교체, 시우 단독 컷은 줄임
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
J = '../../../inbox/2026-12-24_기차러버/'
N = '../../../inbox/2026-화랑대_기차박물관/n/'
T = lambda *l: [{'t': '', 's': 'topscrim'}] + [{'t': t, 's': s} for s, t in l]
WIN = [0.02, 0.12, 0.80, 0.80]   # 창밖 KORAIL 기관차가 크게 보이게
PL = [[0.14, 0.635, 0.20, 0.06], [0.45, 0.635, 0.19, 0.06]]   # 주차 차량 번호판
F = J + 'fac/'


def hook(k):
    v = J + 'IMG_6645.MOV'
    if k == 'main':
        return [{'src': v, 'start': 2.0, 'dur': 3.2, 'crop': WIN, 'blur': PL, 'blur_r': 14, 'text': T(('edk', '기차 좋아하는 두돌이랑 간 4곳'), ('edL', '창밖에 **진짜 기차**가'), ('edL', '지나가는 박물관'))}]
    return [
        {'src': v, 'start': 2.0, 'dur': 1.6, 'crop': WIN, 'blur': PL, 'blur_r': 14, 'text': T(('edL', '이 창문 앞에'), ('edL', '앉아 있으면'))},
        {'src': v, 'start': 3.6, 'dur': 1.6, 'crop': WIN, 'blur': PL, 'blur_r': 14, 'text': T(('edL', '**진짜 기차**가'), ('edL', '지나가요'))},
    ]


def clips(k):
    k1 = [('edk', '① 의왕 철도박물관')]
    if k == 'trial': k1.insert(0, ('edk', '기차 좋아하는 두돌이랑 간 4곳'))
    a = T(*k1, ('ed', '옛 기차 **식당칸**에'), ('ed', '앉아서 봐요'))
    b = T(('ed', '진짜 기차 실컷 보고'), ('ed', '**운전 체험**도 해요'))
    c = T(('edk', '② 노원기차마을'), ('ed', '스위스랑 이탈리아를'), ('ed', '**미니어처**로 만든 곳'))
    c2 = T(('ed', '같은 공원에 **미니 KTX**도'), ('ed', '썰매장은 1월 31일까지'))
    d = T(('edk', '③ 청량리 스포키'), ('ed', '비 와도 되는 **실내 놀이터**'))
    d2 = T(('ed', '여기도 창밖에'), ('ed', '**진짜 기차**가 보여요'))
    e = T(('edk', '④ 용인 모빌리티뮤지엄'), ('ed', '빠방도 좋아하면 여기'), ('ed', '**36개월 미만 무료**'))
    z = T(('ed', '의왕·노원·용인은 월요일 휴관'), ('edL', '**저장**해두고 가세요'))
    return hook(k) + [
        {'src': J + 'anon/run2.mp4', 'start': 0, 'dur': 2.0, 'text': a},
        {'src': F + 'IMG_6674.jpg', 'dur': 1.2, 'crop': [0.0, 0.12, 0.62, 0.83], 'text': b},
        {'src': F + 'IMG_6682.jpg', 'dur': 0.9, 'crop': [0.2, 0.0, 0.75, 1.0], 'text': b, 'still': True},
        {'src': J + 'IMG_6709.MOV', 'start': 0, 'dur': 2.0, 'text': b, 'still': True},
        {'src': N + 'IMG_5395.jpg', 'dur': 1.2, 'text': c},
        {'src': N + 'IMG_5404.jpg', 'dur': 1.2, 'text': c, 'still': True},
        {'src': N + 'IMG_3135.jpg', 'dur': 2.0, 'crop': [0.06, 0.24, 0.57, 0.76], 'text': c2},
        {'src': F + 'IMG_7370.jpg', 'dur': 1.3, 'crop': [0.13, 0.0, 0.42, 1.0], 'text': d},
        {'src': F + 'IMG_7386.MOV', 'start': 0.2, 'dur': 1.3, 'text': d, 'still': True},
        {'src': J + 'IMG_7373.MOV', 'start': 2.9, 'dur': 2.0, 'crop': [0.1, 0.22, 0.6, 0.6], 'text': d2},
        {'src': F + 'IMG_3290.jpg', 'dur': 1.5, 'crop': [0.16, 0.1, 0.675, 0.9], 'text': e},
        {'src': J + 'IMG_3250.MOV', 'start': 3.0, 'dur': 1.6, 'crop': [0.42, 0.0, 0.3164, 1.0],
         'blur': [[0.0, 0.0, 1.0, 0.31]], 'blur_r': 16, 'blur_feather': 60,   # 자막 뒤 후원사 글자 정리
         'text': e, 'still': True},
        {'src': J + 'IMG_7342.MOV', 'start': 10.9, 'dur': 2.0, 'text': z},
    ]


for k in ('main', 'trial'):
    json.dump({'grade': 'none', 'pos': 'top', 'clips': clips(k)}, open(f'{HERE}/2026-12-27_{k}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(k, round(sum(c['dur'] for c in clips(k)), 1))
