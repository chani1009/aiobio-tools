---
name: linkdens-cardnews-words
description: LINK DENS 치과 카드뉴스를 .docx 기획서 1개에서 자동 생성합니다. 같은 docx로부터 한국 정서의 KR 시리즈와 미국 정서의 EN 시리즈를 각각 고유한 레이아웃·컬러·이미지로 만들어 1080x1080 PNG로 docx와 같은 폴더의 `output/kr/`, `output/en/`에 저장합니다. 사용자가 ".docx로 카드뉴스 만들어줘", "/linkdens-cardnews-words", "이 기획서로 인포그래픽", "이 워드로 LINK DENS 카드 만들어줘" 등을 언급하거나 치과 관련 .docx 파일 경로와 함께 시각 콘텐츠 생성을 요청할 때 사용하세요.
---

# LINK DENS 카드뉴스 생성

## 역할
사용자가 제공한 `.docx` 1개를 받아 **두 개의 독립된 카드뉴스 시리즈**(KR / EN)를 생성한다. 두 시리즈는 같은 정보를 다루지만 **시각적으로 다른 작품**이어야 한다.

## 입력
- `.docx` 파일 1개 (보통 `Desktop/인포그래픽/<주제>/<주제>.docx`)
- 사용자가 경로를 안 주면 가장 최근에 만든 docx를 추정해서 사용자에게 확인.

## 출력
같은 폴더에 `output/` 생성:
```
<docx 폴더>/output/
├── kr/
│   ├── 01-cover.png
│   ├── 02-<핵심키워드>.png
│   └── ...
└── en/
    ├── 01-cover.png
    └── ...
```
- 모든 PNG: **정확히 1080x1080**
- 카드 수: 콘텐츠 분량과 깊이에 따라 자율 결정 (보통 4~10장)
- 각 시리즈는 **표지(cover) → 본문(body) → 강조(emphasis) → 마무리(closing)** 구조의 자율 변형

## 자산

> **`{{PLUGIN_ROOT}}` placeholder**: plugin 루트 디렉토리의 절대 경로. `scripts/render.py`가 카드 렌더 시점에 본인 환경의 실제 경로로 자동 치환합니다. 카드 HTML 작성 시 자산 path는 `{{PLUGIN_ROOT}}/assets/...` 형태로 그대로 적습니다.

자산 폴더:
```
{{PLUGIN_ROOT}}/assets/dental-svg/
```
56개 dental SVG/PNG (치아·교정·임플란트·크라운·도구·인물·심볼). 두 가지 용도로 활용:

### 용도 1 — 본문 아이콘으로 직접 임베드 ⭐
본문 카드 안 작은 아이콘은 이 자산을 **직접 임베드해서 사용**한다 (즉흥 SVG path 그리기 금지).

전체 카탈로그·매핑·사용법: `references/assets-catalog.md`

### 용도 2 — Cover hero 생성 시 스타일 레퍼런스
표지·강조 카드의 **큰 일러스트는 자산을 그대로 박지 않고** codex 생성 시 스타일 참고 입력으로만 사용. 자세히는 `references/image-gen.md`.

---

## 본문 아이콘 3-tier 시스템

본문 카드 안 작은 아이콘은 다음 우선순위로 선택. **dental 컨셉은 인라인 SVG path로 다루지 않는다 — 자산 또는 codex PNG만**.

| Tier | 컨셉 | 출처 |
|---|---|---|
| 1 | 일반 컨셉 (시계·체크·화살표·라벨·검색·경고 등) | Lucide Icons (path 카피 OK) |
| 2a | dental 컨셉 — 자산에 있음 (치아·임플란트·크라운·칫솔·잇몸 출혈·로고 등) | **사용자 제공 자산 56개** ⭐ — `references/assets-catalog.md` |
| 2b | dental 컨셉 — 자산에 없음 (혀·세균·치약·편도·기도 등) | **codex로 작은 line-art PNG 생성** — `references/icons.md` "codex 본문 아이콘 생성" |
| 2c | codex 실패 또는 컨셉 너무 복잡 | 아이콘 빼기 — 큰 번호·컬러 박스로 시각 위계 |

