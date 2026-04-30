# Dental Icon Set — Tier 2b 라이브러리 (자산 fallback)

**우선순위**: 본문 dental 아이콘은 먼저 `references/assets-catalog.md`의 사용자 자산 56개를 검색한다. 자산에 없는 단순 dental 컨셉(혀·잇몸 단면·세균·코골이 같은 것)일 때만 이 파일의 큐레이션 path를 사용한다.

깊은 해부학(편도·연구개 등)은 손으로 그리지 말고 codex로 작은 PNG 아이콘 생성을 권장 (`references/icons.md`의 Tier 2c).

**사용법**: 각 아이콘의 코드 블록을 카드 HTML에 그대로 복사. `stroke="currentColor"` 그대로 두면 부모의 color 속성을 따른다.

**확장 룰**: 자산·이 라이브러리 모두에 없는 단순 컨셉이면 정교하게 그린 후 이 파일에 추가. 깊은 해부학은 추가하지 말고 codex로.

**자산과 중복되는 항목은 자산을 우선**:
- `tooth` → 자산의 `tooth.svg`, `tooth_single.svg` 우선
- `toothbrush` → 자산의 `Toothbrush.svg` 우선
- `toothpaste-tube` → 자산에 없음 (이 파일 유지)
- `mad-device` → 자산의 `night_guard.svg` 우선
- `cavity` → 자산의 `cavity.svg`, `dental_caries.svg` 우선

---

## 해부학 (Anatomy)

### `tooth` — 단일 치아 측면
```svg
<svg width="32" height="32" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M10 4 Q10 2 12 2 Q15 2 16 3 Q17 2 20 2 Q22 2 22 4 Q22 8 21 12 Q20 16 19 22 Q18 28 16 28 Q14 28 13 22 Q12 16 11 12 Q10 8 10 4 Z"/>
  <path d="M13 8 Q14 9 16 9 Q18 9 19 8" opacity="0.5"/>
</svg>
```
용도: 치아 단독 표현, 치아 건강

### `tongue` — 혀 측면 단면
```svg
<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M8 26 Q8 18 14 16 Q22 14 30 16 Q40 18 42 24 Q42 32 36 34 Q26 36 18 34 Q10 32 8 26 Z" fill="currentColor" fill-opacity="0.12"/>
  <path d="M8 26 Q8 18 14 16 Q22 14 30 16 Q40 18 42 24 Q42 32 36 34 Q26 36 18 34 Q10 32 8 26 Z"/>
  <path d="M14 24 Q22 22 30 24" opacity="0.5"/>
  <path d="M16 28 Q22 27 28 28" opacity="0.5"/>
  <circle cx="22" cy="20" r="0.8" fill="currentColor" stroke="none" opacity="0.4"/>
  <circle cx="28" cy="22" r="0.8" fill="currentColor" stroke="none" opacity="0.4"/>
</svg>
```
용도: 혀, 혀 위치, 혀 뿌리

### `soft-palate` — 입천장 + 목젖
```svg
<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M6 12 Q14 10 24 10 Q34 10 42 12"/>
  <path d="M6 12 Q12 18 16 22"/>
  <path d="M42 12 Q36 18 32 22"/>
  <path d="M22 14 Q22 22 22 30 Q22 34 24 34 Q26 34 26 30 Q26 22 26 14"/>
  <ellipse cx="24" cy="32" rx="2.5" ry="3" fill="currentColor" fill-opacity="0.18"/>
  <path d="M16 22 Q14 30 12 36" opacity="0.5"/>
  <path d="M32 22 Q34 30 36 36" opacity="0.5"/>
</svg>
```
용도: 연구개, 입천장 뒤쪽, 목젖

### `jaw` — 하악골 옆모습
```svg
<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M8 14 Q8 10 12 10 L36 10 Q40 10 42 14 L42 22 Q42 28 38 32 Q34 36 28 38 L20 38 Q14 36 10 32 Q8 28 8 22 Z" fill="currentColor" fill-opacity="0.08"/>
  <path d="M8 14 Q8 10 12 10 L36 10 Q40 10 42 14 L42 22 Q42 28 38 32 Q34 36 28 38 L20 38 Q14 36 10 32 Q8 28 8 22 Z"/>
  <path d="M14 14 L14 18 M18 14 L18 18 M22 14 L22 18 M26 14 L26 18 M30 14 L30 18 M34 14 L34 18"/>
</svg>
```
용도: 턱 구조, 하악, 치아 정렬

