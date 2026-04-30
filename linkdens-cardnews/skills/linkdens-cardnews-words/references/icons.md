# 아이콘 사용 원칙 — 4-tier 시스템

본문 카드 안 작은 아이콘(섹션 마커, 카드 안 시각 보조)은 **반드시 한눈에 컨셉이 인식**되어야 한다. 즉흥적으로 그린 추상 도형 조합은 금지.

## 아이콘 출처 우선순위

| Tier | 컨셉 종류 | 출처 |
|---|---|---|
| **1** | 일반 컨셉 (시계·체크·화살표·라벨·경고·검색 등) | Lucide Icons (https://lucide.dev) |
| **2a** | dental 컨셉 (치아·교정·임플란트·크라운·칫솔·인물 등) | **사용자 제공 자산 56개** ⭐ — `references/assets-catalog.md` |
| **2b** | 자산에 없는 단순 dental·상태 (잇몸·세균·코골이 등) | `references/dental-icons.md` 큐레이션 path |
| **2c** | 깊은 해부학 (편도·연구개·기도·혀·턱 단면 등) | **아이콘 없이** 숫자·컬러·타이포 위계로 구성 ⭐ |
| **3** | hero/feature 큰 일러스트 (cover, emphasis 카드 메인 비주얼) | codex로 일러스트 생성 (`references/image-gen.md`) |

매 카드의 본문 아이콘 선정 절차:
1. **assets-catalog.md 먼저 검색** — 적합한 자산이 있으면 그대로 임베드
2. 없으면 dental-icons.md 검색
3. 일반 컨셉이면 Lucide
4. 그래도 없는 깊은 해부학이면 codex 작은 PNG 생성

손으로 즉흥적으로 SVG path 그리는 방식은 사용하지 않는다.

---

## 메시지 매핑 — 아이콘이 무엇을 그릴지 (Critical)

본문 아이콘은 **카드 메시지의 핵심 명사**(시각화 가능한 사물·부위·도구)를 그린다. 카드 카테고리(연령대·단계·순서·번호)는 **텍스트 라벨**로 처리하고 아이콘에 또 표현하지 않는다.

### 결정 절차
1. 카드 메시지에서 시각화할 핵심 명사 추출
   - 예: "유치가 막 나기 시작 · 아주 작은 헤드, 매우 부드러운 모, 보호자가 쥐기 좋은 손잡이"
   - 핵심 명사: **칫솔 헤드**, **모(brush bristle)**, **손잡이** → 아이콘 컨셉 = "유아용 칫솔"
2. 그 컨셉을 Tier 1~2 우선순위로 검색해 가져온다
3. 1초 인식 테스트 통과 확인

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

## Tier 2b · 자산에 없는 단순 dental 컨셉은 dental icon set

자산 폴더에 없는 컨셉(혀·잇몸 단면·세균·코골이·기도 같은 단순 해부학·상태)은 **`references/dental-icons.md`의 큐레이션된 라이브러리**에서 가져온다.

- viewBox: 32×32 또는 48×48
- stroke 기반 outline 스타일 (Lucide와 일관)
- color: `currentColor` 또는 명시적 stroke 색

### 라이브러리 확장 룰
- 자산에도 없고 dental-icons.md에도 없는 단순 컨셉이면 정교하게 그리고 dental-icons.md에 추가
- 단, 깊은 해부학(편도·연구개)은 손으로 그리지 말고 Tier 2c (codex)로

## Tier 2c · 깊은 해부학은 **아이콘 없이** 가는 것을 우선 ⭐

자산에도 dental-icons.md에도 없는 복잡한 해부학(편도·연구개·기도 단면·혀 단면·턱 옆모습 등)은 **아이콘 자체를 빼는 것이 1순위**.

이유: 어색하게 그린 SVG path나 부정확한 codex PNG는 **1초 인식 테스트를 통과 못함** → 컨셉을 헷갈리게 하느니 차라리 없는 게 명확하다.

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
6. **인포그래픽 다이어그램** — 아이콘 대신 작은 정보 다이어그램 (예: 기도 단면도, 비교 도식)

### 판단 기준
다음 컨셉을 만나면 즉시 "아이콘 빼기" 모드:
- 편도 (tonsils)
- 연구개·목젖 (soft palate, uvula)
- 혀 단면 (tongue cross-section)
- 기도 단면 (airway)
- 턱 옆모습 (jaw side profile)
- 코·부비동 (nasal cavity)
- 신경·뼈 단면 (nerve, bone cross-section)

그 외 모호한 추상 컨셉(피로, 집중력, 스트레스 등)도 아이콘 없이 가는 게 보통 더 낫다.

### codex 작은 PNG는 최후 수단
다음 조건 모두 만족할 때만 codex 생성:
- 한 카드에 여러 컨셉이 동시에 등장하고
- 그 컨셉들이 시각적으로 비교·구분되어야 하고
- 텍스트만으로는 차이가 안 보일 때

(예: "정상 기도 vs 막힌 기도" 같은 직접 비교) — 이 경우 codex로 두 PNG를 같은 스타일로 묶어 생성.

---

## Tier 3 · hero/feature 일러스트는 codex 유지

표지 카드의 대형 hero 일러스트, 강조 카드의 풍경/씬, 마무리 카드의 분위기 비주얼은 지금처럼 **codex로 생성**한다. Tier 1·2는 본문 안 작은 아이콘 전용.

---

## 한 카드 안 시각 톤 일관성 (Critical)

한 카드 안 모든 아이콘은 **같은 비주얼 카테고리**여야 한다. 두 카테고리를 섞으면 시각 일관성이 깨진다.

### 두 카테고리

| 카테고리 | 출처 | 특징 |
|---|---|---|
| **A · Stroke line icon** | Lucide / dental-icons.md path | 단색 stroke, 가는 선, 미니멀, 일관된 stroke-width |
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

## 폴백 룰 (라이브러리에 정확한 컨셉이 없을 때)

순서대로 시도:
1. **Lucide 가까운 컨셉 + 텍스트 라벨**
   - 예: "혀" 컨셉이 Lucide에 없음 → `mic` (입 모양) + 라벨 "혀"
2. **인포그래픽 다이어그램으로 대체**
   - 예: "기도" → 기도 단면도를 작은 SVG로 직접 그림 (재사용 가능하면 dental-icons.md에 추가)
3. **작은 일러스트를 codex로 생성** (최후 수단)
   - 일관성이 깨질 수 있으니 최대한 피한다

---

## 절대 하지 말 것

- 24×24에 즉흥적인 추상 도형 조합으로 의료 컨셉 "암시"
  - 예: `<circle cx="9" cy="12" r="3"/><circle cx="15" cy="12" r="3"/>` 으로 "편도"를 표현하기 (인식 불가)
- 한 카드 안에서 다른 라이브러리 출처(Lucide vs custom dental)를 시각적으로 어색하게 섞기 (stroke-width·rounding 일치)
- 아이콘으로 텍스트(글자) 그리기 — 한자·영문 약어는 금지
- **카드 메시지와 무관한 카테고리를 본문 아이콘으로 사용** — 카드가 "칫솔 선택"을 다루면 아이콘도 칫솔/치아/모/손잡이 컨셉이어야 한다. "사람·아기·학생"으로 연령 카테고리를 표현하면 메시지와 시각이 분리된다 ("메시지 매핑" 섹션 참고)

---

## 검수 절차

카드 렌더 후 시각 확인:
1. 모든 본문 아이콘이 1초 안에 인식되는가?
2. 라이브러리(Lucide·dental-icons.md)에 있는 표준 path를 사용했는가?
3. 새로 그린 dental 아이콘이 있다면 dental-icons.md에 추가했는가?