상세 가이드: `references/icons.md`

---

## 핵심 원칙 (5개)

1. **두 시리즈는 다른 작품이다.** 단순 번역이 아니라 정서·레이아웃·컬러·이미지가 모두 다르다. → `references/kr-vs-en.md`
2. **모든 이미지는 매번 새로 생성한다.** gpt-image-2 + 자산 레퍼런스. → `references/image-gen.md`
3. **AI 자율 변주.** 같은 시리즈 안에서 카드마다 레이아웃·컬러 비중·이미지 처리·타이포 스케일이 의도적으로 다르다. → `references/variation.md`
4. **컬러·타이포는 시리즈 시작 시 결정한다.** 시리즈마다 새로 정함. → `references/design-principles.md`
5. **사람이 읽을 카드뉴스다.** 가독성·정보 위계 우선. 디자인 변주가 정보를 가리면 안 된다.

---

## 워크플로우

### Step 0 — 시작 전: 참고 문서 읽기
처음 호출 시 다음 6개를 모두 읽는다 (한 번에 같이):
- `references/kr-vs-en.md`
- `references/variation.md`
- `references/design-principles.md`
- `references/image-gen.md`
- `references/icons.md`
- `references/assets-catalog.md`

### Step 1 — 기획서 파싱
```bash
python3 "/Users/yunhyejin/.claude/plugins/linkdens-cardnews/skills/linkdens-cardnews-words/scripts/docx_read.py" "<docx 경로>"
```
JSON으로 본문 구조가 출력된다. 이걸로:
- 카드뉴스 주제 한 줄로 정리
- 핵심 메시지 3~6개 추출
- 위험·주의 항목과 일상·관리 항목 분리
- KR/EN 두 시리즈에 어울리는 톤 미리 그림

**파일/폴더명 처리**: docx 폴더가 `24_칫솔에서…`처럼 앞에 일련번호가 붙어 있어도, **그 번호는 사용자 파일 관리용 인덱스일 뿐**이다. 카드 어디에도 표시하지 않는다 ("No. 24", "Issue 24", "24편", "№ 24" 모두 X). 주제만 추출해서 사용한다.

### Step 2 — 두 시리즈 컨셉 결정 (각각 별도)
시리즈 시작 시 **각 시리즈마다** 정한다:

1. **직전 KR/EN 시리즈 컬러 카테고리 명시** ⭐ (Critical)
   - `references/kr-vs-en.md`의 KR/EN 5가지 카테고리(K1~K5, E1~E5) 중 직전 시리즈가 어느 카테고리였는지 적는다 (예: "직전 KR=K2, EN=E1")
   - 새 시리즈는 **다른 카테고리 선택**. 같은 카테고리 연속 2회 이상 금지
   - EN이 매번 다크(E1)로 수렴하지 않도록 라이트(E2/E5)·비비드(E3)·페일(E4) 의식적으로 섞기
2. 카드 수 (분량에 맞춰)
3. 카드 슬롯 구성 (cover, body 1~N, emphasis, closing)
4. 메인 / 보조 / 강조 컬러 (3색) — 선택한 카테고리에서 hex 값은 미세 조정해 정확 일치 회피
5. 시각 톤 한 줄 ("KR: 둥근 일러스트, 파스텔, 손그림" / "EN: 평면 기하, 진한 네이비+코랄")
6. 스타일 보드 (gpt-image-2 호출에 매번 첨부할 레퍼런스 자산 1~3개)
7. **cover hero 스타일 변주** — 직전 시리즈와 명백히 다른 일러스트 톤·레이아웃 선택 (`references/kr-vs-en.md`의 "KR 안에서도 시리즈마다 스타일을 다양화" 표 참고)
   - 직전 시리즈 cover의 (a) 일러스트 형태(캐릭터/사물/추상/도식) (b) 외곽선·질감(손그림/평면/수채/라인 아트/콜라주) (c) 레이아웃(좌우 분할/풀블리드/중앙 타이포/카드 안 hero) 세 축 중 **최소 2개를 다르게** 가져간다

