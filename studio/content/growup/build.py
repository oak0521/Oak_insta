#!/usr/bin/env python3
"""시우 스무 살까지 15초 (뮤즈로 사용자가 만든 AI 영상에 자막만). 기획: studio/plan/2026-12-30_성장릴스_기획.md"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
V = '../../../inbox/2026-12-30_성장릴스/muse_v5.mp4'
B = lambda *l: [{'t': '', 's': 'botscrim'}] + [{'t': t, 's': s} for s, t in l]
# 12/30 사용자 피드백으로 문구 전면 교체: 만드는 법 + 웃긴 반전 (근거: 기획 문서의 상위 릴스 표)
# 12/30 문구 교체: 유행 표시 + 웃긴 반전 + 만드는 법은 결과 뒤로 (근거: 기획 문서)
H = B(('edk', '요즘 유행하는 뮤즈 영상'), ('edL', '**20년 뒤** 우리 아들'), ('ed', '(마지막에 엄마 당황ㅋㅋ)'))
UP = B(('ed', '고등학생'))
END = B(('edk', '20년 뒤 우리 아들'), ('edL', '저기… **누구세요?**ㅋㅋ'))
HOW = B(('edk', '우리 아이 20년 뒤 궁금하면'), ('ed', '뮤즈에 **아이 사진**이랑'), ('ed', '**캡션 프롬프트** 넣으면 끝!'))
# (시작, 길이, 자막). 얼굴이 이중으로 겹치는 10.7~11.2초, 12.65~13.2초와 눈 감은 8.7~9.7초는 잘라냄
seg = [
    (0.8, 1.6, H, False), (2.4, 1.9, H, True),
    (4.9, 1.7, B(('ed', '초등학생')), False),
    (7.0, 1.6, B(('ed', '중학생')), False),
    (9.7, 0.95, UP, False), (11.2, 1.4, UP, True),
    (13.2, 1.75, END, False),
]
clips = [{'src': V, 'start': t, 'dur': d, 'pos': 'low', 'text': x, **({'still': True} if st else {})} for t, d, x, st in seg]
clips.append({'src': V.replace('muse_v5.mp4', 'last.jpg'), 'dur': 0.8, 'zoom': 0.02, 'pos': 'low', 'text': END, 'still': True})
clips.append({'src': V.replace('muse_v5.mp4', 'first.jpg'), 'dur': 3.2, 'zoom': 0.03, 'pos': 'low', 'text': HOW})
t = sum(c['dur'] for c in clips)
json.dump({'grade': 'none', 'pos': 'low', 'clips': clips}, open(f'{HERE}/2026-12-31_main.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(round(t, 2))
