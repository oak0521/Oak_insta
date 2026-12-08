#!/usr/bin/env python3
"""하남 레고 v4 (고정 헤더 + 시계 칩 + 한 줄 자막 + 결론 카드) 빌드
python3 studio/content/hanam_lego/v4_build.py A|B
1) 배경 영상: v4_bg.json → reel.py (자막 없음)  2) 오버레이: overlay_timeline.js  3) 합성 → ready/.../v4/<A|B>.mp4 (무음)
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '../../..'))
OUT = os.path.join(ROOT, 'ready/2026-12-06_하남레고/v4'); os.makedirs(OUT, exist_ok=True)
R = '../../../inbox/2026-12-06_하남레고/raw/'; N = '../../../inbox/2026-12-06_하남레고/n/'
clips = [
 # 1 0~3 트리 → 입구 간판
 {'src': R+'IMG_9310.MOV', 'start': 12.5, 'dur': 1.5},
 {'src': R+'IMG_9355.MOV', 'start': 10.0, 'dur': 1.5},
 # 2 3~5.5 접수 태블릿 줌 (338번 / 239팀 148분)
 {'src': N+'p9258.jpg', 'dur': 2.5, 'zoom': 0.3, 'focus': [0.45, 0.75]},
 # 3 5.5~8 토미카 (뒷모습) → 배너 상단
 {'src': R+'IMG_9276.MOV', 'start': 0.0, 'dur': 1.25},
 {'src': R+'IMG_9283.MOV', 'start': 0.2, 'dur': 1.25, 'crop': [0.12, 0.0, 0.76, 0.76]},
 # 4 8~10.5 브릭풀 손 → 2층 전경
 {'src': R+'IMG_9305.MOV', 'start': 0.5, 'dur': 1.25, 'crop': [0.0, 0.42, 0.58, 0.58]},
 {'src': R+'IMG_9302.MOV', 'start': 4.5, 'dur': 1.25, 'crop': [0.0, 0.0, 0.85, 0.85]},
 # 5 10.5~13 트레이더스 → 폴바셋 → 유모차 낮잠
 {'src': R+'IMG_9295.MOV', 'start': 0.3, 'dur': 0.8, 'crop': [0.1, 0.0, 0.85, 0.85]},
 {'src': R+'IMG_9312.MOV', 'start': 0.0, 'dur': 0.8, 'crop': [0.2, 0.5, 0.5, 0.5]},
 {'src': R+'IMG_9311.MOV', 'start': 1.6, 'dur': 0.9},
 # 6 13~15.5 입장 알림 → 입구 태블릿 789팀 514분 줌
 {'src': N+'p9320v4.jpg', 'dur': 1.0, 'zoom': 0.08},
 {'src': N+'p9319.jpg', 'dur': 1.5, 'crop': [0.06, 0.30, 0.6, 0.6], 'zoom': 0.2, 'focus': [0.45, 0.5]},
 # 7 15.5~20 안에서: 조립 손·뒷모습 → 오너먼트 모자이크 손 → 완성 → 산타 썰매(사람 없음)
 {'src': R+'IMG_9330.MOV', 'start': 17.0, 'dur': 0.9, 'crop': [0.15, 0.4, 0.6, 0.6]},
 {'src': R+'IMG_9331.MOV', 'start': 6.5, 'dur': 0.9},
 {'src': R+'IMG_9347.MOV', 'start': 4.0, 'dur': 0.9, 'crop': [0.1, 0.2, 0.8, 0.8]},
 {'src': R+'IMG_9348.MOV', 'start': 0.3, 'dur': 0.9},
 {'src': R+'IMG_9324.MOV', 'start': 1.0, 'dur': 0.9},
 # 8 20~25 흐린 트리 + 결론 카드
 {'src': N+'sumbg.jpg', 'dur': 5.0, 'zoom': 0.06},
]
def cfg(v):
    return {
     'header': {'a': '하남 스타필드 레고 크리스마스 팩토리',
                'b': '웨이팅 5시간, 가? 말아?' if v == 'A' else '몇 시에 가야 덜 기다릴까?', 'hideBFrom': 20.0},
     'lines': [{'t0': 0, 't1': 3, 'text': '<b>11:22</b> 접수'},
               {'t0': 5.5, 't1': 8, 'text': '토미카 팝업'},
               {'t0': 8, 't1': 10.5, 'text': '2층 브릭풀'},
               {'t0': 10.5, 't1': 13, 'text': '폴바셋에서 낮잠'},
               {'t0': 13, 't1': 15.5, 'text': '<b>16:20</b> 입장'},
               {'t0': 15.5, 't1': 20, 'text': '안에서는 이렇게'}],
     'clock': [{'t0': 3, 't1': 5.5, 'html': '⏰ <i>11:22</i> · 대기 중', 'bar': 2},
               {'t0': 5.5, 't1': 8, 'html': '⏰ <i>12:00</i> · 대기 중', 'bar': 13},
               {'t0': 8, 't1': 10.5, 'html': '⏰ <i>13:50</i> · 대기 중', 'bar': 50},
               {'t0': 10.5, 't1': 13, 'html': '⏰ <i>15:26</i> · 대기 중', 'bar': 82},
               {'t0': 13, 't1': 15.5, 'html': '✅ <i>16:20</i> 입장', 'bar': 100}],
     'card': {'t0': 20.0, 'title': '그래서 가? 말아?' if v == 'A' else '그래서 언제 가?',
              'rows': [['❌', '주말 오후 접수', '대기 514분, 당일 입장 어려워요'],
                       ['⭕', '오전 일찍 접수', '기다리는 동안 토미카·2층 브릭풀'],
                       ['💡', '체험은 무료', '안에서 1시간 반 놀았어요']],
              'foot': '주말에 갈 사람한테 보내주세요'},
    }
def run(*a): subprocess.run(a, check=True)
if __name__ == '__main__':
    v = sys.argv[1]
    bgj = os.path.join(HERE, 'v4_bg.json'); json.dump({'grade': 'natural', 'clips': clips}, open(bgj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cj = os.path.join(HERE, f'v4_{v}_overlay.json'); json.dump(cfg(v), open(cj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    total = sum(c['dur'] for c in clips)
    bg = os.path.join(OUT, '_bg.mp4')
    if not os.path.exists(bg): run('python3', os.path.join(ROOT, 'studio/reel.py'), bgj, bg)
    import tempfile; od = tempfile.mkdtemp(prefix=f'v4ov_{v}_'); run('node', os.path.join(ROOT, 'studio/overlay_timeline.js'), cj, od, str(total))
    run('ffmpeg', '-v', 'error', '-y', '-i', bg, '-framerate', '30', '-i', os.path.join(od, '%04d.png'),
        '-f', 'lavfi', '-t', str(total), '-i', 'anullsrc=r=44100:cl=stereo',
        '-filter_complex', '[0:v][1:v]overlay=0:0:eof_action=repeat,format=yuv420p[v]', '-map', '[v]', '-map', '2:a',
        '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-shortest', '-movflags', '+faststart',
        os.path.join(OUT, f'{v}.mp4'))
    print('✔', os.path.join(OUT, f'{v}.mp4'), total)
