# 사용자 제공 SVG 자산 카탈로그

**경로**: `{{PLUGIN_ROOT}}/assets/dental-svg/`
**총 56개** (SVG 다수 + PNG 2개)

본문 카드 아이콘으로 **직접 임베드해서 사용**한다 (cover hero 스타일 레퍼런스만이 아님).

---

## 자산 형식 두 종류

### A형 — 진짜 vector SVG (작은 파일, 2~10KB)
SVG 안에 `<path>` 또는 `<rect>` 등 vector 도형이 직접 들어 있음. CSS로 색·크기 자유 조정.

**사용 패턴**:
```html
<div class="icon">
  <img src="file://{{PLUGIN_ROOT}}/assets/dental-svg/tooth.svg"
       alt="치아"
       style="width:48px; height:48px;">
</div>
```

색이 카드 팔레트와 안 맞으면:
- 옵션 1: 그대로 사용 (자산 색 살림)
- 옵션 2: SVG 내용을 inline `<svg>` 로 가져와서 fill 직접 변경
- 옵션 3: `filter: brightness(0)` 등으로 단색화

### B형 — Raster를 wrap한 SVG (큰 파일, 20KB+)
SVG 안에 base64 PNG가 패턴으로 임베드된 형태. 실질적으론 raster 이미지.

**사용 패턴 (권장)**:
```html
<div class="icon">
  <img src="file://{{PLUGIN_ROOT}}/assets/dental-svg/Toothbrush.svg" alt="칫솔">
</div>
```
CSS는 컨테이너에 `max-width`/`max-height` 또는 자연스러운 flex 사이즈로 두고, `<img>`에 strict `width`/`height` 명시는 피한다.

### ⚠️ 주의 — B형에서 절대 하지 말 것

1. **`<img>`에 `width: Npx; height: Npx` strict 명시 금지**
   - raster pattern이 SVG viewBox(예: 400×400)와 같이 스케일되어야 하는데, strict 사이즈로 줄이면 pattern이 깨져 **검정 사각형으로 렌더**됨
   - 대신: `max-width`/`max-height` 또는 컨테이너의 padding으로 크기 제어
   ```css
   /* ❌ 깨짐 */
   .icon img { width: 60px; height: 60px; }
   /* ✅ OK */
   .icon img { max-width: 60px; max-height: 60px; }
   /* ✅ OK — 컨테이너로 크기 제한 */
   .icon { padding: 8px; } /* img는 컨테이너에 맞춤 */
   ```

2. **`filter: brightness(0)` 사용 시 PNG 배경 색상 확인**
   - PNG 자체에 흰색·반투명 배경이 있으면 filter 적용 시 **전체가 검정 박스**로 보임 (LINK DENS 로고처럼 transparent 배경이어야 깔끔하게 단색화됨)
   - 의심되면 filter 빼고 원색으로 사용 → 카드 팔레트와의 조화 우선 확인

### B형 색상 변경이 필요한 경우 — 단색화 옵션
- 밝은 배경 → `filter: brightness(0);` (검정 — 단 PNG 배경 transparent 확인)
- 어두운 배경 → `filter: brightness(0) invert(1);` (흰색)
- 안 통하면 → 원색 그대로 사용 또는 다른 자산 선택

---

## 컨셉별 자산 매핑

### 치아 본체
| 컨셉 | 권장 자산 | 형식 |
|---|---|---|
| 치아 일반 | `tooth.svg`, `tooth_single.svg` | A |
| 치아 여러 개 | `Teeth.svg` | B |
| 건강한 치아·잇몸 | `healthy_tooth_gum.svg`, `tooth-gum.svg` | A |
| 충치 | `cavity.svg`, `dental_caries.svg` | A |
| 치아 단면·X-ray | `tooth-xray.svg`, `tooth-xray-spot.svg`, `tooth-scan.svg` | A |
| 치아 흔들림 | `tooth-loosen.svg` | A |
| 치아 민감 | `tooth_sensitivity.svg` | A |
| 치아 미백·빛남 | `tooth-shine.svg`, `beauty.svg` | A |
| 신경 치료 | `tooth_root_canal.svg` | A |
| 사랑니 | `wisdom_tooth.svg` | A |
| 잇몸 출혈 | `Teeth_bleeding.svg` | A |

