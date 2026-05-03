# 아이콘 사용 원칙 — 3-tier 시스템

본문 카드 안 작은 아이콘(섹션 마커, 카드 안 시각 보조)은 **반드시 한눈에 컨셉이 인식**되어야 한다. 모델이 dental SVG path를 직접 그리거나 카피하는 행위는 금지 — 라이브러리 path 카피로도 인식 실패가 자주 발생했기에, dental 컨셉은 **자산 또는 codex 생성 PNG**로만 처리한다.

## 아이콘 출처 우선순위 (3-tier)

| Tier | 컨셉 종류 | 출처 |
|---|---|---|
| **1** | 일반 컨셉 (시계·체크·화살표·라벨·경고·검색 등) | Lucide Icons (https://lucide.dev) |
| **2** | dental 컨셉 (치아·교정·임플란트·크라운·칫솔·혀·세균·잇몸 등) | (a) **사용자 제공 자산 56개** ⭐ — `references/assets-catalog.md`<br>(b) 자산에 없으면 **codex로 작은 PNG 생성** (이 파일 "codex 본문 아이콘 생성" 섹션) |
| **3** | hero/feature 큰 일러스트 (cover, emphasis 카드 메인 비주얼) | codex로 일러스트 생성 (`references/image-gen.md`) |

매 카드의 본문 아이콘 선정 절차:
1. **assets-catalog.md 먼저 검색** — 적합한 자산이 있으면 그대로 임베드 (자산 = Tier 2a)
2. 없으면 일반 컨셉인지 확인 → Lucide (Tier 1)
3. dental 컨셉이고 자산에도 Lucide에도 없으면 → **codex로 PNG 생성** (Tier 2b, 이 파일 아래 가이드)
4. codex 실패 또는 컨셉이 너무 복잡(편도·연구개·기도 단면 등 깊은 해부학)이면 → **아이콘 빼기** (큰 번호·컬러 박스로 시각 위계, "폴백 체인" 섹션 참고)

⛔ **금지**:
- 모델이 인라인 SVG path로 dental 컨셉을 직접 그리기
- 외부 라이브러리 path를 dental 컨셉용으로 카피해 인라인 임베드 (= dental-icons.md 류)
- 24×24 추상 도형 조합으로 의료 컨셉 "암시"

→ dental 컨셉은 항상 **외부 자산 파일(자산 56개) 또는 외부 PNG 파일(codex 생성)** 로만 처리.

---

## 메시지 매핑 — 아이콘이 무엇을 그릴지 (Critical)

본문 아이콘은 **카드 메시지의 핵심 명사**(시각화 가능한 사물·부위·도구)를 그린다. 카드 카테고리(연령대·단계·순서·번호)는 **텍스트 라벨**로 처리하고 아이콘에 또 표현하지 않는다.

### 결정 절차
1. 카드 메시지에서 시각화할 핵심 명사 추출
   - 예: "유치가 막 나기 시작 · 아주 작은 헤드, 매우 부드러운 모, 보호자가 쥐기 좋은 손잡이"
   - 핵심 명사: **칫솔 헤드**, **모(brush bristle)**, **손잡이** → 아이콘 컨셉 = "유아용 칫솔"
2. 그 컨셉을 Tier 1~2 우선순위로 검색해 가져온다
3. **dental 컨셉이면 인라인 SVG로 다루지 않는다** — 자산(Tier 2a) 또는 codex 생성 PNG(Tier 2b) 또는 아이콘 빼기(Tier 2c) 중 1개로만 처리. 모델이 새로 path를 그리든 외부 라이브러리에서 path를 카피해 임베드하든 모두 금지. 단순해 보이는 칫솔·치아·모 모양도 인식 실패 빈도 매우 높음.
4. **추상 메시지라도 dental이 아닌 일반·인간 카테고리면 Tier 1 (Lucide) 우선** ⭐ — "혼자 아님/다수의 사람"은 `users`/`users-2`, "시간 흐름"은 `clock`, "경고·신호"는 `alert-triangle`, "체크/확인"은 `check`, "보호"는 `shield`. stat 자리에 정확한 % 데이터가 없을 때 가짜 숫자 만들지 말고 Lucide 아이콘으로 컨셉을 시각화한다.
5. 1초 인식 테스트 통과 확인

### 카테고리 vs 메시지 — 흔한 실수
| 카드 텍스트 | 카테고리 (라벨용) | 메시지 (아이콘 컨셉) |
|---|---|---|
| "6개월~2세 · 아주 작은 헤드, 부드러운 모" | 6개월~2세 (라벨) | 작은 칫솔 / 부드러운 모 |
| "Step 1 · 칫솔에 물 묻히기" | Step 1 (라벨) | 물·물방울·칫솔 |
| "원인 1 · 잇몸 염증" | 원인 1 (라벨) | 잇몸 단면 / 염증 |

→ "사람·아기 silhouette"으로 카테고리(연령)를 시각화하면 카드 메시지(칫솔 선택)와 무관해진다. 메시지에 "사람"이 핵심 명사로 등장하지 않는 한 사람 카테고리 아이콘은 사용하지 않는다.

### 시리즈 안 카테고리 통일
한 시리즈에서 같은 슬롯의 본문 아이콘은 **메시지 카테고리가 통일**되어야 한다.
- "연령별 칫솔 선택" 시리즈 → 4칸 모두 "칫솔 변형"(헤드 크기·모 길이·손잡이 두께)
- "구강 부위별 관리" 시리즈 → 4칸 모두 "치아·잇몸·혀·목 부위"

한 카드 안에서 카테고리를 섞지 말고, 시리즈 안 카드들끼리도 카테고리가 일관되어야 한다.

---

## Tier 1 · 일반 컨셉은 Lucide Icons 사용

일상적인 개념(시계·체크·방패·라벨·화살표·검색·문서·달력·경고·사용자 등)은 **Lucide** (https://lucide.dev) 의 path를 그대로 인라인 임베드한다.

- MIT 라이선스, 1500+ 아이콘
- stroke-width 2 / 24×24 viewBox 일관 디자인
- `<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">...</svg>` 형태
- 카드 팔레트에 맞춰 `stroke="..."`만 변경

### 자주 쓰는 매핑
| 컨셉 | Lucide 이름 | 사용 예 |
|---|---|---|
| 시계·시간 | `clock` | 즉시·일정·기간 |
| 체크·완료 | `check`, `check-circle-2` | 권장·OK·완료 |
| 경고 | `alert-circle`, `alert-triangle` | 주의·금지·위험 |
| 방패·보호 | `shield`, `shield-check` | 예방·안전·보호 |
| 라벨·태그 | `tag` | 분류·표시 |
| 검색·조사 | `search` | 진단·검사 |
| 문서·표시 | `file-text`, `clipboard-list` | 라벨·체크리스트 |
| 달력·주기 | `calendar`, `calendar-clock` | 정기 점검·주기 |
| 화살표 | `arrow-right`, `move-right` | 진행·방향 |
| 사용자·가족 | `user`, `users`, `baby` | 환자·가족·아이 |
| X·금지 | `x`, `x-circle`, `ban` | 금지·X 항목 |
| +·플러스 | `plus`, `plus-circle` | 추가·증가 |
| 그래프·통계 | `bar-chart-3`, `trending-up` | 데이터·증감 |

### 사용법
1. https://lucide.dev/icons/ 에서 컨셉 검색
2. 아이콘 클릭 → "Copy SVG" 클릭 → HTML에 붙여넣기
3. `stroke="..."` 색만 카드 팔레트로 변경
4. 필요 시 `width`/`height`로 표시 크기 조정 (viewBox는 24×24 유지)

### Stat 자리에 정확한 데이터가 없을 때 (Critical)
"많은 사람이 겪음" 같은 메시지를 카드에 넣어야 하는데 **정확한 % / 시간 통계가 docx에 없을 때**, 빈 텍스트("많이", "Common")만 두지 말고 **Lucide 아이콘으로 컨셉을 시각화**한다. 의료 콘텐츠라 가짜 숫자(`30%`, `2명 중 1명` 등)를 만드는 건 금지.

| 추상 메시지 | Lucide 매핑 |
|---|---|
| "혼자가 아님 / 다수가 겪음" | `users`, `users-2`, `users-round` |
| "시간이 흘러도 / 만성" | `clock`, `hourglass`, `calendar` |
| "경고 신호" | `alert-triangle`, `alert-circle` |
| "안심 / 보호" | `shield`, `shield-check` |
| "확인 / 체크" | `check`, `check-circle-2` |
| "방향 / 변화" | `arrow-right`, `move-right`, `trending-up` |

---

## Tier 2a · dental 컨셉은 사용자 제공 자산 우선

치아·교정·임플란트·크라운·칫솔·인물 등 **`{{PLUGIN_ROOT}}/assets/dental-svg/`의 56개 자산**을 본문 아이콘으로 직접 임베드한다.

전체 카탈로그와 컨셉 매핑은 **`references/assets-catalog.md`** 참고.

### A형 (vector SVG, 작은 파일) 사용
```html
<div class="icon">
  <img src="file://{{PLUGIN_ROOT}}/assets/dental-svg/tooth.svg"
       alt="치아" style="width:48px; height:48px;">
</div>
```
색이 카드 팔레트와 안 맞으면 SVG inline으로 가져와 fill 변경 또는 `filter` 단색화.

### B형 (raster wrap SVG, 큰 파일) 사용
```html
<div class="icon">
  <img src="file://{{PLUGIN_ROOT}}/assets/dental-svg/Toothbrush.svg"
       alt="칫솔" style="width:48px; height:48px; filter:brightness(0);">
</div>
```
- 밝은 배경 → `filter: brightness(0);` (검정)
- 어두운 배경 → `filter: brightness(0) invert(1);` (흰색)
- 원색 유지 → filter 생략

## Tier 2b · 자산에 없는 dental 컨셉은 codex로 작은 PNG 생성 ⭐

자산 폴더의 56개에 없는 dental 컨셉(혀·잇몸 단면·세균·코골이·기도·치약 튜브·편도 등)은 **codex CLI로 작은 line-art PNG를 생성**해 본문 아이콘으로 임베드한다. 모델이 인라인 SVG path를 직접 그리거나, 외부 라이브러리 path를 카피해 인라인 임베드하는 행위는 금지.

### codex 본문 아이콘 생성 명령

기본 패턴:
```bash
codex exec --sandbox workspace-write "Generate a 256x256 transparent PNG icon of <subject> (anatomical/medical, simple flat line-art outline, single dark navy stroke #1F2440, very minimal interior detail, similar style to Lucide icons — clean geometric, no color fill or very subtle 8% opacity fill of the same stroke color). Output a single PNG file at /tmp/codex-test/<slug>.png."
```

### 권장 파라미터
- **사이즈**: 256×256 transparent (카드에서 64~96px로 표시 시 선명함 확보)
- **stroke 색상**: 카드 다크 텍스트 색 (예: `#1F2440`, `#0E4D40`, `#2D3D33`). 카드 팔레트에 맞춰 호출마다 변경
- **stroke 두께·스타일**: Lucide 톤 — single stroke, 둥근 라인 끝, fill 거의 없음
- **저장 위치**: `/tmp/codex-icons/<series>-<lang>/<slug>.png` 권장

### 한 시리즈 안 일관성
같은 시리즈 안 본문 아이콘들은 **동일한 stroke 색·동일한 톤**으로 통일한다. codex 호출 시 같은 prompt template을 쓰고 subject만 바꾼다.

### 카드 HTML 임베드 패턴
```html
<div class="ic-circle">
  <img src="file:///tmp/codex-icons/70-kr/tongue.png" alt="" style="width:54px;height:54px;">
</div>
```
또는 `{{PLUGIN_ROOT}}/assets/dental-svg/...`의 자산과 같은 톤(line-art)이라면 한 카드 안에 자산과 섞어도 OK — 단 자산이 컬러풀 일러스트(B형)이면 codex line-art 아이콘과 톤 충돌. 그럴 땐 시각 톤 일관성 룰에 따라 한쪽으로 통일.

### 폴백 — codex 호출 실패 또는 결과 부정확 시
1. **자산(Tier 2a) 1개를 라벨로 차이 보조** — 자산 1개를 N번 임베드, 텍스트 라벨로 차이 표현
2. **아이콘 빼기 (Tier 2c)** — 큰 번호·컬러 박스·타이포 위계로 시각 구성
3. **모델이 직접 SVG path를 그리지 않는다** (어떤 폴백에서도)

## Tier 2c · 아이콘 없이 가는 옵션 ⭐

본문 아이콘이 메시지의 핵심이 아니거나, 컨셉이 너무 복잡(편도·연구개·기도 단면 등)해서 codex도 실패할 가능성이 높으면 **아이콘 자체를 빼는 것이 가장 깔끔**.

### 아이콘 없는 카드 구성 패턴

아이콘 슬롯을 빼는 대신 다음으로 시각 위계를 만든다:

1. **큰 번호 마커** — `01·02·03` 큰 숫자가 visual anchor 역할
   ```html
   <div class="num-tag"><span class="big">01</span><span class="lab">CAUSE</span></div>
   ```
2. **컬러 좌측 바** — 카드 좌측에 5~8px 컬러 stripe로 카테고리 구분
3. **컬러 배경 블록** — 카드별 배경색을 다르게 (메인·보조·강조 컬러 순환)
4. **타이포 위계** — 헤드라인을 더 크고 굵게 (아이콘 빠진 만큼 텍스트가 시각 중심)
5. **추상 도형** — dot, line, vertical bar (`▌`) 등 의미 없는 시각 마커만 사용
6. **인포그래픽 다이어그램** — 아이콘 대신 작은 정보 다이어그램 (예: 비교 도식)

### "아이콘 빼기"가 더 나은 케이스
- 컨셉이 복잡한 깊은 해부학 (편도·연구개·기도 단면 등) — codex도 인식 가능한 형태로 그리기 어려움
- 추상 컨셉 (피로·집중력·스트레스 등) — 시각화 자체가 모호
- 메시지 카테고리(연령·단계·번호)일 뿐 메시지 핵심 명사가 없는 경우

---

## Tier 3 · hero/feature 일러스트는 codex 유지

표지 카드의 대형 hero 일러스트, 강조 카드의 풍경/씬, 마무리 카드의 분위기 비주얼은 지금처럼 **codex로 생성**한다. Tier 1·2는 본문 안 작은 아이콘 전용.

---

## 한 카드 안 시각 톤 일관성 (Critical)

한 카드 안 모든 아이콘은 **같은 비주얼 카테고리**여야 한다. 두 카테고리를 섞으면 시각 일관성이 깨진다.

### 두 카테고리

| 카테고리 | 출처 | 특징 |
|---|---|---|
| **A · Stroke line icon** | Lucide path / codex 생성 line-art PNG | 단색 stroke, 가는 선, 미니멀, 일관된 stroke-width |
| **B · Illustrated asset** | 사용자 제공 자산 56개 | 컬러풀, 채색, illustration 스타일, 다양한 비주얼 디테일 |

### 룰
- 한 카드 안 4~5개 아이콘 슬롯이 있다면 → **모두 A 또는 모두 B**
- A와 B를 한 카드 안에 섞지 말 것
- 어색해 보이면 **자산(B)을 빼고 line icon(A)으로 통일**하는 게 보통 더 깔끔

### 톤 충돌 시 해결 순서
1. **자산 빼고 line icon 통일** ⭐ 1순위
2. 자산에 모든 컨셉이 다 있을 때만 → 모든 위치를 자산으로 통일
3. 둘 다 어려우면 → 4개 다 아이콘 빼고 큰 번호 + 컬러 마커로 통일 (Tier 2c)

### 실제 사례 (24편 KR/06)
**Bad**: Lucide droplets · Toothbrush.svg(자산) · Lucide sun · Lucide briefcase
→ illustration 1개와 line icon 3개가 섞여 톤 깨짐

**Fix**: 자산 빼기 → Lucide `arrow-up-from-line`(위로 향함)으로 교체
→ 4개 모두 stroke line icon으로 통일

---

## 품질 기준 (1초 인식 테스트)

본문 아이콘은 다음 조건을 모두 통과해야 함:

1. **1초 안에 알아볼 수 있다** — 카드 텍스트를 가리고 아이콘만 보여줬을 때 컨셉이 추측 가능
2. **컨셉을 직접 그린다** — "혀"를 그릴 거면 혀 모양을 그린다. 추상 곡선으로 암시하지 말 것
3. **카드 안 일관성** — 한 카드 안 모든 아이콘은 같은 stroke-width, 같은 viewBox 비율
4. **viewBox 적정**:
   - 단순 컨셉 (체크, 시계, 화살표): 24×24 (Lucide 기본)
   - 복잡 해부학·도구 (혀, 턱, 칫솔, 치약): 32×32 ~ 48×48

---

## 폴백 — codex 호출 실패 또는 결과 부정확 시

본문 dental 아이콘을 codex로 만들려 했는데 결과가 1초 인식 통과 못하거나 호출 자체가 실패했을 때:

1. **자산 1개를 라벨로 차이 보조** — 비슷한 자산 1개를 N번 임베드, 텍스트 라벨로 차이 표현
2. **아이콘 빼기** — 큰 번호·컬러 박스·타이포 위계 (Tier 2c)
3. **모델이 직접 SVG path를 그리지 않는다** — 어떤 폴백에서도 인라인 path 금지

---

## 절대 하지 말 것

- 24×24에 즉흥적인 추상 도형 조합으로 의료 컨셉 "암시"
  - 예: `<circle cx="9" cy="12" r="3"/><circle cx="15" cy="12" r="3"/>` 으로 "편도"를 표현하기 (인식 불가)
- **dental 컨셉(치아·혀·잇몸·세균·칫솔·치약·편도·기도 등)을 인라인 SVG path로 다루기** ⭐⭐ (Critical) — 모델이 새로 그리든, 외부 라이브러리에서 path를 카피해 인라인 임베드하든 모두 금지. dental 컨셉은 항상 **외부 파일** (자산 56개의 SVG/PNG, 또는 codex 생성 PNG)로만 처리. 자산에도 codex로도 못 만들면 "아이콘 빼기"로 폴백
- 한 카드 안에서 시각 톤이 다른 출처(컬러풀 자산 B형 vs codex line-art) 섞기 — 한쪽으로 통일
- 아이콘으로 텍스트(글자) 그리기 — 한자·영문 약어는 금지
- **카드 메시지와 무관한 카테고리를 본문 아이콘으로 사용** — 카드가 "칫솔 선택"을 다루면 아이콘도 칫솔/치아/모/손잡이 컨셉이어야 한다. "사람·아기·학생"으로 연령 카테고리를 표현하면 메시지와 시각이 분리된다 ("메시지 매핑" 섹션 참고)

---

## 검수 절차

카드 렌더 후 시각 확인:
1. 모든 본문 아이콘이 1초 안에 인식되는가?
2. dental 컨셉 아이콘이 모두 외부 파일(자산 SVG/PNG 또는 codex 생성 PNG)에서 오는가? 인라인 SVG path로 임베드된 dental 컨셉은 **0건**이어야 함
3. 한 시리즈 안 codex 생성 PNG들이 같은 stroke 색·톤으로 통일됐는가?
