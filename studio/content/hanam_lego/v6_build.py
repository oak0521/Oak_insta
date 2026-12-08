#!/usr/bin/env python3
"""하남 레고 v6 빌드 (2026-12-08): 컷 수 줄이고 구간당 안정 클립 1~2개, 디자인 요소 3개(헤더·흰 정보 카드·한 줄 자막)
python3 studio/content/hanam_lego/v6_build.py A|B  → ready/2026-12-06_하남레고/v6/<A|B>.mp4 (무음)
배경은 v6_bg.json → reel.py, 오버레이는 templates/timeline6.html → overlay_timeline.js
"""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '../../..'))
OUT = os.path.join(ROOT, 'ready/2026-12-06_하남레고/v6'); os.makedirs(OUT, exist_ok=True)
R = '../../../inbox/2026-12-06_하남레고/raw/'; N = '../../../inbox/2026-12-06_하남레고/n/'
clips = [
 # 1 0~2.6 트리 틸트 | 타이틀 중앙 → 2.2~2.6 상단 이동
 {'src': R+'IMG_9310.MOV', 'start': 12.5, 'dur': 2.6},
 # 2 2.6~5.2 접수 태블릿 338번 (태블릿 위로 올려 카드와 안 겹치게) | 카드 11:22 접수
 {'src': N+'p9258v6.jpg', 'dur': 2.6, 'zoom': 0.08, 'focus': [0.5, 0.3]},
 # 3 5.2~7.8 입장 알림 | 카드 16:20 입장
 {'src': N+'p9320v6.jpg', 'dur': 2.6, 'zoom': 0.06, 'focus': [0.5, 0.3]},
 # 4 7.8~10.4 입구 태블릿 789팀 / 514분 | 카드 이때 접수하면 514분
 {'src': N+'p9319.jpg', 'dur': 2.6, 'crop': [0.15, 0.36, 0.45, 0.45], 'zoom': 0.08},
 # 5 10.4~13.2 토미카 트랙: 비행기 이동 → 트랙 위 차
 {'src': R+'IMG_9264.MOV', 'start': 0.0, 'dur': 1.6},
 {'src': R+'IMG_9272.MOV', 'start': 4.5, 'dur': 1.2, 'crop': [0.075, 0.15, 0.85, 0.85]},
 # 6 13.2~15.8 2층 브릭풀 시우 손
 {'src': R+'IMG_9305.MOV', 'start': 0.3, 'dur': 2.6, 'crop': [0.0, 0.4, 0.6, 0.6]},
 # 7 15.8~18.4 색깔 브릭 통 → 완성 모자이크(직원 목 아래만)
 {'src': R+'IMG_9325.MOV', 'start': 0.3, 'dur': 1.3},
 {'src': R+'IMG_9348.MOV', 'start': 0.3, 'dur': 1.3},
 # 8 18.4~20.6 조립 뒷모습 → 브릭 컨베이어
 {'src': R+'IMG_9331.MOV', 'start': 6.0, 'dur': 1.2},
 {'src': R+'IMG_9327.MOV', 'start': 3.0, 'dur': 1.0},
 # 9 20.6~25 흐린 트리 + 결론 카드
 {'src': N+'sumbg.jpg', 'dur': 4.4, 'zoom': 0.05},
]
def cfg(v):
    return {
     'title': {'a': '하남 스타필드 레고 크리스마스 팩토리',
               'b': '웨이팅 5시간, 가? 말아?' if v == 'A' else '몇 시에 가야 덜 기다릴까?', 'moveAt': 2.2},
     'status': [{'t0': 2.6, 't1': 5.2, 'text': '<b>11:22</b> 접수 → ?'},
                {'t0': 5.2, 't1': 20.6, 'text': '<b>11:22</b> 접수 → <b>16:20</b> 입장'}],
     'cards': [{'t0': 2.6, 't1': 5.2, 'big': '<b>11:22</b> 접수', 'small': '예상 대기 148분'},
               {'t0': 5.2, 't1': 7.8, 'big': '<b>16:20</b> 입장', 'small': '실제 대기 4시간 58분'},
               {'t0': 7.8, 't1': 10.4, 'big': '이때 접수하면 <b>514분</b>', 'small': '8시간 반 대기'}],
     'lines': [{'t0': 10.4, 't1': 13.2, 'text': '기다리는 동안<br>① 토미카 팝업'},
               {'t0': 13.2, 't1': 15.8, 'text': '② 2층 브릭풀'},
               {'t0': 15.8, 't1': 18.4, 'text': '입장하면<br>① 오너먼트 만들기'},
               {'t0': 18.4, 't1': 20.6, 'text': '② 자유 조립'}],
     'end': {'t0': 20.6, 'title': '그래서 가? 말아?' if v == 'A' else '그래서 언제 가?',
             'rows': [['❌', '주말 오후 접수', '대기 514분, 당일 입장 어려워요'],
                      ['⭕', '오전 일찍 접수', '기다리는 동안 토미카·2층 브릭풀'],
                      ['💡', '체험 무료', '안에서 1시간 반 놀았어요'],
                      ['☕', '스타필드 나만 아는 여유 카페', '캡션에 적어뒀어요']],
             'foot': '주말에 갈 사람한테 보내주세요'},
    }
def run(*a, env=None): subprocess.run(a, check=True, env=env)
if __name__ == '__main__':
    v = sys.argv[1]
    bgj = os.path.join(HERE, 'v6_bg.json'); json.dump({'grade': 'natural', 'clips': clips}, open(bgj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    cj = os.path.join(HERE, f'v6_{v}_overlay.json'); json.dump(cfg(v), open(cj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    total = round(sum(c['dur'] for c in clips), 3)
    bg = os.path.join(OUT, '_bg.mp4')
    if not os.path.exists(bg): run('python3', os.path.join(ROOT, 'studio/reel.py'), bgj, bg)
    od = tempfile.mkdtemp(prefix=f'v6ov_{v}_')
    run('node', os.path.join(ROOT, 'studio/overlay_timeline.js'), cj, od, str(total), env={**os.environ, 'TIMELINE_TPL': 'timeline6.html'})
    run('ffmpeg', '-v', 'error', '-y', '-i', bg, '-framerate', '30', '-i', os.path.join(od, '%04d.png'),
        '-f', 'lavfi', '-t', str(total), '-i', 'anullsrc=r=44100:cl=stereo',
        '-filter_complex', '[0:v][1:v]overlay=0:0:eof_action=repeat,format=yuv420p[v]', '-map', '[v]', '-map', '2:a',
        '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-shortest', '-movflags', '+faststart',
        os.path.join(OUT, f'{v}.mp4'))
    print('✔', os.path.join(OUT, f'{v}.mp4'), total)
