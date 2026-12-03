#!/usr/bin/env python3
"""움직이는 카드뉴스 캐러셀 (ref: @_jenny_journey, @go_with_iru, @threecorn_trip — benchmarks/2026-12-03_움직이는_캐러셀.md)

글자·레이아웃은 카드 템플릿 그대로, 배경만 영상. 장에 "clips"가 있으면 영상 장(mp4), 없으면 이미지 장(png).
  python3 studio/carousel_video.py <deck.json> <outDir>

장 예시
  {"type": "mphoto", "title": "...", "body": "...",
   "clips": [{"src": "a.MOV", "start": 3, "dur": 1.2, "stab": true}, {"src": "b.jpg", "dur": 1.5}],
   "focus": 0.45}     # 1080x1920 배경에서 1350 높이를 자를 세로 위치(0=위, 0.5=가운데)
clips 문법은 reel.py와 같음(경로는 덱 JSON 기준). text는 쓰지 않음(글자는 카드 레이어).
"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if r.returncode:
        sys.exit(r.stderr[-1500:])


def main():
    deck_path, out = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    deck = json.load(open(deck_path, encoding='utf-8'))
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp()
    # 1) 카드 레이어: 영상 장은 투명 배경 PNG
    run(['node', os.path.join(HERE, 'render.js'), deck_path, os.path.join(tmp, 'cards')])
    for i, s in enumerate(deck['slides'], 1):
        card = os.path.join(tmp, 'cards', f'{i:02d}.png')
        if not s.get('clips'):
            os.replace(card, os.path.join(out, f'{i:02d}.png'))
            continue
        # 2) 배경 영상: reel.py로 1080x1920 무자막 컷편집 (경로 기준을 덱 폴더로 맞춤)
        spec = {'grade': deck.get('grade', 'natural'),
                'clips': [{**c, 'src': os.path.join(os.path.dirname(deck_path), c['src'])} for c in s['clips']]}
        sp = os.path.join(tmp, f'bg{i:02d}.json'); json.dump(spec, open(sp, 'w'), ensure_ascii=False)
        bg = os.path.join(tmp, f'bg{i:02d}.mp4')
        run([sys.executable, os.path.join(HERE, 'reel.py'), sp, bg])
        # 3) 1080x1350으로 자르고 카드 레이어 합성
        y = int((1920 - 1350) * float(s.get('focus', 0.45)))
        run(['ffmpeg', '-y', '-i', bg, '-i', card, '-filter_complex',
             f'[0:v]crop=1080:1350:0:{y}[b];[b][1:v]overlay=0:0,format=yuv420p[v]',
             '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
             '-c:a', 'aac', '-movflags', '+faststart', os.path.join(out, f'{i:02d}.mp4')])
        print(f'  {i:02d}.mp4 영상 장 완료', flush=True)
    if deck.get('caption'):
        open(os.path.join(out, 'caption.txt'), 'w', encoding='utf-8').write(deck['caption'])
    print(f'✔ {out}')


if __name__ == '__main__':
    main()
