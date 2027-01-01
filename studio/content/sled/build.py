#!/usr/bin/env python3
"""집 앞 눈썰매 릴스 (유모차 장갑 꿀팁) 최종 빌드. 승인 2027-01-01.
사용: python3 studio/content/sled/build.py <원본폴더> <미리보기폴더> <작업폴더> <out.mp4>
원본폴더에 <번호>.mp4 가 있으면 원본, 없으면 미리보기(저화질)로 대신 만든다. 어떤 컷이 저화질인지 끝에 출력."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
O, P, W, OUT = map(os.path.abspath, sys.argv[1:5]); os.makedirs(W, exist_ok=True)
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..'))
VENV = os.environ.get('DEFACE_PY', 'python3')
# 이름: 원본, 시작, 길이, 가로 중심 경로(None=세로 원본), 아빠 얼굴 블러 상자(t0,t1,x,y,w,h). 자동 검출은 장갑·모자털까지 흐려서 안 씀
CUT = {
 'mitt':  ('0043', 121.6, 3.0, '0:.42,3.0:.42', ['0,0.5,0.74,0,0.26,0.21', '0.35,1.3,0.52,0,0.48,0.15']),
 'side2': ('0044', 5.6, 2.8, '0:.31,.5:.2,1.2:.17,2.0:.22,2.8:.28', None),
 'str':   ('IMG_0559', 0, 2.4, '0:.49,1:.47,2.4:.48', None),
 'mitt2': ('0043', 124.0, 2.3, '0:.46,1.4:.44,2.3:.42', None),
 'down':  ('0051', 2.6, 2.6, None, None),
 'ride':  ('0038', 27.4, 2.2, '0:.41,1:.42,2.2:.43', None),
 'fall':  ('0040', 23.1, 2.8, '0:.72,.6:.68,1.0:.5,1.5:.3,2.8:.32', None),
 'smile': ('0040', 26.9, 2.0, '0:.81,.9:.80,1.3:.75,2:.69', None),
 'home':  ('0054', 23.6, 2.2, '0:.36,1.2:.42,2.2:.47', None),
 'back':  ('0050', 24.6, 2.8, None, None),
}
low = []
def cut(n):
    src, ss, d, kf, keep = CUT[n]
    if os.path.exists(f'{W}/{n}.mp4'): return  # 작업폴더에 이미 있으면 다시 안 만듦
    f = next((x for x in (f'{O}/{src}.mp4', f'{O}/{src}.mov') if os.path.exists(x)), None)
    if not f: f = f'{P}/{src}.mp4'; low.append(f'{n}({src})')
    a = f'{W}/{n}_a.mp4'; b = f'{W}/{n}.mp4'
    if kf: subprocess.run(['python3', f'{R}/studio/pan_crop.py', f, a, str(ss), str(d), kf], check=True)
    else: subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', f, '-vf', 'scale=1080:1920:flags=lanczos,setsar=1', '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', a], check=True)
    if keep: subprocess.run([VENV, f'{R}/studio/anonymize.py', a, b, '--dur', str(d), *[v for k in keep for v in ('--box', k)], '--fps', '60', '--step', '999', '--thr', '0.99'], check=True)
    else: os.replace(a, b)
with ThreadPoolExecutor(3) as ex: list(ex.map(cut, CUT))
def c(n, d, small, *l, low=False, big=False):
    t = [{'t': '', 's': 'botscrim' if low else 'topscrim'}] + ([{'t': small, 's': 'edk'}] if small else []) + [{'t': x, 's': 'edL' if big else 'ed'} for x in l]
    return dict(src=f'{W}/{n}.mp4', start=0, dur=d, pos='low' if low else 'top', text=t)
L = [c('mitt', 2.8, '두돌 손 시릴까 봐', '썰매에 **유모차 장갑**', '달아줬어요', big=True),
 c('side2', 2.6, '방수 손가락 장갑은 거의 3세 이상', '더 어린 아기 건 **잘 안 보여서**'),
 c('str', 2.2, '유모차 끌 때 쓰는', '**엄마 방한장갑**을', low=True),
 c('mitt2', 2.1, '', '썰매 손잡이에 **쏙**'),
 c('down', 2.4, '양손 넣고 출발했더니', '**딱이더라고요**ㅋㅋ', low=True),
 c('ride', 2.0, '한 바퀴 더, 또 한 바퀴 더', '**내릴 생각 없음**ㅋㅋ'),
 c('fall', 2.6, '그러다가…', '**발라당**ㅋㅋㅋ'),
 c('smile', 1.8, '손은 쏙 빠졌는데', '**웃고 있음**ㅋㅋ'),
 c('home', 2.0, '이제 집에 가자니까…', '**안 가**ㅠㅠ', low=True),
 c('back', 2.6, '썰매는 모던하우스, 장갑은 유모차용', '다음 눈 오기 전에 **저장**해두기')]
json.dump({'fps': 60, 'grade': 'none', 'pos': 'top', 'clips': L}, open(f'{W}/reel.json', 'w'), ensure_ascii=False)
subprocess.run(['python3', f'{R}/studio/reel.py', f'{W}/reel.json', OUT], check=True)
print('저화질로 대신한 컷:', ', '.join(sorted(low)) or '없음')
