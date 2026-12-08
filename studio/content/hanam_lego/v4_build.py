#!/usr/bin/env python3
"""하남 레고 v4/v5(현재 v5: 유모차 컷 삭제, 미션 3개, 군중 블러) (고정 헤더 + 시계 칩 + 한 줄 자막 + 결론 카드) 빌드
python3 studio/content/hanam_lego/v4_build.py A|B
1) 배경 영상: v4_bg.json → reel.py (자막 없음)  2) 오버레이: overlay_timeline.js  3) 합성 → ready/.../v4/<A|B>.mp4 (무음)
"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '../../..'))
OUT = os.path.join(ROOT, 'ready/2026-12-06_하남레고/v5'); os.makedirs(OUT, exist_ok=True)
R = '../../../inbox/2026-12-06_하남레고/raw/'; N = '../../../inbox/2026-12-06_하남레고/n/'
clips = [
 # 1 0~2.6 트리 → 입구 간판 | "11:22 접수"
 {'src': R+'IMG_9310.MOV', 'start': 12.5, 'dur': 1.3},
 {'src': R+'IMG_9355.MOV', 'start': 10.0, 'dur': 1.3},
 # 2 2.6~4.4 접수 태블릿 줌 | ⏰11:22 · 예상 148분
 {'src': N+'p9258.jpg', 'dur': 1.8, 'zoom': 0.3, 'focus': [0.45, 0.75]},
 # 3 4.4~6.7 토미카 (뒷모습) → 배너 상단 | ⏰12:00
 {'src': R+'IMG_9276.MOV', 'start': 0.0, 'dur': 1.15},
 {'src': R+'IMG_9283.MOV', 'start': 0.2, 'dur': 1.15, 'crop': [0.12, 0.0, 0.76, 0.76]},
 # 4 6.7~9.0 브릭풀 손 → 2층 전경(군중 블러) | ⏰13:50
 {'src': R+'IMG_9305.MOV', 'start': 0.5, 'dur': 1.15, 'crop': [0.0, 0.42, 0.58, 0.58]},
 {'src': R+'IMG_9302.MOV', 'start': 4.5, 'dur': 1.15, 'crop': [0.0, 0.0, 0.85, 0.85], 'blur': [[0, 0.3, 1, 0.7]], 'blur_r': 8},
 # 5 9.0~11.3 트레이더스(군중 블러) | ⏰14:30
 {'src': R+'IMG_9295.MOV', 'start': 0.3, 'dur': 2.3, 'crop': [0.1, 0.0, 0.85, 0.85], 'blur': [[0, 0.3, 1, 0.7]], 'blur_r': 8},
 # 6 11.3~13.6 폴바셋 빈 의자 → 컵 (유모차 안 보이게) | ⏰15:26
 {'src': R+'IMG_9312.MOV', 'start': 0.0, 'dur': 1.2, 'crop': [0.2, 0.5, 0.5, 0.5]},
 {'src': N+'p9311cup.jpg', 'dur': 1.1, 'crop': [0.0, 0.28, 0.72, 0.72], 'zoom': 0.08},
 # 7 13.6~15.9 입장 알림 → 입구 태블릿 789팀 514분 줌 | ✅16:20
 {'src': N+'p9320v4.jpg', 'dur': 1.0, 'zoom': 0.08},
 {'src': N+'p9319.jpg', 'dur': 1.3, 'crop': [0.06, 0.30, 0.6, 0.6], 'zoom': 0.2, 'focus': [0.45, 0.5]},
 # 8 15.9~18.4 미션① 오너먼트: 브릭 통 → 모자이크 손 → 완성 | 🎯1/3
 {'src': R+'IMG_9325.MOV', 'start': 0.5, 'dur': 0.85},
 {'src': R+'IMG_9347.MOV', 'start': 4.0, 'dur': 0.85, 'crop': [0.1, 0.2, 0.8, 0.8]},
 {'src': R+'IMG_9348.MOV', 'start': 0.3, 'dur': 0.8},
 # 9 18.4~20.9 미션② 위시박스: 카드 → 메일박스 → 위시박스 벽 | 🎯2/3
 {'src': N+'v0031.mp4', 'start': 0.3, 'dur': 1.3},
 {'src': R+'IMG_9307.MOV', 'start': 0.0, 'dur': 1.2},
 # 10 20.9~23.4 자유 조립·포토존: 탑 쌓기 뒷모습 → 컨베이어 → 산타 썰매(사람 없음) | 🎯3/3
 {'src': R+'IMG_9331.MOV', 'start': 6.5, 'dur': 0.85},
 {'src': R+'IMG_9327.MOV', 'start': 3.0, 'dur': 0.85},
 {'src': R+'IMG_9324.MOV', 'start': 1.0, 'dur': 0.8},
 # 11 23.4~27.9 흐린 트리 + 결론 카드
 {'src': N+'sumbg.jpg', 'dur': 4.5, 'zoom': 0.06},
]
def cfg(v):
    ck = lambda t0, t1, h, bar: {'t0': t0, 't1': t1, 'html': h, 'bar': bar}
    return {
     'header': {'a': '하남 스타필드 레고 크리스마스 팩토리',
                'b': '웨이팅 5시간, 가? 말아?' if v == 'A' else '몇 시에 가야 덜 기다릴까?', 'hideBFrom': 23.4},
     'lines': [{'t0': 0, 't1': 2.6, 'text': '<b>11:22</b> 접수'},
               {'t0': 4.4, 't1': 6.7, 'text': '토미카 팝업'},
               {'t0': 6.7, 't1': 9.0, 'text': '2층 브릭풀'},
               {'t0': 9.0, 't1': 11.3, 'text': '트레이더스 구경'},
               {'t0': 11.3, 't1': 13.6, 'text': 'B1 폴바셋 휴식'},
               {'t0': 13.6, 't1': 15.9, 'text': '<b>16:20</b> 입장'},
               {'t0': 15.9, 't1': 18.4, 'text': '미션 ① 오너먼트 만들기'},
               {'t0': 18.4, 't1': 20.9, 'text': '미션 ② 위시박스 응모'},
               {'t0': 20.9, 't1': 23.4, 'text': '자유 조립 · 포토존'}],
     'clock': [ck(2.6, 4.4, '⏰ <i>11:22</i> · 예상 148분', 2),
               ck(4.4, 6.7, '⏰ <i>12:00</i> · 대기 중', 13),
               ck(6.7, 9.0, '⏰ <i>13:50</i> · 대기 중', 50),
               ck(9.0, 11.3, '⏰ <i>14:30</i> · 대기 중', 63),
               ck(11.3, 13.6, '⏰ <i>15:26</i> · 대기 중', 82),
               ck(13.6, 15.9, '✅ <i>16:20</i> 입장', 100),
               ck(15.9, 18.4, '🎯 <i>1/3</i>', None),
               ck(18.4, 20.9, '🎯 <i>2/3</i>', None),
               ck(20.9, 23.4, '🎯 <i>3/3</i>', None)],
     'card': {'t0': 23.4, 'title': '그래서 가? 말아?' if v == 'A' else '그래서 언제 가?',
              'rows': [['❌', '주말 오후 접수', '대기 514분, 당일 입장 어려워요'],
                       ['⭕', '오전 일찍 접수', '기다리는 동안 토미카·2층 브릭풀·폴바셋'],
                       ['💡', '체험은 무료', '안에서 1시간 반 놀았어요']],
              'foot': '주말에 갈 사람한테 보내주세요'},
    }
def run(*a): subprocess.run(a, check=True)
if __name__ == '__main__':
    v = sys.argv[1]
    bgj = os.path.join(HERE, 'v5_bg.json'); json.dump({'grade': 'natural', 'clips': clips}, open(bgj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cj = os.path.join(HERE, f'v5_{v}_overlay.json'); json.dump(cfg(v), open(cj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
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
