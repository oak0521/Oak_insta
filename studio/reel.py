#!/usr/bin/env python3
"""릴스 자동 컷편집: reel JSON → 1080x1920 mp4 (무음, 음악은 인스타 앱에서 추가)

사용법: python3 studio/reel.py studio/content/<reel>.json [out.mp4]

JSON 형식
{
  "clips": [
    {"src": "사진.jpg", "dur": 1.5, "lines": ["첫 줄", "*둘째 줄은 탠저린"]},
    {"src": "영상.mov", "dur": 2.5, "start": 0, "lines": ["..."]},
    {"card": "카드.png", "dur": 2.5, "lines": ["저장해두고 가세요"]}
  ]
}
- 경로는 JSON 파일 기준 상대경로
- lines 앞에 * 를 붙이면 탠저린 색, 아니면 네이비
"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, 'fonts', 'Pretendard-ExtraBold.otf')
W, H, FPS = 1080, 1920, 30
INK, MAIN, CREAM = '0x1F2A44', '0xFF6B3D', '0xFFF8EE'


def text_filters(lines, tmp, y0=250):
    fs, gap = 76, 120
    out = []
    for i, raw in enumerate(lines or []):
        color = MAIN if raw.startswith('*') else INK
        t = raw.lstrip('*')
        tf = os.path.join(tmp, f't{abs(hash((raw, i, y0)))}.txt')
        open(tf, 'w', encoding='utf-8').write(t)
        out.append(
            f"drawtext=fontfile='{FONT}':textfile='{tf}':fontsize={fs}:fontcolor={color}"
            f":box=1:boxcolor=white@0.94:boxborderw=26:x=(w-tw)/2:y={y0 + i * gap}")
    return out


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def main():
    spec_path = os.path.abspath(sys.argv[1])
    base = os.path.dirname(spec_path)
    spec = json.load(open(spec_path, encoding='utf-8'))
    out = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(spec_path)[0] + '.mp4')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = tempfile.mkdtemp()
    segs = []
    for i, c in enumerate(spec['clips']):
        dur = float(c.get('dur', 1.5))
        frames = int(dur * FPS)
        seg = os.path.join(tmp, f'{i:02d}.mp4')
        txt = text_filters(c.get('lines'), tmp)
        if 'card' in c:  # 4:5 카드를 크림 배경 가운데에
            src = os.path.join(base, c['card'])
            vf = [f"scale={W}:-2", f"pad={W}:{H}:0:(oh-ih)/2+120:color={CREAM}"] + text_filters(c.get('lines'), tmp, y0=170)
            inp = ['-loop', '1', '-t', str(dur), '-i', src]
        elif os.path.splitext(c['src'])[1].lower() in ('.mov', '.mp4', '.m4v'):
            src = os.path.join(base, c['src'])
            vf = [f"scale={W}:{H}:force_original_aspect_ratio=increase", f"crop={W}:{H}", f"fps={FPS}"] + txt
            inp = ['-ss', str(c.get('start', 0)), '-t', str(dur), '-i', src]
        else:  # 사진: 커버 크롭 + 천천히 줌인
            src = os.path.join(base, c['src'])
            vf = [f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase", f"crop={W*2}:{H*2}",
                  f"zoompan=z='1+0.06*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}"] + txt
            inp = ['-loop', '1', '-t', str(dur), '-i', src]
        run(['ffmpeg', '-y', *inp, '-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=44100:cl=stereo',
             '-vf', ','.join(vf), '-map', '0:v', '-map', '1:a', '-t', str(dur), '-r', str(FPS),
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', seg])
        segs.append(seg)
    lst = os.path.join(tmp, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
    run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', out])
    print(f'✔ {out}')


if __name__ == '__main__':
    main()