이 컨셉(특히 카테고리 선택과 직전 회피)을 사용자에게 한 번 보여주고 진행한다 (간단히, 표나 짧은 목록으로).

### Step 3 — 카드 생성 루프 (시리즈별)
한 시리즈를 다 만들고 다음 시리즈로 넘어간다. 각 카드마다:

1. **카드 메시지 결정** — 이 카드가 전달할 한 가지 메시지
2. **변주 결정** — 직전 카드와 어떤 축에서 다르게 갈지 (`variation.md`의 4축)
3. **아이콘 컨셉 결정** (아이콘 슬롯이 있는 카드만)
   - 카드 메시지의 핵심 명사 추출 (사물·부위·도구) — 카테고리(연령·단계·번호)가 아니라
   - 출처 결정 순서: 일반 컨셉이면 **Lucide** (Tier 1) → dental 컨셉이면 **assets-catalog.md** (Tier 2a) → 자산에 없으면 **codex로 작은 line-art PNG 생성** (Tier 2b) → codex 실패하거나 컨셉 너무 복잡하면 **아이콘 빼기** (Tier 2c)
   - **dental 컨셉을 인라인 SVG path로 다루지 않는다** — 모델이 새로 그리든 외부 라이브러리 path를 카피해 인라인 임베드하든 모두 금지. dental 컨셉은 항상 외부 파일(자산 또는 codex 생성 PNG)로
   - **추상 메시지(다수·시간·경고·안심 등)도 Lucide 우선** — stat 자리에 정확한 % 데이터가 없을 때 빈 텍스트만 두지 말고 `users`/`clock`/`alert-triangle`/`shield`/`check` 등으로 시각화. 가짜 숫자 만들기 금지. 자세히는 icons.md "Stat 자리에 정확한 데이터가 없을 때"
   - 1초 인식 테스트 통과 확인. 추상 도형으로 컨셉을 "암시"하지 말 것
   - 자세히는 `references/icons.md`의 "메시지 매핑" + 3-tier 참고
4. **이미지 필요 시 생성** — gpt-image-2 호출 (`image-gen.md`)
5. **HTML+CSS 작성** — 카드 한 장용. 임시 폴더에 저장:
   ```
   /tmp/linkdens-cardnews/<시리즈>/<NN>-<slug>.html
   ```
6. **렌더링**:
   ```bash
   python3 "/Users/yunhyejin/.claude/plugins/linkdens-cardnews/skills/linkdens-cardnews-words/scripts/render.py" \
     --html "<HTML 경로>" \
     --out "<docx 폴더>/output/<lang>/NN-<slug>.png"
   ```

### Step 4 — 시리즈 검수
한 시리즈를 다 만든 후, 카드들을 한 번에 펼쳐놓고 본다:
- 같은 레이아웃 골격이 3번 이상이면 → 한 장 다시 그리기
- 컬러 비중이 매번 비슷하면 → 비중 뒤집은 카드 추가/교체
- 이미지 처리가 한 종류로 몰렸으면 → 다른 종류로 한두 장 교체
- **본문 아이콘 컨셉 검수**:
  * 각 카드 아이콘이 카드 메시지(주제)의 핵심 명사를 그렸는가? (카테고리·연령·번호가 아니라)
  * 카드 텍스트 가리고 아이콘만 보고 1초 안에 컨셉 추측 가능한가?
  * 한 시리즈 안 같은 슬롯의 아이콘들이 같은 메시지 카테고리(예: 칫솔 4종 vs 치아 4종)인가?
  * 본문에 인라인 SVG dental path가 있다면 → 자산(Tier 2a) 또는 codex 생성 PNG(Tier 2b)로 교체. 절대 인라인 path 유지하지 말 것

