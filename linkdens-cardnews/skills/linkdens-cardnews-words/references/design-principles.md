# 디자인 원칙 — 시리즈 시작 시 결정하는 것들

## 컬러
시리즈마다 새로 정한다.

### 결정 기준
- 주제의 무게 (질환·위험 vs 일상·관리)
- 정서 (KR 부드러움 vs EN 강함)
- 직전에 만든 시리즈와 겹치지 않게 (반복 시청자 입장에서 새로운 시리즈로 보여야 함)

### 팔레트 구조
시리즈 시작 시 3색 결정:
- **메인** — 시리즈 정체성. 표지·강조 카드 배경
- **보조** — 본문 카드 배경·박스
- **강조** — 포인트 컬러 (CTA·핵심 키워드)

추가로:
- **텍스트 컬러** 2개 (다크·라이트). 본문 텍스트가 어떤 배경 위에 와도 대비 4.5:1 확보.
- **중성 그레이** 1개 (보조 텍스트·구분선)

### 가독성 (의료 정보 카드뉴스)
- 본문 텍스트 vs 배경 명도 대비 **4.5:1 이상** (WCAG AA)
- 캡션·작은 텍스트는 **3:1 이상**
- 컬러 텍스트는 사용 가능하지만 채도 낮춰 가독성 확보

---

## 타이포

### 폰트
- **KR**: Pretendard
  - CDN: `https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css`
  - HTML: `<link rel="stylesheet" href="...">` 한 줄로 모든 weight 사용 가능
- **EN**: Inter
  - Google Fonts: `https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap`

### 사이즈 (1080x1080 기준)
- 헤드라인: 64~120px
- 본문: 28~44px
- 캡션·메타: 22~28px
- 임팩트(숫자/단어 1개): 140~240px

### 한 카드 안 사이즈 단계
**3단계 이내**로 제한 (헤드·본문·캡션). 4단계 이상 쓰면 정보 위계가 무너진다.

### 줄간격·자간
- KR: line-height 1.5, letter-spacing -0.02em
- EN: line-height 1.4, letter-spacing 0 (헤드라인 -0.01em 가능)

### 두께 활용
- KR: Light/Regular 본문, Bold/ExtraBold 강조
- EN: Regular 본문, Bold/Black 헤드라인. Medium·Semibold도 자주.
- 한 카드 안에서 두께 변화로 위계 만들기 (사이즈만으로 의존하지 말 것)

### 의미 단위 줄바꿈 (semantic line break)
헤드라인·본문에서 한 의미 단위는 한 줄에 유지한다.

- **금지**: 한 단어/어절/구문을 중간에서 끊는 `<br>` 또는 자연 wrap
  - 잘못된 예: "번식 / 하는", "세균이 / 번식하는", "Toot / hbrush"
- **허용**: 자연스러운 호흡 단위에서만 줄바꿈
  - 좋은 예: "칫솔에 / 세균이 번식하는 / 이유"
- **공간 부족 시 해결 순서**:
  1. 폰트 사이즈 줄이기 (5~10% 단위)
  2. letter-spacing 더 좁히기
  3. 컨테이너 폭 키우기 (다른 영역 줄여서)
  4. 카피 자체를 짧게 다시 쓰기
- 의미가 다른 두 구문이 만나는 지점이라면 `<br>`로 명시 줄바꿈 OK
- KR 카드는 CSS 차원에서 `word-break: keep-all` 기본 적용 — 컨테이너가 좁아도 어절 단위로만 wrap된다

### 텍스트 배경 하이라이트 (Critical)
헤드라인이나 본문에서 단어/구문에 색 배경(`background:`)을 깔아 강조할 때, **반드시 inline-block + 수직 padding + line-height: 1** 패턴을 쓴다.

**금지 (시각 침범 발생)**:
```css
/* 인라인 span에 배경만 — 위/아래 줄을 시각적으로 침범 */
h1 { line-height: 0.95; }
h1 .accent { background: #1F2440; padding: 0 10px; }
```
인라인 요소에 `background:` 적용 시 배경 높이 = `font-size`(line-height 무시). 부모 line-height가 1보다 작으면 다음 줄 텍스트가 배경에 가려져 답답해 보인다.

