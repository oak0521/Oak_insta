# studio — 카드뉴스 자동 생성기

JSON 한 개 → 인스타 캐러셀 PNG(1080×1350) + 캡션 txt.

```bash
node studio/render.js studio/content/sample_place.json      # → studio/out/sample_place/01.png ...
node studio/render.js studio/content/sample_weekend.json studio/out/이번주말
```
필요한 것: Node + Playwright (`npm i playwright && npx playwright install chromium`).

## 슬라이드 타입
| type | 용도 | 필드 |
|---|---|---|
| `cover` | 1장 표지 | `image` `chips[]` `title` `sub` |
| `shot` | 사진 + 말풍선 | `image` `label` `text` |
| `check` | 워킹맘 체크카드 | `place` `region` `address` `rows[[키,값]]` `oneLine` |
| `item` | 주말 갈 곳 리스트 1개 | `no` `image` `tags[]` `name` `info[[키,값]]` `tip` |
| `review` | 마케터 솔직 체크 (광고 문구 vs 실제 + 아쉬운 점) | `product` `sponsored` `pairs[[광고,실제]]` `con` |
| `cta` | 댓글 키워드 유도 | `keyword` `small` `desc` |

- 텍스트 안 `**강조**` → 형광펜, `\n` → 줄바꿈
- `image`는 JSON 파일 기준 상대경로(예: `../photos/0612_01.jpg`) 또는 URL. 비우면 '사진 자리' 플레이스홀더
- 칩 첫 번째는 탠저린, '무료'가 들어간 칩은 민트로 자동 색칠
- 최상위 `caption`을 넣으면 `caption.txt`도 같이 저장

## 브랜드 바꾸기
`templates/carousel.html`의 `:root` 색상 5개, JSON의 `brand` 값.

## 폰트
Pretendard (SIL Open Font License 1.1). `fonts/`의 `.otf`는 릴스 텍스트 오버레이(ffmpeg)용.

## 다음 단계
JSON을 사람이 쓰지 않도록 Claude가 [사진 + 음성메모 + 장소 정보] → 이 JSON을 생성하게 연결 (PLAN.md 4-2 ⑤).