### Step 5 — 두 시리즈 비교 검수
KR과 EN을 나란히 보고:
- 정서·컬러·레이아웃이 명백히 다른지
- 같은 시각 인상을 주면 둘 중 하나를 다시 그린다

### Step 6 — 최종 보고
사용자에게 결과 한 줄 요약:
- KR: N장, 메인 컬러, 핵심 컨셉
- EN: M장, 메인 컬러, 핵심 컨셉
- 출력 경로

---

## 폰트
- KR: **Pretendard** — 웹폰트 CDN: `https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css`
- EN: **Inter** — Google Fonts: `https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap`

HTML `<head>`에 항상 두 폰트 중 해당 언어 것을 로드한다. 렌더 스크립트가 `networkidle`까지 기다리므로 폰트 로딩 보장.

## HTML 템플릿 골격
모든 카드는 1080x1080 정사각 단일 컨테이너.

KR 카드 (어절 보호 필수):
```html
<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css">
<style>
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
  html,body{width:1080px;height:1080px;overflow:hidden}
  body{font-family:'Pretendard',-apple-system,sans-serif;
       word-break:keep-all;             /* 한국어 어절 보호 — 단어 중간 wrap 금지 */
       overflow-wrap:break-word;        /* 너무 긴 문자열 비상 처리 */
       /* card-specific styles below */}
</style>
</head>
<body>
  <!-- card content -->
</body>
</html>
```

EN 카드 (영문은 단어 단위 wrap이 정상이므로 `word-break: normal` 기본값 유지):
```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap">
<style>
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
  html,body{width:1080px;height:1080px;overflow:hidden}
  body{font-family:'Inter',-apple-system,sans-serif;
       /* word-break는 normal(기본값) 유지 */
       /* card-specific styles below */}
</style>
</head>
<body>
  <!-- card content -->
</body>
</html>
```

## 안전 영역
- 좌우 상하 60px 여백 권장 (콘텐츠 영역 960x960)
- 인스타그램 잘림 대비: 핵심 메시지는 중앙 800x800 안에
- 풀 블리드(엣지까지 컬러/이미지 채움)는 강조 카드에서 의도적으로 사용
- **수직 분배**: 헤더/본문/푸터 3-section 카드는 본문이 잔여 공간 중앙에 오도록 배치한다. 자세한 패턴은 `references/design-principles.md`의 "수직(상·하) 무게 균형" 참고
- **Cover 좌·우 분할 헤드↔hero 겹침 방지**: 좌·우 분할 cover에서 좌측 텍스트와 우측 hero 박스가 시각적으로 겹치지 않도록 좌측 자식 `min-width: 0` + h1 폰트 사이즈 사전 계산 + column-gap ≥ 60px. 자세한 식·표준 사이즈는 `references/design-principles.md`의 "Cover 좌·우 분할 변형 — 헤드↔hero 겹침 방지" 참고
- **절대 위치 그래픽 ↔ 텍스트 충돌 방지**: stripe·block 같은 `position: absolute` 그래픽은 텍스트 영역과 분리된 좌표(상·하단 띠 또는 카드 가장자리)에만 배치. 텍스트 위에 컬러 배경이 필요하면 절대 위치 대신 flex/grid + `background-color`. 헤드라인 line-height ≥ 1.0 (음수 간격 금지). 자세히는 `references/design-principles.md`의 "절대 위치 그래픽 ↔ 텍스트 충돌 방지"
- **흰 배경 카드 안 박스 분리**: body가 화이트(또는 거의 화이트)인 시리즈에서 컨텐츠 카드도 화이트면 시각 분리 안 됨. 카드 background를 페일 톤(`#F8F4ED` 등)으로 바꾸거나, `box-shadow`로 떠 있는 효과 또는 진한 border, 또는 body 배경을 살짝 톤 다운. 4-grid는 다크/화이트/컬러 시그재그 변주도 가능. 자세히는 `references/design-principles.md`의 "흰 배경 카드 안 박스 분리"

