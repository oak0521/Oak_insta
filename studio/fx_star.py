#!/usr/bin/env python3
"""트리 조명 별빛(크로스 필터) 보정.
아이폰 18 Pro 조리개 F4 촬영의 빛갈라짐을 17 Pro 이하 영상에서 재현한다.
실제 조명 점광원에만 광선을 붙이는 광학 필터 재현이라 '존재하지 않는 요소 생성'이 아님.

사용: python3 studio/fx_star.py <in> <out> [--ss 초] [--t 초] [--len 광선길이] [--gain 세기] [--thr 임계] [--wb fluor|auto]
이미지(.jpg/.png) 입력이면 한 장, 영상이면 영상 출력 (무음).
"""
import argparse, subprocess, os

def graph(ray=14, gain=5.0, thr=0.30, wb='fluor', diag=True, pre='', W=1080, H=1920):
    # 1) 기본 보정: 노출 살짝 내려 전구를 '점'으로, 형광등 WB 느낌(색온도 낮춰 전구 노랑을 금빛으로, 배경 청록)
    wbf = "colortemperature=temperature=8200:mix=0.6:pl=0.6," if wb == 'fluor' else ""  # 형광등 WB = 화면을 차갑게(전구는 노랑→금빛, 배경은 청록)
    base = (f"{pre + ',' if pre else ''}scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,"
            f"{wbf}eq=contrast=1.10:brightness=-0.035:saturation=1.22:gamma=0.97,"
            f"unsharp=5:5:0.9:5:5:0.0,format=gbrp")
    k = thr
    hl = f"curves=all='0/0 {k:.2f}/0 1/1'"          # 가장 밝은 점만 남김
    boost = f"lutrgb=r='min(val*{gain},255)':g='min(val*{gain},255)':b='min(val*{gain},255)'"
    # 2) 점광원만 추출: 원본 - 넓게 흐린 원본(탑햇) → 넓은 흰 면(옷·벽)은 빠지고 작은 전구만 남음
    g = [f"[0:v]{base},split=3[b][p0][p1]",
         "[p1]gblur=sigma=9[pb]",
         f"[p0][pb]blend=all_mode=subtract,{hl},split={4 if diag else 2}[h1][h2]" + ("[h3][h4]" if diag else ""),
         f"[h1]gblur=sigma={ray}:sigmaV=0.6,{boost}[x]",
         f"[h2]gblur=sigma=0.6:sigmaV={ray},{boost}[y]"]
    if diag:
        d = ray * 0.6
        g += [f"[h3]rotate=PI/4:ow=hypot(iw\\,ih):oh=ow:c=black,gblur=sigma={d}:sigmaV=0.6,"
              f"rotate=-PI/4:c=black,crop={W}:{H},lutrgb=r='min(val*{gain*0.7},255)':g='min(val*{gain*0.7},255)':b='min(val*{gain*0.7},255)'[d1]",
              f"[h4]rotate=-PI/4:ow=hypot(iw\\,ih):oh=ow:c=black,gblur=sigma={d}:sigmaV=0.6,"
              f"rotate=PI/4:c=black,crop={W}:{H},lutrgb=r='min(val*{gain*0.7},255)':g='min(val*{gain*0.7},255)':b='min(val*{gain*0.7},255)'[d2]",
              "[x][y]blend=all_mode=lighten[xy]", "[d1][d2]blend=all_mode=lighten[dd]",
              "[xy][dd]blend=all_mode=lighten[rays]"]
    else:
        g += ["[x][y]blend=all_mode=lighten[rays]"]
    g += ["[b][rays]blend=all_mode=screen,format=yuv420p[out]"]
    return ";".join(g)

if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('inp'); a.add_argument('out')
    a.add_argument('--ss', type=float, default=0); a.add_argument('--t', type=float, default=None)
    a.add_argument('--len', type=float, default=14); a.add_argument('--gain', type=float, default=5.0)
    a.add_argument('--thr', type=float, default=0.30); a.add_argument('--wb', default='fluor')
    a.add_argument('--nodiag', action='store_true')
    a.add_argument('--pre', default='', help='스케일 전 ffmpeg 필터 (예: crop=1360:1700:40:200)')
    a.add_argument('--size', default='1080x1920', help='출력 크기 (캐러셀은 1080x1350)')
    o = a.parse_args()
    img = o.out.lower().endswith(('.jpg', '.png'))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(o.ss)]
    if o.t and not img: cmd += ['-t', str(o.t)]
    cmd += ['-i', o.inp, '-filter_complex', graph(o.len, o.gain, o.thr, o.wb, not o.nodiag, o.pre, *map(int, o.size.split('x'))), '-map', '[out]']
    cmd += (['-frames:v', '1', '-q:v', '2'] if img else ['-an', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-r', '30'])
    cmd += [o.out]
    subprocess.run(cmd, check=True)
    print(o.out)
