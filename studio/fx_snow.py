#!/usr/bin/env python3
"""인공눈(스노우타임) 오버레이 생성 → studio/fx/snow.mp4 (1080x1920, 검정 배경, screen 블렌드용)

실제 테마파크 인공눈 특징을 따름: 송이가 크고 느리게 흩날림, 조명 받아 밝게 빛남, 원근감(3레이어).
사용: python3 studio/fx_snow.py  (한 번만 생성하면 계속 재사용)
"""
import os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, FPS, SEC = 1080, 1920, 30, 8
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fx', 'snow.mp4')
rng = np.random.default_rng(7)

# (개수, 반지름 범위, 낙하속도 px/s, 블러, 밝기)
LAYERS = [(260, (1.5, 3.0), 90, 0.6, 170), (120, (3.5, 6.0), 160, 1.2, 220), (22, (9, 16), 300, 4.0, 200)]
flakes = []
for n, (r0, r1), v, blur, bright in LAYERS:
    for _ in range(n):
        flakes.append(dict(x=rng.uniform(0, W), y=rng.uniform(0, H), r=rng.uniform(r0, r1), v=v * rng.uniform(0.7, 1.3),
                           sway=rng.uniform(10, 40), ph=rng.uniform(0, 6.28), f=rng.uniform(0.3, 0.8), blur=blur, b=bright))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', f'{W}x{H}', '-r', str(FPS),
                      '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '16', OUT], stdin=subprocess.PIPE)
for i in range(FPS * SEC):
    t = i / FPS
    layers = {}
    for fl in flakes:
        key = fl['blur']
        if key not in layers:
            layers[key] = Image.new('L', (W, H), 0)
        d = ImageDraw.Draw(layers[key])
        y = (fl['y'] + fl['v'] * t) % (H + 40) - 20
        x = (fl['x'] + fl['sway'] * np.sin(fl['ph'] + t * fl['f'] * 6.28)) % W
        r = fl['r']
        d.ellipse((x - r, y - r, x + r, y + r), fill=fl['b'])
    frame = np.zeros((H, W), np.uint16)
    for blur, im in layers.items():
        frame += np.asarray(im.filter(ImageFilter.GaussianBlur(blur)), np.uint16)
    p.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
print('✔', OUT)
