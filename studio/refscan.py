#!/usr/bin/env python3
"""레퍼런스 릴스 편집 뜯어보기: 컷 길이·리듬·소리·자막 자리를 숫자로
python3 studio/refscan.py <video.mp4> <outDir> [audio]  → report.json, sheet.jpg(컷마다 1장, 시간 표기)
따라 하는 것은 리듬·구성·자막 위치까지. 남의 문구·영상·캐릭터는 그대로 쓰지 않는다.
"""
import json, os, re, subprocess, sys
import numpy as np
v, out = sys.argv[1:3]; au = sys.argv[3] if len(sys.argv) > 3 else v  # 인스타 원본은 영상·소리가 따로 올 때가 있다
os.makedirs(out, exist_ok=True)
pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height,r_frame_rate', '-of', 'json', v], capture_output=True, text=True).stdout)
D = float(pr['format']['duration'])
# 컷: 작은 화면으로 줄여 장면 변화량을 잰다
log = subprocess.run(['ffmpeg', '-i', v, '-vf', "scale=180:-2,select='gt(scene,0.28)',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
cuts = [0.0]
for t in map(float, re.findall(r'pts_time:([\d.]+)', log)):
    if t - cuts[-1] > .25: cuts.append(t)
L = np.diff(cuts + [D])
rep = {'duration': round(D, 2), 'cuts': len(cuts), 'cut_median': round(float(np.median(L)), 2), 'cut_min': round(float(L.min()), 2), 'cut_max': round(float(L.max()), 2),
       'cuts_first3s': sum(c < 3 for c in cuts), 'cut_times': [round(c, 2) for c in cuts], 'cut_lengths': [round(float(x), 2) for x in L]}
# 소리: 갑자기 커지는 순간이 컷과 겹치는 비율 → 박자·효과음에 맞춰 잘랐는지
if au != v or any(s['codec_type'] == 'audio' for s in pr['streams']):
    sr, hop = 22050, 512
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', au, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
    fr = np.lib.stride_tricks.sliding_window_view(np.pad(x, (512, 512)), 1024)[::hop]
    S = np.log1p(np.abs(np.fft.rfft(fr * np.hanning(1024), axis=1))); fl = np.r_[0, np.maximum(0, np.diff(S, axis=0)).sum(1)]
    fl = np.maximum(fl - np.convolve(fl, np.ones(20) / 20, 'same'), 0); th = fl.mean() + 1.5 * fl.std()
    on = [i * hop / sr for i in range(1, len(fl) - 1) if fl[i] > th and fl[i] >= fl[i - 1] and fl[i] > fl[i + 1]]
    hit = sum(any(abs(o - c) < .1 for o in on) for c in cuts[1:])
    chance = 1 - np.exp(-len(on) / D * .2)  # 우연히 겹칠 확률
    rep.update(sound_hits_per_sec=round(len(on) / D, 2), cuts_on_sound=f'{hit}/{len(cuts) - 1}', cuts_on_sound_by_chance=f'{chance:.0%}')
json.dump(rep, open(f'{out}/report.json', 'w'), ensure_ascii=False, indent=1)
pick = [min(D - .05, c + min(.5, l / 2)) for c, l in zip(cuts, L)][:40]
for i, t in enumerate(pick):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', v, '-frames:v', '1', '-vf', f"scale=270:480:force_original_aspect_ratio=decrease,pad=270:480,drawtext=text='{cuts[i]:.1f}s':x=8:y=8:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@.6", f'{out}/c{i:02d}.jpg'])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '1', '-i', f'{out}/c%02d.jpg', '-vf', f'tile=10x{-(-len(pick) // 10)}', '-frames:v', '1', f'{out}/sheet.jpg'])
print(json.dumps({k: rep[k] for k in rep if k not in ('cut_times', 'cut_lengths')}, ensure_ascii=False))