### 치료·도구·제품
| 컨셉 | 권장 자산 | 형식 |
|---|---|---|
| 칫솔 | `Toothbrush.svg` | B |
| 임플란트 | `implant.svg`, `implant_screw.svg` | A |
| 크라운 | `crown.svg`, `crown-alt.svg`, `golden-crown.svg` | A |
| 라미네이트·베니어 | `laminate.svg`, `vineer.svg` | A |
| 의치 | `denture.svg` | A |
| 교정·브라켓 | `braces.svg`, `braces-rubber-bands.svg` | A |
| 도구 일반 | `tools.svg` | A |
| 발치 집게 | `forceps.svg` | A |
| 마우스피스·MAD·나이트가드 | `night_guard.svg` | B |
| 실란트 | `sealants.png` | raster |
| 불소 | `fluoride.svg` | A |

### 인물
| 컨셉 | 권장 자산 | 형식 |
|---|---|---|
| 의사 (다수) | `dentists.svg`, `dentists2.svg` | B |
| 의사 (단일) | `dentist_female_white.svg`, `dentist_male_black.svg`, `dentist_male_gray.svg`, `dentist_male_scrub.svg` | A |
| 가족 | `family.svg` | B |
| 어머니 | `mom.svg` | B |
| 아버지 | `dad.svg` | B |
| 남자아이 | `boy.svg` | B |
| 여자아이 | `girl.svg` | B |
| 임산부 | `pregnant.svg` | B |

### 추상·심볼·기타
| 컨셉 | 권장 자산 | 형식 |
|---|---|---|
| 보호·예방·방패 | `shield.svg` | A |
| 병원·클리닉 | `Hospital Clinic.svg` | B |
| 약·치료 | `Medicine 1.svg` | B |
| 구강 건강 일반 | `Dental Health 2.svg` | B |
| 금연 | `No Smoking.svg` | B |
| 미소 | `smile.svg` | B |
| 입술 | `lips.svg` | A |
| 차트·기록 | `dental_chart.svg` | A |
| 골다공증 | `osteoporosis.png` | raster |

---

## 자산에 없는 컨셉 → fallback 순서

자산 폴더에 적합한 일러스트가 없는 경우:

1. **일반 컨셉**(시계·체크·화살표·라벨 등)이면 → `references/icons.md`의 Lucide 매핑 (Tier 1)
2. **dental 컨셉**(혀·세균·치약·편도·기도 등)이면 → **codex로 작은 line-art PNG 생성** (Tier 2b — `references/icons.md`의 "codex 본문 아이콘 생성")
3. codex 실패 또는 컨셉이 너무 복잡(편도·기도 단면 등 깊은 해부학)이면 → **아이콘 빼기** (Tier 2c — 큰 번호·컬러 박스로 시각 위계)

⛔ **인라인 SVG path로 dental 컨셉을 그리거나 외부 path를 카피해 임베드하지 않는다** — 1초 인식 실패 빈도가 매우 높음. dental 컨셉은 항상 외부 파일(자산 또는 codex 생성 PNG)로.

**자산에 없어 codex 생성이 필요한 주요 컨셉**:
- 편도 (tonsils)
- 연구개·목젖 (soft palate, uvula)
- 혀·혀 단면 (tongue, tongue cross-section)
- 기도 단면 (airway cross-section)
- 턱 옆모습 (jaw side profile)
- 세균·플라크 (bacteria, plaque)
- 코골이·수면 (snoring, sleeping)
- 치약 튜브 (toothpaste tube)

---

## 자산 사용 검수 체크

자산을 본문 아이콘으로 임베드한 카드는 다음 확인:
- [ ] 1초 인식 통과 — 텍스트 가리고 컨셉 추측 가능
- [ ] 카드 팔레트와 색상 조화 (필요 시 CSS filter로 단색화)
- [ ] 박스 안에 비율 잘 들어감 (`object-fit: contain`, `width/height` 명시)
- [ ] 같은 카드 안 다른 아이콘과 시각적 일관성 (자산 + Lucide 혼용 시 stroke/fill 톤 맞추기)

---

## 자산 활용 우선순위 요약

다음 시리즈에서 dental 컨셉이 등장하면:

1. **먼저 이 카탈로그 검색** — 적합한 자산이 있으면 직접 임베드 (Tier 2a)
2. **없으면 codex로 작은 line-art PNG 생성** — Tier 2b (`references/icons.md`)
3. **codex 실패 또는 컨셉 너무 복잡하면 → 아이콘 빼기** (Tier 2c)
4. **일반 컨셉(시계·체크 등)은 항상 Lucide** (Tier 1)

⛔ **인라인 SVG로 dental 컨셉을 그리거나 외부 path를 카피해 임베드하지 않는다** — 라이브러리 path 카피도 금지.