**필수 패턴**:
```css
h1 { line-height: 1.1~1.2; }              /* 부모 충분히 넓게 */
h1 .accent {
  display: inline-block;                   /* 자체 line-box 보장 */
  padding: 4px 12px;                       /* 수직 padding 명시 */
  line-height: 1;                          /* 박스 높이 = 폰트 사이즈 */
  margin-top: 8px;                         /* 다음 줄로 넘어갈 때 호흡 */
  background: #1F2440;
}
```

**대안 (block 분리)**:
헤드라인에서 강조 단어가 줄 전체일 경우, 부모를 block으로:
```css
h1 .stack { display: block; }
h1 .stack b { display: inline-block; padding: 0 16px; line-height: 0.95; background: ...; }
```
```html
<h1>
  <span class="stack">WHO.</span>
  <span class="stack"><b>FDI.</b></span>
</h1>
```
각 줄이 독립 block이므로 배경이 인접 줄을 침범하지 않는다.

### 박스 안 심볼 정렬 (+, ×, →, ↑ 등)
색 배경 박스 안에 `+` 같은 심볼 글자를 직접 넣으면 **시각적으로 중앙에서 어긋난다**.

**원인**: 폰트 글리프는 baseline 기준으로 그려지고, `+`·`×` 같은 수학·기호는 폰트의 math axis (≈ x-height 위)에 정렬돼 em-box의 기하학적 중앙보다 **약간 위**에 위치. flex로 line-box를 중앙에 둬도 글리프 자체는 살짝 위로 뜬다.

**금지**:
```css
/* + 텍스트 글자를 박스 안에 직접 — 시각 어긋남 */
.plus {
  display: flex; align-items: center; justify-content: center;
  width: 128px; height: 128px;
  font-size: 108px; line-height: 1;
}
```
```html
<span class="plus">+</span>
```

**필수 패턴 — SVG로 그린다**:
```css
.plus {
  display: flex; align-items: center; justify-content: center;
  width: 128px; height: 128px;
  background: #1F2440;
}
.plus svg { width: 62px; height: 62px; display: block; }
```
```html
<span class="plus">
  <svg viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round">
    <path d="M12 5v14M5 12h14"/>
  </svg>
</span>
```
SVG는 viewBox 중심이 박스 중심에 정확히 정렬된다. 다른 심볼도 동일:
- × → `<path d="M5 5l14 14M19 5l-14 14"/>`
- → → `<path d="M5 12h14M13 5l7 7-7 7"/>`
- ↑ → `<path d="M12 19V5M5 12l7-7 7 7"/>`

---

## 레이아웃

### 카드 캔버스
- 정확히 **1080 x 1080**
- 안전 영역: 좌우 상하 **60px 여백** 권장 → 콘텐츠 영역 **960 x 960**
- 인스타그램 자동 자르기 대비: 핵심 메시지는 **중앙 800x800** 안에

### 단·분할
- 1단(전체) — 강조·메시지 카드
- 2단(좌우 또는 상하) — 텍스트+이미지, 비교, 전후
- 3단 — 단계·항목 나열 (3 steps, 3 tips)
- 풀 블리드 — 강조 카드, 표지의 메인 비주얼

### 여백 원칙
- 텍스트 블록 안 padding: 최소 24px
- 텍스트와 이미지 사이: 최소 32px
- 카드 외곽 안전 영역: 60px

### 정보 위계 (Z 패턴 / F 패턴)
- 시선 이동 자연스럽게: 좌상 → 우상 → 좌하 → 우하 (Z) 또는 위 → 아래 좌측 (F)
- 가장 중요한 메시지를 시선이 먼저 닿는 곳에

### 좌·우 분할 카드의 시각 무게 균형 (Critical)
2단 분할 카드(`grid-template-columns: 1fr 1fr` 또는 `1fr 460px` 등)에서 좌·우 콘텐츠가 시각적으로 균형이 어긋나면 카드 전체가 한쪽으로 쏠려 보인다.