## 로고
LINK DENS 로고를 카드에 표기할 때는 **반드시 SVG 로고 파일을 사용**한다 (텍스트 "LINK DENS"를 직접 타이핑하지 않는다).

### 파일 경로
```
{{PLUGIN_ROOT}}/assets/logo/LINK DENS_color 1.svg
```
원본은 400×52, 비율 약 **7.7 : 1** (가로 : 세로). raster를 품고 있는 SVG라 CSS `filter`로 색상 변환이 가능하다.

### 색상 룰 (배경에 맞춰 자동 선택)
- **밝은 배경**(크림·화이트·파스텔 등) → **검정** 로고
  ```css
  filter: brightness(0);
  ```
- **어두운 배경**(네이비·딥그린·다크 등) → **흰색** 로고
  ```css
  filter: brightness(0) invert(1);
  ```
- 컬러 풀블리드 배경(코랄·살구 등 채도 강한 색)에서는 가독성이 더 좋은 쪽(보통 검정) 선택

### 크기 (배치 영역에 맞춰 조정)
높이를 기준으로 잡고 가로는 자동(`width: auto`)으로 둔다. 비율은 7.7:1.

| 배치 위치 | 높이 권장 | 가로 (자동) |
|---|---|---|
| 표지 메인 브랜드 | 36~44px | ~277~340px |
| 일반 카드 푸터 | 24~32px | ~185~247px |
| 작은 코너 캡션 | 18~22px | ~138~170px |
| 마무리 카드 큰 사인 | 50~64px | ~385~493px |

콘텐츠 폭이 좁으면 `max-width:`로 영역 안에 맞추고 `height: auto`로 비율 유지.

### HTML 사용 패턴
```html
<!-- 밝은 배경 (검정 로고) -->
<img src="file://{{PLUGIN_ROOT}}/assets/logo/LINK DENS_color 1.svg"
     alt="LINK DENS"
     style="height:28px;width:auto;display:block;filter:brightness(0);">

<!-- 어두운 배경 (흰색 로고) -->
<img src="file://{{PLUGIN_ROOT}}/assets/logo/LINK DENS_color 1.svg"
     alt="LINK DENS"
     style="height:32px;width:auto;display:block;filter:brightness(0) invert(1);">
```

파일 경로의 한글·공백은 그대로 적어도 headless Chromium이 처리한다. URL 인코딩(`%20`) 안 해도 무방.

### 절대 금지
- 텍스트 "LINK DENS"를 그냥 타이핑해서 카드에 넣기 (로고 SVG 파일을 써야 함)
- 로고에 그라디언트·셰도우·테두리·회전·블러 같은 후처리 효과 추가
- 비율을 강제로 변경하는 `width × height` 동시 지정 (한쪽만 잡고 다른 쪽은 `auto`)
- 컬러 로고(원본 색감) 그대로 카드에 넣기 — 항상 검정 또는 흰색으로 변환

## 카피 룰 — 브랜드 멘션 금지 (Critical)

본문·헤드라인·CTA 카피에 **"LINK DENS" / "링크덴스"** 같은 자기 브랜드명을 행동 호출 동사와 함께 넣지 않는다. 의료·치과 콘텐츠는 광고가 아닌 **정보로 읽혀야** 한다.

**금지 (광고성 멘트)**:
- "LINK DENS로 바로 연락 주세요"
- "Reach LINK DENS within 24 hours"
- "링크덴스를 찾아주세요"
- "LINK DENS와 함께 건강한 치아를"
- "We at LINK DENS recommend..."
- "지금 바로 LINK DENS로!"

**권장 (전문의 안내 톤)**:
- "치과 전문의에게 바로 문의하세요"
- "가까운 치과를 방문해 재부착받으세요"
- "See your dentist within 24 hours"
- "Visit a dental professional as soon as possible"
- "Consult a dentist about..."