### `tonsils` — 목 안 편도 + 인후
```svg
<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M6 8 Q14 6 24 6 Q34 6 42 8"/>
  <path d="M6 8 Q8 20 14 28 Q14 36 16 42"/>
  <path d="M42 8 Q40 20 34 28 Q34 36 32 42"/>
  <ellipse cx="14" cy="22" rx="5" ry="7" fill="currentColor" fill-opacity="0.22"/>
  <ellipse cx="34" cy="22" rx="5" ry="7" fill="currentColor" fill-opacity="0.22"/>
  <path d="M22 14 Q22 24 22 32" opacity="0.4"/>
  <ellipse cx="22" cy="34" rx="2" ry="2.5" fill="currentColor" fill-opacity="0.18"/>
</svg>
```
용도: 편도 비대, 목 안 구조

### `airway-open` — 열린 기도 단면
```svg
<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M10 6 Q14 6 14 10 L14 38 Q14 42 10 42"/>
  <path d="M38 6 Q34 6 34 10 L34 38 Q34 42 38 42"/>
  <path d="M14 14 Q24 12 34 14"/>
  <path d="M14 26 Q24 24 34 26"/>
  <path d="M14 38 Q24 36 34 38"/>
  <path d="M22 16 L22 36" stroke-dasharray="2 3"/>
  <path d="M19 22 L25 22 M22 22 L25 25 M22 22 L19 25" opacity="0.6"/>
</svg>
```
용도: 정상 기도, 호흡 흐름

### `airway-blocked` — 막힌 기도 단면
```svg
<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M10 6 Q14 6 14 10 L14 38 Q14 42 10 42"/>
  <path d="M38 6 Q34 6 34 10 L34 38 Q34 42 38 42"/>
  <path d="M14 18 Q20 22 24 22 Q28 22 34 18" fill="currentColor" fill-opacity="0.32"/>
  <path d="M14 30 Q20 26 24 26 Q28 26 34 30" fill="currentColor" fill-opacity="0.32"/>
  <path d="M14 18 Q20 22 24 22 Q28 22 34 18"/>
  <path d="M14 30 Q20 26 24 26 Q28 26 34 30"/>
  <path d="M22 35 L26 35 M22 35 L23 33 M26 35 L25 33" opacity="0.7"/>
  <path d="M16 8 L20 12 M20 8 L16 12"/>
</svg>
```
용도: 수면 무호흡, 기도 폐쇄

---

## 도구·제품 (Tools & Products)

### `toothbrush` — 칫솔 측면
```svg
<svg width="32" height="32" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M4 18 L4 22 Q4 24 6 24 L12 24 Q14 24 14 22 L14 18 Z"/>
  <path d="M14 18 L26 18 Q28 18 28 16 L28 14 Q28 12 26 12 L14 12 Z" fill="currentColor" fill-opacity="0.12"/>
  <path d="M14 18 L26 18 Q28 18 28 16 L28 14 Q28 12 26 12 L14 12 Z"/>
  <path d="M16 12 L16 8 M19 12 L19 7 M22 12 L22 7 M25 12 L25 8"/>
  <circle cx="8" cy="21" r="0.8" fill="currentColor" stroke="none" opacity="0.4"/>
</svg>
```
용도: 칫솔 표현

### `toothpaste-tube` — 치약 튜브
```svg
<svg width="32" height="32" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M8 6 L24 6 Q26 6 26 8 L26 24 Q26 28 22 28 L10 28 Q6 28 6 24 L6 8 Q6 6 8 6 Z" fill="currentColor" fill-opacity="0.10"/>
  <path d="M8 6 L24 6 Q26 6 26 8 L26 24 Q26 28 22 28 L10 28 Q6 28 6 24 L6 8 Q6 6 8 6 Z"/>
  <path d="M11 4 L21 4 Q22 4 22 6 L10 6 Q10 4 11 4 Z"/>
  <path d="M10 12 L22 12 M10 16 L18 16" opacity="0.6"/>
  <circle cx="22" cy="20" r="2" fill="currentColor" fill-opacity="0.3" stroke="none"/>
</svg>
```
용도: 치약 표현

### `mad-device` — MAD 구강장치 (하악 전진 장치)
```svg
<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M6 18 Q6 14 10 14 L38 14 Q42 14 42 18 L42 22 Q42 26 38 26 L10 26 Q6 26 6 22 Z" fill="currentColor" fill-opacity="0.10"/>
  <path d="M6 18 Q6 14 10 14 L38 14 Q42 14 42 18 L42 22 Q42 26 38 26 L10 26 Q6 26 6 22 Z"/>
  <path d="M10 30 Q10 26 14 26 L34 26 Q38 26 38 30 L38 34 Q38 38 34 38 L14 38 Q10 38 10 34 Z" fill="currentColor" fill-opacity="0.10"/>
  <path d="M10 30 Q10 26 14 26 L34 26 Q38 26 38 30 L38 34 Q38 38 34 38 L14 38 Q10 38 10 34 Z"/>
  <path d="M12 18 L12 22 M16 18 L16 22 M20 18 L20 22 M24 18 L24 22 M28 18 L28 22 M32 18 L32 22 M36 18 L36 22"/>
  <path d="M14 30 L14 34 M18 30 L18 34 M22 30 L22 34 M26 30 L26 34 M30 30 L30 34 M34 30 L34 34"/>
  <path d="M30 38 L36 44" stroke-dasharray="2 3" opacity="0.7"/>
  <circle cx="36" cy="44" r="2" fill="currentColor" stroke="none" opacity="0.6"/>
</svg>
```
용도: 수면 무호흡 치료 장치, 마우스피스

