#!/usr/bin/env python3
"""음원 박자에 컷 맞추기
python3 studio/beatsync.py <reel.json> <track(mp4/mp3)> <곡 시작초> <박자수,박자수,...>
→ reel.json 각 clip의 dur를 박자 경계에 맞춰 덮어씀 + music 메타 기록
음원 파일은 분석·미리보기용. 업로드본은 무음, 음악은 인스타 앱에서 같은 곡·같은 시작점으로 추가.
"""
import json, subprocess, sys, numpy as np
spec_p, track, start, beats = sys.argv[1], sys.argv[2], float(sys.argv[3]), [int(b) for b in sys.argv[4].split(',')]
sr, hop = 22050, 512
x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', track, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'],
                                 capture_output=True).stdout, np.float32)
fps = sr / hop
fr = np.lib.stride_tricks.sliding_window_view(np.pad(x, (512, 512)), 1024)[::hop]
S = np.log1p(np.abs(np.fft.rfft(fr * np.hanning(1024), axis=1)))
flux = np.r_[0, np.maximum(0, np.diff(S, axis=0)).sum(1)]
flux = np.maximum(flux - np.convolve(flux, np.ones(16) / 16, 'same'), 0)
a, b = int(start * fps), int((start + 30) * fps)
seg = flux[a:b]; ac = np.correlate(seg, seg, 'full')[len(seg) - 1:]
lags = np.arange(len(ac)) / fps; bpm_all = 60 / np.maximum(lags, 1e-9)
per = lags[np.argmax(ac * ((bpm_all > 70) & (bpm_all < 180)))]
phase = max(np.arange(0, per, 0.005), key=lambda o: sum(seg[int((o + k * per) * fps)] for k in range(int(25 / per))))
grid = [phase + k * per for k in range(400)]  # 릴스 시간 기준 박자 (곡 start 지점이 0초)
spec = json.load(open(spec_p, encoding='utf-8'))
assert len(beats) == len(spec['clips']), f"박자 수 {len(beats)} != 컷 수 {len(spec['clips'])}"
t, k = 0.0, 0
for c, n in zip(spec['clips'], beats):
    k += n; end = grid[k - 1] if k > 0 else grid[0]
    c['dur'] = round(end - t, 3); t = end
spec['music'] = {'track': track, 'start': start, 'bpm': round(60 / per, 1), 'beat': round(per, 4), 'first_beat': round(phase, 3), 'total': round(t, 2)}
json.dump(spec, open(spec_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(spec['music']); print([c['dur'] for c in spec['clips']])
