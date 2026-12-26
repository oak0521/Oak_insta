#!/usr/bin/env python3
"""기차러버 4곳 릴스 (본편 + 첫 자막만 다른 체험용)
기획: studio/plan/2026-12-24_기차러버_릴스_기획.md v2 (12/26 사용자 승인)
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
J = '../../../inbox/2026-12-24_기차러버/'
N = '../../../inbox/2026-화랑대_기차박물관/n/'
T = lambda *l: [{'t': '', 's': 'topscrim'}] + [{'t': t, 's': s} for s, t in l]
WIN = [0.20, 0.10, 0.78, 0.78]   # 창밖 KORAIL 기관차가 들어오는 6645
PL = [[0.0, 0.68, 0.12, 0.055], [0.24, 0.68, 0.17, 0.055]]   # 주차 차량 번호판


def hook(k):
    v = J + 'IMG_6645.MOV'
    if k == 'main':
        return [{'src': v, 'start': 1.0, 'dur': 3.2, 'crop': WIN, 'blur': PL, 'blur_r': 14, 'text': T(('edk', '기차 좋아하는 두돌이랑 간 4곳'), ('edL', '창밖에 **진짜 기차**가'), ('edL', '지나가는 박물관'))}]
    return [
        {'src': v, 'start': 1.0, 'dur': 1.6, 'crop': WIN, 'blur': PL, 'blur_r': 14, 'text': T(('edL', '이 창문 앞에'), ('edL', '앉아 있으면'))},
        {'src': v, 'start': 2.6, 'dur': 1.6, 'crop': WIN, 'blur': PL, 'blur_r': 14, 'text': T(('edL', '**진짜 기차**가'), ('edL', '지나가요'))},
    ]


def clips(k):
    a = T(('edk', '① 의왕 철도박물관'), ('ed', '옛 **식당칸** 창문이에요'))
    b = T(('ed', '기관사 모자 쓰고'), ('ed', '**운전 체험**도 해요'))
    c = T(('edk', '② 노원기차마을'), ('ed', '지금은 **썰매장**도 열었어요'), ('ed', '1월 31일까지'))
    d = T(('edk', '③ 청량리 스포키'), ('ed', '비 오는 날 **기차놀이**'), ('ed', '창밖엔 철길이 보여요'))
    e = T(('edk', '④ 용인 모빌리티뮤지엄'), ('ed', '빠방도 좋아하면 여기'), ('ed', '**36개월 미만 무료**'))
    z = T(('ed', '의왕·노원·용인은 월요일 휴관'), ('edL', '**저장**해두고 가세요'))
    return hook(k) + [
        {'src': J + 'anon/run.mp4', 'start': 0, 'dur': 2.0, 'text': a},
        {'src': J + 'j/IMG_6698.jpg', 'dur': 1.1, 'crop': [0.12, 0.08, 0.66, 0.88], 'text': b},
        {'src': J + 'IMG_6709.MOV', 'start': 0, 'dur': 1.6, 'text': b, 'still': True},
        {'src': N + 'IMG_5395.jpg', 'dur': 1.5, 'text': c},
        {'src': N + 'IMG_5401.jpg', 'dur': 1.4, 'focus': [0.6, 0.6], 'zoom': 0.06, 'text': c, 'still': True},
        {'src': J + 'IMG_7383.MOV', 'start': 0, 'dur': 1.7, 'crop': [0.0, 0.0, 0.88, 0.88], 'text': d},
        {'src': J + 'IMG_7373.MOV', 'start': 3.6, 'dur': 1.5, 'crop': [0.1, 0.22, 0.6, 0.6], 'text': d, 'still': True},
        {'src': J + 'IMG_3250.MOV', 'start': 3.0, 'dur': 1.7, 'crop': [0.475, 0.0, 0.2911, 0.92], 'text': e},
        {'src': J + 'IMG_3342.MOV', 'start': 1.0, 'dur': 1.5, 'text': e, 'still': True},
        {'src': J + 'IMG_7342.MOV', 'start': 10.2, 'dur': 2.9, 'text': z},
    ]


for k in ('main', 'trial'):
    json.dump({'grade': 'none', 'pos': 'top', 'clips': clips(k)}, open(f'{HERE}/2026-12-27_{k}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(k, round(sum(c['dur'] for c in clips(k)), 1))
