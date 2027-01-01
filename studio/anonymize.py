#!/usr/bin/env python3
"""가족 외 얼굴·번호판 블러 (2026-12-25 파라다이스시티, 사용자 지시 "가족 외는 모자이크")
사용: <deface 설치된 python> studio/anonymize.py in.MOV out.mp4 --start 0 --dur 2 [--keep "cy>0.4"] [--box t0,t1,x,y,w,h ...] [--dbg]
- 얼굴: deface의 CenterFace. 검출이 끊겨도 앞뒤 프레임 박스를 이어서 가림(깜빡임 방지)
- --keep: 가리지 않을 얼굴(시우·엄마) 조건. 변수 cx, cy, w, h (화면 비율), t(초)
- --plates: 번호판 자동 검출(open-image-models) / --crop x,y,w,h: 원본에서 먼저 잘라 화질 유지
- --box: 번호판 등 수동 영역(시간 구간, 화면 비율)
"""
import argparse, subprocess, numpy as np, cv2
from deface.centerface import CenterFace
W, H, FPS = 1080, 1920, 30
a = argparse.ArgumentParser(); a.add_argument('src'); a.add_argument('out'); a.add_argument('--start', type=float, default=0); a.add_argument('--dur', type=float, required=True)
a.add_argument('--keep', default='False'); a.add_argument('--box', action='append', default=[]); a.add_argument('--thr', type=float, default=0.18); a.add_argument('--hold', type=int, default=8); a.add_argument('--plates', action='store_true'); a.add_argument('--crop', default='0,0,1,1'); a.add_argument('--step', type=int, default=1, help='N프레임마다 검출(앞뒤 hold로 이어 가림)'); a.add_argument('--band', default='0,1', help='번호판 찾을 높이 범위'); a.add_argument('--phold', type=int, default=5); a.add_argument('--dbg', action='store_true'); a.add_argument('--fps', type=int, default=30)
a = a.parse_args(); FPS = a.fps
cx, cy, cw, ch = map(float, a.crop.split(','))
raw = subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-ss', str(a.start), '-t', str(a.dur), '-i', a.src, '-vf', f'crop=iw*{cw}:ih*{ch}:iw*{cx}:ih*{cy},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS}', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE, check=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
cf = CenterFace(in_shape=None, backend='onnxrt', override_execution_provider='CPUExecutionProvider')
lp = None
if a.plates:
    from open_image_models import LicensePlateDetector
    lp = LicensePlateDetector(detection_model='yolo-v9-t-640-license-plate-end2end', conf_thresh=0.12)
det, pl = [], []
b0, b1 = [int(float(v) * H) for v in a.band.split(',')]
for i, f in enumerate(F):
    if i % a.step and i != len(F) - 1: det.append([]); pl.append([]); continue
    d, _ = cf(f, threshold=a.thr); r = []
    for x1, y1, x2, y2, s in d:
        v = dict(cx=(x1 + x2) / 2 / W, cy=(y1 + y2) / 2 / H, w=(x2 - x1) / W, h=(y2 - y1) / H, t=i / FPS)
        r.append((x1, y1, x2, y2, bool(eval(a.keep, {}, v))))
    det.append(r); q = []
    if lp:  # 작은 번호판도 잡히게 타일로 나눠 검출
        for oy in range(b0, max(b0 + 1, b1 - 100), 540):
            for tx in range(3):
                ox = tx * 270; t = f[oy:oy + 640, ox:ox + 540]
                for b in lp.predict(cv2.resize(t, None, fx=1.2, fy=1.2)):
                    b = b.bounding_box; q.append((b.x1 / 1.2 + ox, b.y1 / 1.2 + oy, b.x2 / 1.2 + ox, b.y2 / 1.2 + oy))
    pl.append(q)
boxes = [tuple(map(float, b.split(','))) for b in a.box]
enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast', '-pix_fmt', 'yuv420p', a.out], stdin=subprocess.PIPE)
n = 0
for i, f in enumerate(F):
    m = np.zeros((H, W), np.uint8)
    for j in range(max(0, i - a.hold), min(len(F), i + a.hold + 1)):
        for x1, y1, x2, y2, k in det[j]:
            if k: continue
            cv2.ellipse(m, (int((x1 + x2) / 2), int((y1 + y2) / 2)), (int((x2 - x1) * .72) + 5, int((y2 - y1) * .68) + 5), 0, 0, 360, 255, -1); n += j == i
        for x1, y1, x2, y2 in (pl[j] if abs(j - i) <= a.phold else []):
            cv2.rectangle(m, (int(x1) - 5, int(y1) - 4), (int(x2) + 5, int(y2) + 4), 255, -1)
    for x1, y1, x2, y2, k in det[i]:  # 가족 얼굴은 지우지 않기
        if k: cv2.ellipse(m, (int((x1 + x2) / 2), int((y1 + y2) / 2)), (int((x2 - x1) * .6), int((y2 - y1) * .6)), 0, 0, 360, 0, -1)
    for t0, t1, x, y, w, h in boxes:
        if t0 <= i / FPS <= t1: m[int(y * H):int((y + h) * H), int(x * W):int((x + w) * W)] = 255
    g = f.copy()
    if a.dbg:
        for x1, y1, x2, y2, k in det[i]: cv2.rectangle(g, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0) if k else (0, 0, 255), 4)
    elif m.any():
        s = cv2.resize(cv2.resize(cv2.GaussianBlur(f, (0, 0), 14), (W // 24, H // 24), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_CUBIC)
        al = (cv2.GaussianBlur(m, (0, 0), 4).astype(np.float32) / 255)[..., None]; g = (f * (1 - al) + s * al).astype(np.uint8)
    enc.stdin.write(g.tobytes())
enc.stdin.close(); enc.wait(); print(a.out.split('/')[-1], len(F), 'frames', n, 'blurred dets', sum(k for r in det for *_, k in r), 'kept')
