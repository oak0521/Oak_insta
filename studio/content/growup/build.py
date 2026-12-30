#!/usr/bin/env python3
"""시우 스무 살까지 15초 (뮤즈로 사용자가 만든 AI 영상에 자막만). 기획: studio/plan/2026-12-30_성장릴스_기획.md"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
V = '../../../inbox/2026-12-30_성장릴스/muse_v5.mp4'
B = lambda *l: [{'t': '', 's': 'botscrim'}] + [{'t': t, 's': s} for s, t in l]
H = B(('edk', 'AI로 그려본 우리 아들'), ('edL', '두돌이 **스무 살** 되는 데'), ('edL', '15초도 안 걸려요'))
UP = B(('ed', '이제 엄마가 올려다보고'))
END = B(('ed', '벌써 **스무 살**'), ('edL', '시우야, 천천히 커줘'))
# (시작, 길이, 자막, 자막 이어가기). 얼굴이 이중으로 겹치는 10.7~11.2초, 12.65~13.2초와 눈 감은 8.7~9.7초는 잘라냄
seg = [
    (0.8, 3.7, H, False),
    (4.5, 2.2, B(('ed', '어느새 볼살이 쏙 빠지고')), False),
    (6.7, 1.9, B(('ed', '사진 찍자면 팔짱부터 끼고')), False),
    (9.7, 0.95, UP, False),
    (11.2, 1.45, UP, True),
    (13.2, 1.75, END, False),
]
clips = [{'src': V, 'start': t, 'dur': d, 'pos': 'low', 'text': x, **({'still': True} if st else {})} for t, d, x, st in seg]
clips.append({'src': V.replace('muse_v5.mp4', 'last.jpg'), 'dur': 0.9, 'zoom': 0.02, 'pos': 'low', 'text': END, 'still': True})
t = sum(c['dur'] for c in clips)
json.dump({'grade': 'none', 'pos': 'low', 'clips': clips}, open(f'{HERE}/2026-12-31_main.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(round(t, 2))