---

## 상태·증상 (Conditions)

### `cavity` — 충치
```svg
<svg width="32" height="32" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M10 4 Q10 2 12 2 Q15 2 16 3 Q17 2 20 2 Q22 2 22 4 Q22 8 21 12 Q20 16 19 22 Q18 28 16 28 Q14 28 13 22 Q12 16 11 12 Q10 8 10 4 Z"/>
  <ellipse cx="14" cy="14" rx="2.5" ry="3" fill="currentColor" fill-opacity="0.65" stroke="none"/>
  <ellipse cx="18" cy="18" rx="1.6" ry="2" fill="currentColor" fill-opacity="0.5" stroke="none"/>
</svg>
```
용도: 충치, 치아 손상

### `bacteria` — 세균
```svg
<svg width="32" height="32" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <ellipse cx="16" cy="16" rx="8" ry="6"/>
  <path d="M11 11 L8 8 M21 11 L24 8 M11 21 L8 24 M21 21 L24 24 M16 9 L16 6 M16 23 L16 26 M9 16 L6 16 M23 16 L26 16"/>
  <circle cx="14" cy="14" r="0.8" fill="currentColor" stroke="none"/>
  <circle cx="19" cy="17" r="1" fill="currentColor" stroke="none"/>
  <circle cx="15" cy="19" r="0.7" fill="currentColor" stroke="none"/>
</svg>
```
용도: 박테리아, 세균 번식

### `snoring-zzz` — 코골이
```svg
<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M8 32 Q8 24 14 22 Q22 20 30 24 Q36 26 38 30 Q40 34 36 36 L12 36 Q8 36 8 32 Z" fill="currentColor" fill-opacity="0.10"/>
  <path d="M8 32 Q8 24 14 22 Q22 20 30 24 Q36 26 38 30 Q40 34 36 36 L12 36 Q8 36 8 32 Z"/>
  <path d="M16 28 Q18 26 20 28" opacity="0.5"/>
  <path d="M30 14 L36 14 L30 20 L36 20" stroke-width="2.5"/>
  <path d="M36 6 L42 6 L36 11 L42 11" stroke-width="2.5"/>
</svg>
```
용도: 코골이, 수면 호흡

---

## 액션 (Actions)

### `pea-sized-amount` — 완두콩 크기 (어린이 치약 사용량)
```svg
<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M6 36 Q6 28 14 28 L34 28 Q42 28 42 36 Q42 40 38 40 L10 40 Q6 40 6 36 Z" fill="currentColor" fill-opacity="0.08"/>
  <path d="M6 36 Q6 28 14 28 L34 28 Q42 28 42 36 Q42 40 38 40 L10 40 Q6 40 6 36 Z"/>
  <circle cx="24" cy="32" r="3.5" fill="currentColor" fill-opacity="0.45"/>
  <text x="24" y="22" text-anchor="middle" font-size="8" font-weight="700" fill="currentColor" stroke="none" opacity="0.7">≈ 0.25g</text>
</svg>
```
용도: 권장 사용량 표현

### `rice-grain-amount` — 쌀알 크기 (영유아 치약 사용량)
```svg
<svg width="48" height="48" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M6 36 Q6 28 14 28 L34 28 Q42 28 42 36 Q42 40 38 40 L10 40 Q6 40 6 36 Z" fill="currentColor" fill-opacity="0.08"/>
  <path d="M6 36 Q6 28 14 28 L34 28 Q42 28 42 36 Q42 40 38 40 L10 40 Q6 40 6 36 Z"/>
  <ellipse cx="24" cy="33" rx="2" ry="1.2" fill="currentColor" fill-opacity="0.55"/>
  <text x="24" y="22" text-anchor="middle" font-size="8" font-weight="700" fill="currentColor" stroke="none" opacity="0.7">grain</text>
</svg>
```
용도: 영유아 권장량

---

## 추가 항목은 작업 중 발견 시 즉시 이 파일에 추가
새로 그린 dental 컨셉 아이콘은 한 번 정교하게 그린 후 이 파일에 추가하여 다음 시리즈에서 재사용한다.