**증상**:
- 우측 콘텐츠가 `display:flex; align-items:center`로 수학적으로는 중앙 정렬됐지만, 시각적으로 위(또는 아래)에 쏠려 보임
- 한쪽 빈 공간이 유난히 비어 보임

**진단 체크포인트**:
1. **좌·우 콘텐츠 길이 차이**: 좌측이 `justify-content: space-between`으로 푸터까지 꽉 채우면, 우측의 빈 영역이 더 도드라진다
2. **장식 요소 비대칭**: `::before`로 한쪽 모서리에만 블롭/원/패턴을 넣으면 시선 무게가 쏠린다
3. **box-shadow 비대칭**: 그림자가 한쪽 방향으로만 펼쳐지면 콘텐츠가 그 반대쪽에 있는 것처럼 보임
4. **pseudo-element overflow**: `::after`가 `bottom: -26px`로 콘텐츠 아래로 튀어나오면 layout box보다 시각 영역이 아래로 늘어남

**해결 (2~3개 조합)**:
1. **장식 균형**: `::before`(한쪽) + `::after`(반대쪽)으로 시선 무게 분산
   ```css
   .right::before{ /* 우상단 블롭 */ top:-130px; right:-130px; ... }
   .right::after { /* 좌하단 블롭 */ bottom:-120px; left:-120px; ... }
   ```
2. **명시적 padding**: 콘텐츠가 빈 영역을 적절히 띄우게
   ```css
   .right { padding: 90px 40px 60px; }  /* top 더 크게/작게로 시각 보정 */
   ```
3. **좌·우 layout 정책 통일**: 둘 다 `space-between`이거나 둘 다 `center`로
4. **콘텐츠 자체 늘리기**: 우측에 보조 요소(작은 캡션·배지·아이콘) 한두 개 추가해 cluster 높이를 좌측과 비슷하게

### 수직(상·하) 무게 균형 — 3-section 카드 분배 (Critical)
헤더(타이틀) + 본문(항목/이미지/텍스트 블록) + 푸터(브랜드·페이지) 구조의 카드에서 본문 블록은 **헤더와 푸터 사이의 잔여 공간 중앙**에 배치한다. 그렇지 않으면 본문이 헤더 바로 아래로 쏠려 카드가 "위로 무거운(top-heavy)" 인상을 준다.

**증상**:
- 마지막 본문 항목과 푸터 사이에 100px 이상의 빈 공간
- 헤더 ↔ 첫 항목 간격은 좁고, 마지막 항목 ↔ 푸터 간격은 넓음
- 카드 전체 시선이 위쪽 1/3에만 몰림

**원인**:
- `body`(또는 root 컨테이너)에 `padding: 60px`만 주고 수직 분배 정책(`justify-content`, `grid-template-rows`) 없음
- 자식 요소가 기본 흐름에 따라 위에서부터 차곡차곡 쌓임

**해결 (둘 중 택1, 권장은 1번)**:

1. **flex column + 본문에 `flex: 1` + `justify-content: center`**
   ```css
   body {
     display: flex; flex-direction: column;
     width: 1080px; height: 1080px;
     padding: 60px;
   }
   .header { /* 상단 고정 영역 */ }
   .body {
     flex: 1;
     display: flex; flex-direction: column;
     justify-content: center;   /* 잔여 공간 vertical center */
     gap: 20px;                 /* 항목 간 간격 */
   }
   .footer { margin-top: auto; }
   ```

2. **grid-template-rows로 명시 분배**
   ```css
   body {
     display: grid;
     grid-template-rows: auto 1fr auto;
     row-gap: 24px;
     padding: 60px;
   }
   .body { align-self: center; }
   ```

**적용 대상**:
- 항목/리스트형 카드 (3-step, 4-tip, 비교표, FAQ 리스트 등)
- 헤더 + 단일 비주얼 + 푸터 카드
- 풀 블리드 강조 카드는 제외 (의도적 위/아래 쏠림은 OK)

