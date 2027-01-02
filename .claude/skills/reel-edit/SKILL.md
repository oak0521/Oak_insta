---
name: reel-edit
description: 릴스 편집 마감 - 레퍼런스 편집 뜯어보기, 표정 줌인, 화면 전환, 효과음, 모션그래픽, 색감 통일. 릴스를 기획하거나 제작·수정할 때마다 사용. "효과음 넣어줘", "줌인", "전환", "이 영상처럼 편집해줘", "레퍼런스 카피"라고 할 때도 사용.
---

# reel-edit

출처: 사용자 지정 레퍼런스 @hypeupstudio.kr "영상편집 플러그인 10가지"(2027-01-02). 외부 플러그인은 설치하지 않고 같은 기능을 `studio/` 도구로 만들었다.

| 릴스에서 소개한 것 | 우리 방식 |
|---|---|
| yt-dlp, Reverse Engineer | Apify `instagram-reel-scraper`로 영상 받기 → `python3 studio/refscan.py <영상> <폴더> [소리파일]` |
| Add Zooms | reel.json 컷에 `"zoomin": {"to":1.2,"focus":[x,y],"at":0.3,"dur":0.4}` |
| GL Transitions | 컷에 `"trans": {"type":"smoothleft","dur":0.25}` (앞 컷과 겹침. 전체 길이는 그대로) |
| Suggest Sound Effects | 컷에 `"sfx": [{"s":"splash","t":0.1}]` 또는 `python3 studio/sfx.py <in> <cues.json> <out>` |
| Remotion | `studio/mapreel.js`(지도), `textfx.js`(자막), `motion.js`. 새 그래픽은 HTML 템플릿을 추가 |
| Color Grade AI | reel.json `grade` 프리셋, 컷별 `grade`로 튀는 컷만 맞추기 |
| B-roll Finder | 자막 내용과 이어지는 컷을 사용자 앨범에서 찾기 (`studio/plan/2026-12-24_앨범재고.md`). 남의 영상 금지 |
| Video Use, Audacity | 말하는 영상이 생기면 사용: `silencedetect`로 무음 구간 자르기, `afftdn`으로 잡음 줄이기 |

## 순서
1. **레퍼런스 뜯어보기**: 벤치마크 1~2위 영상을 refscan으로 돌려 컷 길이(중간값), 첫 3초 컷 수, 컷이 소리에 맞는 비율을 기획안에 적는다. `sheet.jpg`로 자막 위치·크기·색을 확인
   - `cuts_on_sound`는 `cuts_on_sound_by_chance`보다 확실히 높을 때만 "박자에 맞췄다"고 본다
   - 비슷한 화면끼리 이어진 컷은 놓칠 수 있다(지도 릴스 18컷 중 17컷 검출, 오검출 0)
2. **가져올 것**: 컷 리듬, 구성 순서, 자막 위치, 줌·전환·효과음이 들어간 순간. **가져오지 않을 것**: 문구 그대로, 영상·사진, 캐릭터·로고
3. **기획안에 편집 칸 추가**: 컷마다 줌 / 전환 / 효과음을 미리 적어 승인받는다
4. 제작 → 검수(아래)

## 쓰는 양 (많으면 촌스럽다는 기존 피드백)
- 줌인: 릴스당 1~3번. 시우 표정이 터지는 순간이나 핵심 시설. 원본이 4K·3K일 때만 1.2배 이상
- 화면 전환: 릴스당 최대 2번. 장소나 분위기가 바뀔 때만, 나머지는 바로 자르기
- 효과음: **화면에 실제로 있는 것**(물, 오리, 기차)이나 글자·지도가 뜨는 순간. 같은 소리 반복은 작게(0.25 안팎)
- **소리는 한 번에 하나만** (2027-01-02 사용자 "두개가 겹치는 느낌이 이상해"): 겹치면 `sfx.py`가 멈춘다. 반복되는 이동음 `pin`(톡)은 싫다고 함, 마무리 종소리 `ding`은 좋다고 함
- 느린 화면 금지, 둥근 박스 금지 등 CLAUDE.md 규칙이 우선

## 효과음 파일
- 목록·기본 음량: `studio/sfx/library.json`. wav는 git 제외라 새 컨테이너에는 없다
- 없으면 `vidiq_sound_effect_search`(무료, `includeAudioUrls: true`)로 library.json의 id를 찾아 `curl -sL`로 `studio/sfx/wav/<이름>.wav`에 저장 (`-L` 없으면 빈 파일)
- `reel.py`는 무음본과 `_효과음.mp4`를 함께 만든다

## 검수·전달
- 줌 컷은 눈을 떴는지, 블러 타원이 줌을 따라가는지 확대 확인 (블러는 줌 전에 적용)
- 소리: 최대 음량 -6dB 안팎, 길이가 영상과 같은지. 직접 들을 수 없으니 사용자에게 들어봐 달라고 한다
- 업로드 안내: 앱에서 음악을 넣은 뒤 **원본 오디오 음량을 켜 둬야** 효과음이 들린다. 음악은 그보다 작게
