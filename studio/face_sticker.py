#!/usr/bin/env python3
"""아빠 얼굴 스티커 씌우기: python3 studio/face_sticker.py <사진> <out> <cx> <cy> <size> [a|b] [각도]
cx, cy, size 는 사진 가로 대비 비율(0~1). 예: 0.83 0.42 0.24
"""
import sys, os
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))

def sticker(kind='b'):
    s = Image.open(os.path.join(HERE, 'assets', f'dad_sticker_{kind}.png')).convert('RGBA')
    a = s.getchannel('A').point(lambda v: 0 if v < 140 else min(255, int((v - 140) * 255 / 100)))  # 흐린 후광 제거
    s.putalpha(a)
    return s

def apply(src, out, cx, cy, size, kind='b', angle=0):
    im = Image.open(src).convert('RGB'); w, h = im.size
    s = sticker(kind); sw = int(w * size); s = s.resize((sw, int(sw * s.height / s.width)), Image.LANCZOS)
    if angle: s = s.rotate(angle, expand=True, resample=Image.BICUBIC)
    im.paste(s, (int(w * cx - s.width / 2), int(h * cy - s.height / 2)), s)
    im.save(out, quality=92)

if __name__ == '__main__':
    a = sys.argv
    apply(a[1], a[2], float(a[3]), float(a[4]), float(a[5]), a[6] if len(a) > 6 else 'b', float(a[7]) if len(a) > 7 else 0)
