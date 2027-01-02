#!/usr/bin/env python3
"""완성 영상에 효과음 얹기 (영상은 그대로, 소리만 추가)
python3 studio/sfx.py <in.mp4> <cues.json> <out.mp4>
cues.json: [{"t": 초, "s": "pop", "v": 음량(기본은 library.json), "dur": 최대 길이}]
소리 목록: studio/sfx/library.json (vidIQ 효과음 라이브러리 id). wav는 저장소에 올리지 않는다.
wav가 없으면 vidiq_sound_effect_search(includeAudioUrls)로 같은 id를 찾아 studio/sfx/wav/<이름>.wav 로 받는다.
음악은 인스타 앱에서 추가 → 앱에서 '원본 오디오' 음량을 켜 두어야 효과음이 들린다.
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))


def mix(src, cues, out):
    lib = json.load(open(os.path.join(HERE, 'sfx', 'library.json'), encoding='utf-8'))
    need = {c['s'] for c in cues}
    miss = [n for n in need if n not in lib or not os.path.exists(os.path.join(HERE, 'sfx', 'wav', n + '.wav'))]
    if miss:
        sys.exit('효과음 파일 없음: ' + ', '.join(f"{n} ({lib.get(n, {}).get('id', '목록에 없음')})" for n in miss))
    total = float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of', 'csv=p=0', src],
                                 capture_output=True, text=True).stdout)
    # 겹침 방지: 앞 소리가 끝나기 전에 다음 소리가 시작하면 멈춘다 (2027-01-02 사용자: "두개가 겹치는 느낌이 이상해")
    cues = sorted(cues, key=lambda c: c['t'])
    def end(c):
        q = os.path.join(HERE, 'sfx', 'wav', c['s'] + '.wav')
        n = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', q], capture_output=True, text=True).stdout)
        return c['t'] + min(n, c.get('dur') or n)
    bad = [f"{a['s']} {a['t']:.2f}초 ↔ {b['s']} {b['t']:.2f}초" for a, b in zip(cues, cues[1:]) if end(a) > b['t']]
    if bad:
        sys.exit('효과음이 겹침: ' + ', '.join(bad))
    inp, fc = [], ''
    for i, c in enumerate(cues):
        inp += ['-i', os.path.join(HERE, 'sfx', 'wav', c['s'] + '.wav')]
        d = c.get('dur')
        cut = f"atrim=0:{d},afade=t=out:st={max(0, d - 0.3):.3f}:d=0.3," if d else ''
        ms = max(0, round(c['t'] * 1000))
        fc += f"[{i + 1}:a]{cut}aformat=sample_rates=48000:channel_layouts=stereo,volume={c.get('v', lib[c['s']]['v'])},adelay={ms}|{ms}[a{i}];"
    fc += ''.join(f'[a{i}]' for i in range(len(cues)))
    fc += f"amix=inputs={len(cues)}:normalize=0:duration=longest,volume=2.2,alimiter=limit=0.8:level=0,apad,atrim=0:{total}[a]"
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, *inp, '-filter_complex', fc, '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)


if __name__ == '__main__':
    mix(sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8')), sys.argv[3])
    print('✔', sys.argv[3])
