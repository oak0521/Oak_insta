#!/usr/bin/env python3
"""릴스 자동 컷편집 v2 — 벤치마크 템플릿 '1초 컷 + 문장 이어쓰기'

벤치마크 (2026-11 분석):
- @itshani.gogo 루덴시아 릴스 27만 조회(본인 중앙값 54배): 1초 하드컷, 문장을 컷마다 2~4어절로 나눠 이어 씀,
  흰색 굵은 고딕 + 검정 외곽선, 화면 상단 중앙, 가격·거리·유일성 3연타 훅
- @hamtorigo 크리스마스 빌리지 77만 조회: 1.0초 컷 고정 + 히어로 컷만 2초, 따뜻한 골드 하이콘트라스트 색감

사용법: python3 studio/reel.py <reel.json> [out.mp4]

reel.json
{
  "grade": "warm_night",                 # 색보정 프리셋 (warm_night | natural)
  "clips": [
    {"src": "a.MOV", "start": 1.0, "dur": 1.0, "text": ["아기는 입장료 0원인"],
     "crop": [x, y, w, h],                # 원본 대비 비율(0~1). 아빠 얼굴 등 잘라낼 때
     "stab": true,                       # 손떨림 보정 (vidstab 2-pass)
     "snow": true},                      # 인공눈 오버레이 (실제 인공눈 뿌리는 장소에서만)
    {"src": "b.jpg", "dur": 1.0, "text": ["*핀란드 산타 공식 마을"]},
    {"card": "card.png", "dur": 2.0, "text": ["..."]}
  ]
}
- text 앞에 * 를 붙이면 선샤인 옐로(강조), 아니면 흰색
- 경로는 JSON 파일 기준 상대경로
"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, 'fonts', 'Pretendard-Black.otf')
W, H, FPS = 1080, 1920, 30
CREAM = '0xFFF8EE'
SNOW = os.path.join(HERE, 'fx', 'snow.mp4')  # fx_snow.py로 생성

GRADES = {
    'none': "null",  # 그래픽 카드용 (색 보정 없음)
    'xmas_clean': "eq=contrast=1.07:brightness=0.025:saturation=1.12:gamma=1.07,colorbalance=rs=-0.02:bs=0.03:rm=-0.02:bm=0.01:rh=0.02:bh=-0.01,vibrance=intensity=0.15,unsharp=5:5:0.4",  # 실내 조명 누런기 빼고 밝게 (2026-12-12 별마당)
    'autumn_pop': "eq=contrast=1.08:saturation=1.15:gamma=1.02,vibrance=intensity=0.25,colorbalance=rs=0.04:bs=-0.03:rm=0.03:bm=-0.03,unsharp=5:5:0.4",  # 2026-12-12 버스 썸네일 보정 기준 (단풍 팝)
    # 야간 조명 씬: 블랙 포인트 내리고 하이라이트 골드, 채도 약간 업 (벤치마크 '따뜻한 골드 하이콘트라스트')
    # xmas_glow가 영상에서 뿌옇다는 피드백(2026-12-14) → 대비↑·감마 원복·글로우 약하게(밝은 점만, 30%)·샤픈↑
    'xmas_crisp': "eq=contrast=1.10:brightness=0.0:saturation=1.14:gamma=1.0,colorbalance=rs=-0.02:bs=0.03:rm=-0.02:bm=0.01:rh=0.02:bh=-0.01,vibrance=intensity=0.18,unsharp=5:5:0.8,"
                  "format=gbrp,split[gla][glb];[glb]curves=all='0/0 0.75/0 0.95/0.5 1/1',gblur=sigma=10[glg];[gla][glg]blend=all_mode=screen:all_opacity=0.3",
    'xmas_glow': "eq=contrast=1.08:brightness=0.02:saturation=1.14:gamma=1.05,colorbalance=rs=-0.02:bs=0.03:rm=-0.02:bm=0.01:rh=0.02:bh=-0.01,vibrance=intensity=0.18,unsharp=5:5:0.4,"
                 "format=gbrp,split[gla][glb];[glb]curves=all='0/0 0.6/0 0.85/0.6 1/1',gblur=sigma=18[glg];[gla][glg]blend=all_mode=screen:all_opacity=0.7",  # xmas_clean + 조명 하이라이트 글로우 (2026-12-12 별마당 v3)
    'warm_night': "eq=contrast=1.10:saturation=1.18:gamma=0.97,colorbalance=rs=0.03:bs=-0.03:rm=0.03:bm=-0.02:rh=0.02:bh=-0.03,"
                  "curves=all='0/0 0.12/0.08 0.5/0.52 1/1'",
    'natural': "eq=contrast=1.04:saturation=1.08",
    # 밝은 실내 랜드마크(트리 등) '인스타 감성': 밝고 쨍하게, 하이라이트 웜·그림자 살짝 쿨, 선명도 업 (2026-12-08 하남 레고 표지)
    'bright_pop': "hqdn3d=1.2:1.2:0:0,eq=contrast=1.12:brightness=0.03:saturation=1.24:gamma=1.06,"
                  "colorbalance=rh=0.06:gh=0.02:bh=-0.05:rs=-0.03:bs=0.04,unsharp=7:7:1.3:5:5:0.0",
}


def text_filters(lines, tmp, y0=330):
    fs, gap = 88, 118
    out = []
    for i, raw in enumerate(lines or []):
        color = '0xFFD23F' if raw.startswith('*') else 'white'
        tf = os.path.join(tmp, f'txt_{os.getpid()}_{len(os.listdir(tmp))}.txt')
        open(tf, 'w', encoding='utf-8').write(raw.lstrip('*'))
        out.append(f"drawtext=fontfile='{FONT}':textfile='{tf}':fontsize={fs}:fontcolor={color}"
                   f":borderw=5:bordercolor=black@0.55:shadowx=0:shadowy=6:shadowcolor=black@0.35"
                   f":x=(w-tw)/2:y={y0 + i * gap}")
    return out


def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if r.returncode:
        sys.exit(r.stderr[-2000:])


def crop_expr(c):
    if 'crop' not in c:
        return []
    x, y, w, h = c['crop']
    return [f"crop=iw*{w}:ih*{h}:iw*{x}:ih*{y}"]


def zoom_expr(z, frames):
    """영상 줌인: {"to":1.15,"focus":[x,y],"at":시작초,"dur":걸리는 초}. 표정·숫자 강조용, 릴스당 2~3번까지"""
    to, (fx, fy) = float(z.get('to', 1.15)), z.get('focus', [0.5, 0.4])
    a, n = float(z.get('at', 0)) * FPS, max(1, float(z.get('dur', frames / FPS)) * FPS)
    p = f"clip((on-{a})/{n},0,1)"
    return (f"scale={W*2}:{H*2}:flags=lanczos,zoompan=z='1+{to-1}*{p}*{p}*(3-2*{p})':x='(iw-iw/zoom)*{fx}':y='(ih-ih/zoom)*{fy}'"
            f":d=1:s={W}x{H}:fps={FPS}")


def main():
    spec_path = os.path.abspath(sys.argv[1])
    base = os.path.dirname(spec_path)
    spec = json.load(open(spec_path, encoding='utf-8'))
    global FPS
    FPS = int(spec.get('fps', FPS))  # 60프레임 원본은 "fps": 60 (2027-01-01 눈썰매, 사용자 "더 부드럽고 실감나서")
    grade = GRADES[spec.get('grade', 'warm_night')]
    out = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(spec_path)[0] + '.mp4')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = tempfile.mkdtemp()
    segs = []
    # 자막: textfx(HTML/CSS 애니메이션) → 투명 PNG 시퀀스로 일괄 렌더
    jobs = [{'out': os.path.join(tmp, f'tx{i:02d}'), 'lines': c['text'], 'pos': c.get('pos', spec.get('pos', 'top')), 'still': c.get('still', False)}
            for i, c in enumerate(spec['clips']) if c.get('text')]
    jf = os.path.join(tmp, 'jobs.json'); json.dump(jobs, open(jf, 'w'), ensure_ascii=False)
    subprocess.run(['node', os.path.join(HERE, 'textfx.js'), jf], check=True)
    cf = []
    cum = 0.0  # 누적 시간 기준 프레임 계산 → 박자 싱크 시 오차 누적 방지
    for i, c in enumerate(spec['clips']):
        dur = float(c.get('dur', 1.0))
        frames = round((cum + dur) * FPS) - round(cum * FPS); cum += dur
        cf.append(frames)
        nx = spec['clips'][i + 1].get('trans') if i + 1 < len(spec['clips']) else None
        if nx:  # 다음 컷과 겹칠 여유분. 전체 길이와 컷 시작점은 그대로
            ex = round(float(nx.get('dur', .25)) * FPS); frames += ex; dur += ex / FPS
        seg = os.path.join(tmp, f'{i:02d}.mp4')
        txt = []  # 자막은 textfx 오버레이로 처리
        cover = [f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos", f"crop={W}:{H}"]
        if 'card' in c:
            inp = ['-loop', '1', '-t', str(dur), '-i', os.path.join(base, c['card'])]
            vf = [f"scale={W}:-2", f"pad={W}:{H}:0:(oh-ih)/2+120:color={CREAM}"] 
            txt = []
        elif os.path.splitext(c['src'])[1].lower() in ('.mov', '.mp4', '.m4v'):
            src = os.path.join(base, c['src'])
            pre = 0.5 if c.get('stab') else 0  # 손떨림 보정 앞뒤 여유
            ss = max(0, float(c.get('start', 0)) - pre)
            sp = float(c.get('speed', 1.0))  # 0.6 = 슬로모션 (빠른 무빙 전경용, 2026-12-12 별마당)
            src_dur = dur * sp
            inp = ['-ss', str(ss), '-t', str(src_dur + 2 * pre), '-i', src]
            base_vf = crop_expr(c) + [f"scale=-2:{int(H * 1.15) if c.get('stab') else H}:flags=lanczos"]
            if c.get('stab'):
                trf = os.path.join(tmp, f'{i}.trf')
                run(['ffmpeg', '-y', *inp, '-vf', ','.join(base_vf + [f"vidstabdetect=shakiness=6:accuracy=12:result={trf}"]), '-f', 'null', '-'])
                base_vf += [f"vidstabtransform=input={trf}:smoothing=18:zoom=4:optzoom=0", "unsharp=5:5:0.6"]
            vf = base_vf + cover + [f"fps={FPS}", f"trim=start={pre}:duration={src_dur}", f"setpts=(PTS-STARTPTS)/{sp}", f"fps={FPS}", GRADES[c['grade']] if c.get('grade') else grade]
            if c.get('zoomin'):
                vf.append(zoom_expr(c['zoomin'], frames))
        else:  # 사진: 커버 크롭 + 느린 푸시인 (벤치마크 'slow push-in')
            inp = ['-loop', '1', '-t', str(dur), '-i', os.path.join(base, c['src'])]
            zm = float(c.get('zoom', 0.05))          # 줌 끝 배율 증가량 (증빙 사진 줌인: 0.25 등)
            fx, fy = c.get('focus', [0.5, 0.5])      # 줌 중심 (0~1)
            vf = crop_expr(c) + [f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase", f"crop={W*2}:{H*2}",
                                 f"zoompan=z='1+{zm}*on/{frames}':x='(iw-iw/zoom)*{fx}':y='(ih-ih/zoom)*{fy}':d={frames}:s={W}x{H}:fps={FPS}",
                                 GRADES[c['grade']] if c.get('grade') else grade]
        snow_in, fc = [], f"[0:v]{','.join(vf)},setsar=1"
        for k, (bx, by, bw, bh) in enumerate(c.get('blur', [])):  # 낯선 사람 얼굴 영역 블러 (출력 화면 비율 x,y,w,h)
            fc += (f"[pb{k}];[pb{k}]split[pa{k}][pc{k}];[pc{k}]crop={int(W*bw)}:{int(H*bh)}:{int(W*bx)}:{int(H*by)},"
                   f"boxblur={c.get('blur_r', 10)}:2"
                   # blur_feather(px): 박스 위쪽 가장자리를 그라데이션으로 (2026-12-21 투하츠 문 컷, 하드 경계 방지)
                   + (f",format=yuva420p,geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='min(255,255*Y/{c['blur_feather']})'"
                      if c.get('blur_feather') else "")
                   + f"[pd{k}];[pa{k}][pd{k}]overlay={int(W*bx)}:{int(H*by)}")
        if c.get('snow'):  # 실제 스노우타임 인공눈 오버레이 (screen 블렌드)
            snow_in = ['-stream_loop', '-1', '-ss', str(i * 0.7 % 6), '-i', SNOW]
            fc += f",format=gbrp[b];[2:v]scale={W}:{H},format=gbrp[s];[b][s]blend=all_mode=screen:all_opacity={c.get('snow_amt', 0.9)}"
        tx_in = []
        if c.get('text'):
            tx_in = ['-framerate', '30', '-i', os.path.join(tmp, f'tx{i:02d}', '%04d.png')]
            ti = 3 if snow_in else 2
            fc += f",format=yuv420p[m];[{ti}:v]format=rgba[t];[m][t]overlay=0:0:eof_action=repeat"
        fc += ",format=yuv420p[v]"
        run(['ffmpeg', '-y', *inp, '-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=44100:cl=stereo', *snow_in, *tx_in,
             '-filter_complex', fc, '-map', '[v]', '-an',
             '-frames:v', str(frames), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
             seg])
        segs.append(seg)
        print(f'  컷 {i + 1}/{len(spec["clips"])} 완료', flush=True)
    if any(c.get('trans') for c in spec['clips'][1:]):
        g, acc, n = f'[0:v]settb=AVTB,fps={FPS}[x0];', 'x0', cf[0]
        for i, c in enumerate(spec['clips'][1:], 1):
            g += f'[{i}:v]settb=AVTB,fps={FPS}[y{i}];'
            tr = c.get('trans')
            g += (f"[{acc}][y{i}]xfade=transition={tr.get('type', 'smoothleft')}:duration={round(float(tr.get('dur', .25)) * FPS) / FPS}:offset={n / FPS}[x{i}];"
                  if tr else f'[{acc}][y{i}]concat=n=2:v=1:a=0,settb=AVTB,fps={FPS}[x{i}];')
            acc = f'x{i}'; n += cf[i]
        joined = os.path.join(tmp, 'joined.mp4')
        run(['ffmpeg', '-y', *sum([['-i', q] for q in segs], []), '-filter_complex', g.rstrip(';'), '-map', f'[{acc}]', '-r', str(FPS),
             '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', joined])
        vin = ['-i', joined]
    else:
        lst = os.path.join(tmp, 'list.txt')
        open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
        vin = ['-f', 'concat', '-safe', '0', '-i', lst]
    run(['ffmpeg', '-y', *vin, '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
         '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', out])
    if spec.get('sfx') or any(c.get('sfx') for c in spec['clips']):  # 효과음: clip의 "sfx" 는 컷 시작 기준 초
        import sfx
        t, cues = 0, list(spec.get('sfx', []))
        for c, f in zip(spec['clips'], cf):
            cues += [{**q, 't': t / FPS + q.get('t', 0)} for q in c.get('sfx', [])]; t += f
        q = out.replace('.mp4', '_효과음.mp4'); sfx.mix(out, cues, q); print(f'✔ {q}')
    print(f'✔ {out}')
    m = spec.get('music')
    if m and os.path.exists(m['track']):  # 박자 확인용 미리보기 (업로드는 무음본 + 인스타 앱에서 음악 추가)
        prev = out.replace('.mp4', '_music_preview.mp4')
        run(['ffmpeg', '-y', '-i', out, '-ss', str(m['start']), '-i', m['track'], '-map', '0:v', '-map', '1:a',
             '-c:v', 'copy', '-c:a', 'aac', '-af', f"afade=t=out:st={m['total'] - 1.2}:d=1.2", '-shortest', prev])
        print(f'✔ {prev}')


if __name__ == '__main__':
    main()