푸터의 LINK DENS **로고**(SVG 이미지)는 브랜드 정체성 표시이므로 그대로 둔다 — 이건 본문 카피가 아니다. 본문 텍스트에 브랜드명을 호출 동사와 함께 쓰지 않을 뿐.

이유: (1) 의료 광고로 비치지 않게 (2) 환자에게 객관적 정보로 신뢰 (3) 카드뉴스가 다양한 채널에 공유되어도 광고 인상 없이 읽혀야 함.

## 실패·예외
- gpt-image-2 호출 실패 → 1회 재시도 → 그래도 실패하면 자산을 그대로 사용하고 사용자에게 보고
- docx 파싱 실패 → 사용자에게 docx 구조 확인 요청
- 폰트 로딩 실패 → fallback 시스템 폰트 (`-apple-system`, `sans-serif`)
- 사용자가 docx 경로 미제공 → 추정 후 확인 요청, 임의 진행 금지

## 절대 하지 말 것
- 자산 SVG/PNG를 **cover hero 큰 일러스트 영역**에 그대로 박기 (cover만 해당 — 본문 작은 아이콘은 자산 직접 임베드 OK, `references/assets-catalog.md` 참고)
- KR과 EN을 같은 디자인으로 만들기 (텍스트만 번역)
- 카드 사이 시각 변주 없이 일렬로 만들기
- 1080x1080이 아닌 다른 치수로 출력
- 사용자 확인 없이 다른 폴더에 저장
- 한 단어·어절을 중간에서 끊는 줄바꿈 만들기 (예: "번식 / 하는", "Toot / hbrush") — `references/design-principles.md`의 "의미 단위 줄바꿈" 참고
- **docx 폴더명·파일명의 일련번호를 카드에 표시하기** (예: 폴더가 `24_칫솔에서…`라고 해서 "No. 24", "Issue 24", "24편", "№ 24" 등을 카드에 넣지 않는다 — 이 번호는 사용자 파일 관리용 인덱스일 뿐 콘텐츠가 아니다)
- **dental 컨셉을 인라인 SVG path로 다루기** ⭐⭐ — 모델이 새로 그리든, 외부 라이브러리 path를 카피해 인라인 임베드하든 모두 금지. dental 컨셉(치아·혀·잇몸·세균·칫솔·치약·편도·기도 등)은 **자산 56개 또는 codex 생성 PNG**로만 처리. 자세한 룰·codex 호출 명령은 `references/icons.md` 참고
- **3-section 카드에서 본문을 위쪽에 쏠리게 두기** — `body`에 `padding`만 주고 `justify-content`/`grid-template-rows`로 수직 분배 정책을 정하지 않으면 본문이 헤더 바로 아래에 붙고 푸터 위쪽에 큰 빈 공간이 생긴다. `references/design-principles.md`의 "수직(상·하) 무게 균형" 패턴을 따를 것
- **카드 메시지와 무관한 카테고리를 본문 아이콘으로 사용** — 예: 카드가 "연령별 칫솔 선택"을 다루는데 아이콘은 "아기·어린이·학생·사람"으로 통일. 사람 카테고리는 메시지 핵심 명사가 "사람"일 때만 사용. 그 외엔 메시지의 핵심 명사(칫솔·치아·모 등)를 그린다. `references/icons.md`의 "메시지 매핑" 참고
- **본문·CTA에 "LINK DENS" / "링크덴스"를 호출 동사와 함께 넣기** ⭐ — "~로 연락 주세요", "~를 찾아주세요", "Reach LINK DENS", "LINK DENS와 함께" 같은 광고성 멘트 금지. "치과 전문의에게 문의하세요", "See your dentist" 같은 **일반·중립 톤**으로. 푸터의 로고 SVG는 브랜드 표시이므로 OK. 자세히는 "## 카피 룰" 섹션 참고