**검수 체크포인트** (카드 렌더 후 PNG 시각 확인):
- 헤더 하단 ↔ 첫 본문 항목 상단 거리 **A**
- 마지막 본문 항목 하단 ↔ 푸터 상단 거리 **B**
- |A − B| ≤ 40px 이어야 균형. 차이가 100px 이상이면 → 위 패턴으로 재작성
- 빠른 확인: 카드 가로 중앙선을 가로지르는 위치에 본문 블록의 시각 중심이 오는지

### Cover 좌·우 분할 변형 — 헤드↔hero 겹침 방지 (Critical)

cover 변형 1(좌·우 분할 + 우측 hero 박스)/변형 4(좌측 텍스트 + 우측 흰 카드 hero) 같은 좌(텍스트) + 우(hero) 분할 cover에서 **헤드라인이 우측 hero 박스와 겹치지 않도록** 사전 계산 + 시각 마진 + 검수.

**증상**:
- 좌측 헤드라인의 마지막 어절(특히 KR `word-break: keep-all` 환경)이 우측 hero 박스 좌측 모서리를 침범
- 시각적으로 텍스트와 일러스트가 들러붙어 답답해 보임

**원인**:
- grid 자식의 기본 `min-width: auto` (= min-content)가 컬럼을 자식 어절 폭으로 부풀림
- 헤드 폰트 사이즈가 좌측 컬럼 폭 안에 들어갈 안전 사이즈로 사전 계산 안 됨

**필수 패턴**:

1. **좌측 텍스트 컬럼 자식에 `min-width: 0`**
   ```css
   .grid-area > div:first-child { min-width: 0; }
   ```
   또는 그리드 자식 div에 직접 — KR `word-break: keep-all` 환경에서 한 어절이 컬럼을 부풀리는 현상 방지.

2. **h1 폰트 사이즈 사전 계산식**
   - **좌측 컬럼 폭** = body 너비 − body padding 좌·우 합 − hero 컬럼 폭 − column-gap
   - **안전 폰트** = (좌측 컬럼 폭 − 24px 안전 마진) ÷ (가장 긴 어절·단어 글자 수 × 비율)
   - 비율: **KR Pretendard 0.5, EN Inter Black 0.55**
   - line-height·자간·실제 글리프 폭 차이를 고려해 산출값의 **90%** 적용 권장

3. **표준 사이즈 (1080×1080 cover)**
   - `body { padding: 80px; }`
   - `column-gap: 60px+` (시각 분리 명확)
   - `grid-template-columns: minmax(0, 1fr) <hero>;` (hero 폭 320~400px)
   - → 좌측 폭 ≈ 480~560px → **KR 헤드 80~96px / EN 헤드 96~120px** 안전

4. **렌더 후 검수 체크포인트**
   - 좌측 텍스트 가장 우측 끝과 hero 박스 좌측 모서리 사이 **≥ 24px** 시각 간격
   - 못 미치면 폰트 다운 또는 hero 폭 축소 또는 column-gap 증가

**예시 — 1080×1080 cover, hero 380px, gap 60px**:
- 좌측 폭 = 1080 − 160 − 380 − 60 = **480px**
- KR 가장 긴 어절 7글자(예: "무서우신가요?") → 산출 = (480 − 24) ÷ (7 × 0.5) ≈ **130px**
- 90% 적용 → 약 117px → **실제 96~104px가 안전**

### 흰 배경 카드 안 박스 분리 (Critical)

body 배경이 화이트(`#FFFFFF`) 또는 거의 화이트(off-white에 가까운 페일 톤)인 카드(특히 EN E5 / KR K4 카테고리)에서 컨텐츠 박스도 흰색으로 두면 **시각 분리가 안 되어 박스가 배경에 묻힘**. 옅은 border 하나로는 부족.

