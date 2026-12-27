#!/usr/bin/env python3
"""시우 첫 영화(아기상어 싱어롱) 릴스. 기획: studio/plan/2026-12-27_첫영화_아기상어_기획.md"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
I = '../../../inbox/2026-12-26_아기상어영화/'
T = lambda *l: [{'t': '', 's': 'topscrim'}] + [{'t': t, 's': s} for s, t in l]
B = lambda *l: [{'t': '', 's': 'botscrim'}] + [{'t': t, 's': x} for x, t in l]   # 얼굴이 위쪽인 컷은 글자를 아래로
R = lambda n: I + f'raw/IMG_{n}.MOV'
SH = [0.13, 0.06, 0.74, 0.74]      # 진행자 얼굴이 안 들어오는 구간 + 상어 크게
seat = B(('edk', '① 자리'), ('ed', '일반석 말고 **스위트박스**에'), ('ed', '셋이 같이 앉았어요'))
sing = T(('edk', '② 회차'), ('ed', '노래하고 춤춰도 되는'), ('ed', '**싱어롱 회차**로 골랐어요'))
time = B(('edk', '③ 상영시간'), ('ed', '50분이라 짧아서'), ('ed', '**생각보다 집중**해서 봤어요'))
# 엄마가 먹는 순간은 화면에 안 잡혀서, 사람별 강조 없이 한 자막으로 세 컷을 잇는다
pop = B(('ed', 'CGV 팝콘 하나로'), ('ed', '아빠 한입 엄마 한입 **시우 한입**'))
L = {'pos': 'low'}
clips = [
    {'src': R('0416'), 'start': 3.6, 'dur': 2.7, 'crop': SH, 'text': T(('edk', '12/26 의정부CGV 아기상어 무대인사'), ('edL', '27개월 **첫 영화**'), ('edL', '이렇게 골랐더니 잘 봤어요'))},
    {'src': R('0421'), 'start': 62.0, 'dur': 3.0, **L, 'text': B(('ed', '박수 열심히 쳤더니'), ('ed', '**인형 선물**도 받았어요'))},
    {'src': R('0421'), 'start': 35.2, 'dur': 2.3, **L, 'text': seat},
    {'src': R('0422'), 'start': 0.3, 'dur': 2.6, 'crop': [0.12, 0.03, 0.72, 0.72], 'text': sing},
    {'src': I + 'fix/watch.mp4', 'start': 0.2, 'dur': 2.1, **L, 'text': time},
    {'src': I + 'fix/bucket.mp4', 'start': 0.1, 'dur': 1.3, **L, 'text': pop},
    {'src': I + 'fix/dad.mp4', 'start': 0.1, 'dur': 1.4, 'crop': [0.0, 0.20, 0.76, 0.76], **L, 'text': pop, 'still': True},
    {'src': I + 'fix/siwoo.mp4', 'start': 0.2, 'dur': 1.6, 'crop': [0.10, 0.08, 0.80, 0.80], **L, 'text': pop, 'still': True},
    {'src': I + 'j/IMG_0443.jpg', 'dur': 3.0, **L, 'text': B(('edk', '집에선 아직 영상을 안 보여주는데'), ('ed', '영화관 다녀온 뒤에도'), ('ed', '**보여달라고 안 해요**'))},
    {'src': R('0415'), 'start': 0.8, 'dur': 2.3, 'crop': [0.03, 0.12, 0.88, 0.88], **L, 'text': B(('edk', '스위트박스 · 싱어롱 · 50분'), ('ed', '아이 첫 영화 고를 때 보게'), ('edL', '**저장**해두세요'))},
]
json.dump({'grade': 'none', 'pos': 'top', 'clips': clips}, open(f'{HERE}/2026-12-27_main.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(round(sum(c['dur'] for c in clips), 1))
