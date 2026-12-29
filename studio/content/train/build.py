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
M = '../../../inbox/2026-10-11_철도박물관/'


R = '../../../inbox/2026-화랑대_기차박물관/raw/'   # 화랑대철도공원 원본


def window(dur, text, start=2.0):
    return {'src': J + 'IMG_6645.MOV', 'start': start, 'dur': dur, 'crop': WIN, 'blur': PL, 'blur_r': 14, 'text': text}


def uiwang(k):
    n = '①' if k == 'main' else '②'
    b = T(('ed', '진짜 기차 실컷 보고'), ('ed', '**운전 체험**도 해요'))
    out = []
    if k == 'trial':
        out.append(window(2.4, T(('edk', n + ' 의왕 철도박물관'), ('ed', '창밖에 **진짜 기차**가'), ('ed', '지나가는 박물관'))))
        a = T(('ed', '여기가 옛 기차'), ('ed', '**식당칸** 안이에요'))
    else:
        a = T(('edk', n + ' 의왕 철도박물관'), ('ed', '여기가 옛 기차'), ('ed', '**식당칸** 안이에요'))
    return out + [
        {'src': J + 'anon/run2.mp4', 'start': 0, 'dur': 2.0, 'text': a},
        {'src': F + 'IMG_6674.jpg', 'dur': 1.1, 'crop': [0.0, 0.12, 0.62, 0.83], 'text': b},
        {'src': F + 'IMG_6682.jpg', 'dur': 0.9, 'crop': [0.2, 0.0, 0.75, 1.0], 'text': b, 'still': True},
        {'src': J + 'IMG_6709.MOV', 'start': 0, 'dur': 1.8, 'text': b, 'still': True},
    ]


def nowon(k):
    # 12/27 사용자: 음료 갖다주는 기차 카페, 기차 안 레스토랑이 키포인트
    r = T(('ed', '밥도 **기차 안 레스토랑**에서'), ('ed', '먹을 수 있어요'))
    m = T(('ed', '같은 공원 노원기차마을엔'), ('ed', '스위스·이탈리아 **미니어처**'))
    cafe = [] if k == 'trial' else [
        {'src': J + 'anon/cafe.mp4', 'start': 1.1, 'dur': 2.8,
         'text': T(('edk', '② 노원 화랑대철도공원'), ('ed', '음료를 시키면'), ('ed', '**기차가 갖다줘요**'))}]
    return cafe + [
        {'src': R + 'IMG_3202.MOV', 'start': 0.2, 'dur': 1.4, 'text': r},
        {'src': R + 'IMG_3210.MOV', 'start': 0.3, 'dur': 1.6, 'text': r, 'still': True},
        {'src': N + 'IMG_5395.jpg', 'dur': 1.2, 'text': m},
        {'src': N + 'IMG_5404.jpg', 'dur': 1.1, 'text': m, 'still': True},
    ]


def build(k):
    d = T(('edk', '③ 청량리 스포키'), ('ed', '비 오는 날엔'), ('ed', '기차 보이는 **실내 놀이터**'))
    e = T(('edk', '④ 용인 모빌리티뮤지엄'), ('ed', '빠방도 좋아하면 여기'), ('ed', '**36개월 미만 무료**'))
    # 12/29 사용자 승인: 엔딩을 다음 편(철도박물관, 3/31까지 운영) 예고로 교체
    z = T(('edk', '다음 편 · 의왕 철도박물관'), ('ed', '**3월 31일** 지나면'), ('ed', '2030년까지 못 가요'), ('edL', '**팔로우**하고 이어 보세요'))
    if k == 'main':
        head = [window(2.9, T(('edk', '기차 좋아하는 두돌이랑 간 4곳'), ('edL', '창밖에 **진짜 기차**가'), ('edL', '지나가는 박물관')))]
        head += uiwang(k) + nowon(k)
    else:
        head = [{'src': J + 'anon/cafe.mp4', 'start': 1.1, 'dur': 3.4,
                 'text': T(('edk', '기차 좋아하는 두돌이랑 간 4곳'), ('edk', '① 노원 화랑대철도공원'), ('edL', '음료를 시키면'), ('edL', '**기차가 갖다줘요**'))}]
        head += nowon(k) + uiwang(k)
    return head + [
        {'src': F + 'IMG_7370.jpg', 'dur': 1.1, 'crop': [0.13, 0.0, 0.42, 1.0], 'text': d},
        {'src': F + 'IMG_7386.MOV', 'start': 0.2, 'dur': 1.1, 'text': d, 'still': True},
        {'src': J + 'IMG_7373.MOV', 'start': 3.6, 'dur': 1.4, 'crop': [0.1, 0.22, 0.6, 0.6], 'text': d, 'still': True},
        {'src': F + 'IMG_3290.jpg', 'dur': 1.3, 'crop': [0.16, 0.1, 0.675, 0.9], 'text': e},
        {'src': J + 'IMG_3250.MOV', 'start': 3.0, 'dur': 1.4, 'crop': [0.42, 0.0, 0.3164, 1.0],
         'blur': [[0.0, 0.0, 1.0, 0.31]], 'blur_r': 16, 'blur_feather': 60, 'text': e, 'still': True},   # 자막 뒤 후원사 글자 정리
        {'src': M + 'IMG_6681.MOV', 'start': 0.4, 'dur': 3.4, 'text': z},
    ]


for k in ('main', 'trial'):
    json.dump({'grade': 'none', 'pos': 'top', 'clips': build(k)}, open(f'{HERE}/2026-12-27_{k}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(k, round(sum(c['dur'] for c in build(k)), 1))