**증상**:
- 4분할 그리드에서 4개 흰 카드가 흰 배경에 떠 있는데 경계가 약해 큰 빈 영역처럼 보임
- 콘텐츠 박스 안 정보가 카드라기보다 단순 텍스트 그룹처럼 인식됨
- 정보 위계가 뭉개짐

**원인**:
- 카드 background와 body background의 명도/채도 차이 < 2% → 인접 시 분리 안 됨
- `border: 1px solid rgba(...,0.16)` 같은 옅은 stroke만으로 부족

**해결 (4가지 중 하나, 보통 둘 조합)**:

1. **카드 background를 다른 톤** — 페일 베이지·페일 그레이·오프화이트로
   ```css
   body { background: #FFFFFF; }
   .card { background: #F8F4ED; } /* 또는 #F4F1EB / #F0EAE0 */
   ```

2. **box-shadow로 떠 있는 효과**
   ```css
   .card {
     background: #FFFFFF;
     box-shadow: 0 4px 16px rgba(26,46,63,0.08);
     /* 또는 진한 0 8px 24px rgba(0,0,0,0.10) */
   }
   ```

3. **진한 border (배경과 명확한 대비)**
   ```css
   .card {
     background: #FFFFFF;
     border: 1.5px solid #1A2E3F; /* 다크 컬러로 carved out */
   }
   ```

4. **body 배경을 살짝 톤 다운** — 화이트 대신 warm off-white·page-tint
   ```css
   body { background: #FCFAF7; } /* 또는 #FAF8F4 */
   .card { background: #FFFFFF; }
   ```

**한 카드 안 4-grid 시각 변주 강화 (E5 류)**:
4개 흰 카드 대신 **다크/화이트/컬러/화이트 시그재그**로 카테고리 자체 변주
```css
.card.s1 { background: #1A2E3F; color: #FFFFFF; } /* 다크 */
.card.s2 { background: #FFFFFF; border: 1.5px solid #1A2E3F; }
.card.s3 { background: #FF6B5A; color: #1A2E3F; } /* 컬러 풀 */
.card.s4 { background: #FFFFFF; border: 1.5px solid #1A2E3F; }
```

**검수**:
- 카드 경계가 30cm 거리에서 명확히 보이는가
- 카드 안 정보가 "박스 그룹"으로 인식되는가
- 인접 카드끼리 시각적으로 분리되는가

### 절대 위치 그래픽 ↔ 텍스트 충돌 방지 (Critical)

stripe·block·corner-shape 같은 **절대 위치 그래픽 요소(`position: absolute`)** 와 일반 흐름의 텍스트가 동일 좌표 영역에 놓이면 시각 충돌·가독성 손상 발생. 특히 화이트 배경 + 굵은 컬러 stripe 같은 미드센추리 그래픽 카테고리(EN E5 류)에서 자주 발생.

**증상 (실제 사례)**:
- 다크 stripe와 다크 텍스트가 같은 영역에 → 텍스트 아래 절반이 stripe에 가려짐
- stripe 위 invert(흰) 텍스트가 stripe 영역을 벗어나 흰 배경에 → 텍스트 안 보임
- 좌측 column block이 헤드라인 좌측 끝과 겹쳐 첫 글자 가려짐

**원인**:
- 절대 위치 그래픽이 일반 흐름 텍스트의 실제 픽셀 위치와 동기화되지 않음 (텍스트는 line-height·font-size에 따라 동적으로 위치 결정)
- `body { padding: 80px }` 안에 있는 텍스트와 `position: absolute; left: 0` 그래픽이 별개 좌표계
- 한쪽이 변하면 다른 쪽도 정확히 따라가야 하는데 자동 계산 안 됨

**필수 패턴**:

1. **절대 위치 그래픽은 텍스트 영역과 명확히 분리된 좌표에만 배치**
   - 텍스트 위쪽 띠 (top: 0 ~ 텍스트 시작 전)
   - 텍스트 아래쪽 띠 (footer 위)
   - 카드 가장자리 코너 (텍스트 영역과 안 겹침)
   - **텍스트 중간 영역은 절대 위치 그래픽 금지**

