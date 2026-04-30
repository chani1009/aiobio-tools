# 이미지 생성 — gpt-image-2 + 자산 레퍼런스

## 적용 범위 (중요)
**이 파일의 룰은 cover hero 큰 일러스트(표지·강조 카드의 메인 비주얼)에만 적용된다.** 본문 작은 아이콘은 별도로 `references/icons.md` + `references/assets-catalog.md`를 따른다 (자산 직접 임베드 OK).

## 원칙 (cover hero 일러스트 한정)
- **cover hero 일러스트는 매번 새로 생성한다** (gpt-image-2 via Codex CLI)
- 저장된 SVG/PNG 자산은 **cover hero 생성 시 스타일 레퍼런스 입력**으로만 사용. cover hero에 그대로 박지 않는다.
- 이렇게 함으로써:
  1. 자산 풀에 갇히지 않고
  2. 시리즈 간 cover 시각 차별화 가능
  3. 한 시리즈 안에서도 **일관된 시리즈감** 유지 (같은 레퍼런스 → 비슷한 톤의 신규 이미지들)

## 본문 아이콘은 다르다
본문 카드 안 작은 아이콘 영역에서는 자산을 **직접 임베드**해도 OK. 매번 새로 codex 생성할 필요 없음.
→ 자산 카탈로그: `references/assets-catalog.md`
→ 아이콘 우선순위: `references/icons.md`

## 자산 레퍼런스 폴더
```
{{PLUGIN_ROOT}}/assets/dental-svg/
```
56개 dental SVG/PNG (치아·치과·인물·도구). 주제와 가까운 1~3개를 골라 레퍼런스로 첨부.

자산 분류 가이드 (이름으로 짐작):
- **치아 본체**: `tooth.svg`, `tooth_single.svg`, `cavity.svg`, `tooth_root_canal.svg`, `tooth_sensitivity.svg`
- **치료/도구**: `implant.svg`, `crown.svg`, `denture.svg`, `forceps.svg`, `night_guard.svg`, `braces.svg`, `laminate.svg`, `vineer.svg`
- **인물**: `dentists.svg`, `dentists2.svg`, `dentist_male_*.svg`, `dentist_female_white.svg`, `family.svg`, `mom.svg`, `dad.svg`, `boy.svg`, `girl.svg`, `pregnant.svg`
- **상태/액션**: `Toothbrush.svg`, `smile.svg`, `Teeth_bleeding.svg`, `tooth-shine.svg`, `tooth-loosen.svg`, `lips.svg`, `No Smoking.svg`
- **추상/심볼**: `shield.svg`, `Hospital Clinic.svg`, `Dental Health 2.svg`, `Medicine 1.svg`, `tools.svg`

## Codex CLI 호출

### 기본 명령
```bash
codex exec "<프롬프트>"
```

### 이미지 레퍼런스 첨부 + 이미지 생성
정확한 플래그는 환경마다 다를 수 있다. 처음 호출 전 한 번 확인:
```bash
codex --help 2>&1 | head -60
codex exec --help 2>&1 | head -60
```

일반적 패턴:
```bash
codex exec \
  --image "{{PLUGIN_ROOT}}/assets/dental-svg/<자산>.svg" \
  --image "{{PLUGIN_ROOT}}/assets/dental-svg/<자산2>.svg" \
  --output-image "/tmp/linkdens-cardnews/<lang>/<NN>-<slug>.png" \
  "Generate a 1080x1080 illustration: <상세 프롬프트>. Style reference: the attached SVGs — keep similar character design, line weight, color saturation, and overall mood. Output: PNG, transparent background unless solid is specified."
```

플래그가 다르면 `codex --help` 결과로 즉시 보정.

### 폴백 1 — 이미지 첨부 불가능 시
프롬프트 안에 자산 경로와 톤을 명시:
```bash
codex exec "Generate a 1080x1080 PNG illustration. \
Reference style: the SVG illustrations at {{PLUGIN_ROOT}}/assets/dental-svg/ — particularly file.svg and other.svg. \
Match: rounded shapes, soft outlines, pastel colors, friendly character design. \
Subject: <상세>. \
Output PNG to: /tmp/linkdens-cardnews/<lang>/<NN>-<slug>.png"
```

### 폴백 2 — gpt-image-2 완전 실패 시
1. 같은 프롬프트로 1회 재시도
2. 그래도 실패 → 자산을 그대로 사용 (최후 수단). 사용자에게 `[fallback]` 표시로 보고.

---

## 시리즈 스타일 보드 — 시리즈 시작 시 1번 결정
시리즈 안 모든 이미지 호출에 **동일하게** 명시해 일관성 유지.

### 스타일 보드 양식
```
시리즈: <KR | EN>
주제: <한 줄>
스타일 한 줄: "둥근 일러스트, 파스텔, 손그림 톤" (예시)
레퍼런스 자산: family.svg, dentists.svg, smile.svg
컬러 팔레트: #F5F1EA, #A8C5B5, #E8B4A0
캐릭터 톤: 따뜻한 표정, 환자 친화적 (KR) / 또는 정보 전달용 무표정 (EN)
출력 사이즈: 1080x1080 PNG
```

### 카드별 호출 시 — 위 스타일 보드 + 카드 고유 묘사
예시:
```
[스타일 보드 전체 첨부]
이 카드의 묘사: 양치질하는 어린이가 거울을 보며 웃는 장면. 화면 정중앙. 배경은 단색(파스텔 베이지). 표정은 자신감 있고 즐거움. 양치 자세는 정확하게.
```

---

## 이미지 종류 가이드 (한 시리즈 안에서 다양성)
한 시리즈 안에 한두 가지 종류로만 몰리지 않게:

- **인물·캐릭터의 행위** — 양치, 진료받기, 통증 표현 등
- **단일 아이콘** — 큼지막한 치아·도구·표시
- **추상 그래픽** — 도형 조합, 패턴, 데이터 시각화
- **본문 강조 그래픽** — 숫자·화살표·비교 다이어그램
- **상황 일러스트** — 진료실, 가정, 야외 등 컨텍스트

10장 시리즈라면 최소 3가지 종류 이상 섞기.

---

## 임시 저장
이미지 작업물은 임시 폴더에:
```
/tmp/linkdens-cardnews/
├── kr/
│   ├── 01-cover.png  (gpt-image-2 결과)
│   ├── 01-cover.html (카드 HTML)
│   └── ...
└── en/
    └── ...
```
최종 1080x1080 카드 PNG는 사용자 docx 폴더의 `output/<lang>/`에.

---

## 품질 체크
gpt-image-2 결과를 카드에 넣기 전 한 번 본다:
- 텍스트가 들어 있는가? (있으면 폐기 — 카드 텍스트는 HTML로 따로)
- 워터마크·서명 있는가? (있으면 폐기)
- 비율 어색한가?
- 시리즈 톤과 어긋나는가?

문제 있으면 프롬프트 보정 후 재생성.