2. **stripe 안에 텍스트를 넣고 싶다면** — `position: absolute` 대신 **flex/grid 컨테이너 안 background-color로 구성**
   ```css
   /* ❌ 위치 동기화 안 됨 */
   .stripe { position: absolute; top: 380px; height: 140px; background: #1A2E3F; }
   h1 .invert { color: #FFFFFF; } /* stripe 영역에 들어가야 흰색이 보이는데 정렬 어려움 */

   /* ✅ 텍스트와 배경이 함께 움직임 */
   h1 .stack-dark {
     display: block;
     background: #1A2E3F; color: #FFFFFF;
     padding: 8px 24px;
     /* 텍스트와 배경이 동일 line-box, 충돌 없음 */
   }
   ```

3. **line-height ≥ 1.0** (헤드라인) — 음수 간격 금지
   - 0.92 같은 압축 line-height는 ascender(t·l·b·d·f·h·k)와 다음 줄 descender(g·p·q·y)·dot(i·j) 영역이 시각적으로 겹침
   - 헤드 권장 1.0~1.2 (KR), 0.95~1.1 (EN, Inter Black 기준 — 단 0.95 미만 금지)
   - 본문 1.4 이상

4. **block·corner-shape 위치 사전 계산**
   - 본문 텍스트가 `padding: 80px` 안에 그려지므로 `left ≤ 80px` 또는 `right ≤ 80px` 영역에만 절대 위치 block 배치 (즉 카드 가장자리 60~80px 띠 안에서만)
   - 텍스트 영역(80~1000px 가로 범위) 안에 들어가는 block은 텍스트와 충돌

5. **렌더 후 검수**
   - 모든 텍스트와 인접 절대 위치 그래픽 요소 사이 **≥ 16px 시각 간격**
   - 못 미치면 그래픽 위치 변경 또는 그래픽 제거

**권장 안전 패턴 — stripe·block 그래픽이 강한 시리즈(E5 같은)**:
- stripe: 텍스트 영역 위·아래 띠로만 (예: top: 0 ~ 140px, 또는 top: 800px ~ 940px)
- block: 카드 가장자리 60~80px 폭 안에서만
- 텍스트가 그래픽 위에 직접 올라가야 한다면 → flex/grid + background-color로 구성, position: absolute 회피

### 아이콘 사용 원칙 (Critical)
본문 카드 안 작은 아이콘은 **반드시 한눈에 컨셉이 인식**되어야 한다. 즉흥적으로 그린 추상 도형 조합은 금지.

**3-tier 시스템** — 자세한 가이드는 `references/icons.md` 참고:

1. **Tier 1 · 일반 컨셉은 Lucide Icons** (https://lucide.dev)
   - 시계·체크·방패·라벨·화살표·검색·문서·달력·경고·사용자 등
   - SVG 페이지에서 path 복사 → 인라인 임베드, stroke 색만 카드 팔레트로 변경

2. **Tier 2 · 치과/의료 전문 컨셉은 자산 또는 codex 생성 PNG**
   - **2a · 자산에 있으면 자산 직접 임베드** (`references/assets-catalog.md`)
   - **2b · 자산에 없으면 codex로 작은 line-art PNG 생성** (`references/icons.md`의 "codex 본문 아이콘 생성")
   - **2c · codex 실패 또는 컨셉 너무 복잡하면 아이콘 빼기**
   - ⛔ dental 컨셉을 인라인 SVG path로 다루지 않는다 (모델이 새로 그리든 외부 path 카피든 모두 금지)

3. **Tier 3 · hero/feature는 codex 유지**
   - 표지의 대형 일러스트, 강조 카드 풍경 등은 지금처럼 codex 생성

**1초 인식 테스트** (모든 본문 아이콘 통과 필수):
- 카드 텍스트 가리고 아이콘만 보고 컨셉 추측 가능해야 함
- 컨셉을 직접 그릴 것 — "혀"를 그릴 거면 혀 모양을 그린다
- 추상 도형 조합으로 의료 컨셉 "암시" 금지 (예: 두 원으로 편도 표현 X)
- 한 카드 안 모든 아이콘은 같은 stroke-width·viewBox 비율 일관

### 그리드/플렉스 컬럼 잘림 방지 (Critical)
**증상**: `grid-template-columns: 1fr 320px` 형태로 좌측 텍스트 + 우측 고정폭 이미지 레이아웃을 만들 때, 우측 이미지/visual이 캔버스 밖으로 밀려 잘리는 현상.

**원인**: CSS 그리드/플렉스 아이템의 기본 `min-width: auto` 값은 자식의 **min-content**(=가장 긴 단어 너비)와 같다. 좌측 컬럼에 큰 폰트 헤드라인의 긴 단어("TOOTHBRUSH", "BACTERIA" 등)가 있으면 1fr 컬럼이 그 단어 너비만큼 **확장**되며, 옆 고정폭 컬럼을 캔버스 우측 밖으로 밀어낸다.

**해결 (반드시 둘 다 적용)**:

1. **1fr 컬럼은 항상 `minmax(0, 1fr)`로 잠근다.**
   ```css
   /* ❌ 잘림 위험 */
   grid-template-columns: 1fr 320px;

   /* ✅ 안전 */
   grid-template-columns: minmax(0, 1fr) 320px;
   ```
   플렉스에서도 동등 — 텍스트 자식에 `min-width: 0`을 명시한다.
   ```css
   .flex-text-child { min-width: 0; }
   ```

2. **컬럼 폭에 헤드라인의 가장 긴 단어가 들어가는지 사전 확인.**
   - 컬럼 폭(px) ÷ (가장 긴 단어 글자 수 × 평균 글자 비율 ≈ 0.55 for Inter Black, 0.5 for Pretendard) = 안전 폰트 사이즈 상한
   - 예: 컬럼 584px, "TOOTHBRUSH" 10자 → 584 / 10 / 0.55 ≈ **106px가 한계** → 100px 이하로 안전하게
   - 한 단어가 컬럼보다 길면 폰트를 줄이거나 컬럼 폭을 늘리거나 단어를 분할(`<br>`)한다

**검수 절차**: 카드 렌더 후 PNG를 시각 확인. 우측 또는 좌측 컬럼 가장자리가 잘려 보이면 — 99% 이 이슈다. `minmax(0, 1fr)` 적용 + 폰트 다운으로 즉시 수정.

---

## 시리즈 일관성 vs 변주의 균형

### 일관 유지 (모든 카드 동일)
- 폰트
- 팔레트 (3색)
- 정보 위계 규칙 (헤드·본문·캡션 사이즈 비율)
- 로고 위치 (있다면)
- 안전 영역

### 매 카드 다르게 (변주.md 참조)
- 레이아웃 골격
- 컬러 비중 (배경 메인 vs 포인트 메인)
- 이미지 처리
- 타이포 스케일

이 두 축의 균형이 시리즈감을 만든다 — "한 묶음" 같으면서도 "지루하지 않은".

---

## CSS 베이스 (모든 카드 공통)
```css
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1080px; overflow: hidden; }
img, svg { display: block; max-width: 100%; }
body {
  -webkit-font-smoothing: antialiased;
  text-rendering: optimizeLegibility;
}
```

### KR 카드 추가 (한국어 어절 보호)
```css
body {
  word-break: keep-all;          /* 단어 중간에서 끊지 않음 */
  overflow-wrap: break-word;     /* 매우 긴 단어만 비상 처리 */
}
```

### EN 카드
- `word-break`는 `normal`(기본값) 유지. 영문은 단어 단위 wrap이 정상이라 별도 처리 불필요.

## 이미지 임베드
- gpt-image-2 결과는 PNG 파일 → `<img src="file:///..."` 또는 `<img src="data:image/png;base64,...">` 으로 삽입
- 외부 URL 이미지는 피하기 (오프라인·캐시 이슈)
- 이미지가 카드 풀 블리드일 경우 `object-fit: cover` 사용
