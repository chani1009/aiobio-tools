# linkdens-cardnews

> LINK DENS 치과 카드뉴스 자동 생성 plugin · AIOBIO group

`.docx` 기획서 1개를 입력하면 **국문(KR) + 영문(EN) 두 개의 인스타그램 카드뉴스 시리즈**를 동시에 만듭니다. 두 시리즈는 같은 정보를 다루지만 **시각적으로 다른 작품** — 정서·레이아웃·컬러·이미지가 모두 다릅니다.

각 카드는 정확히 1080×1080 PNG로 출력되며, KR은 Pretendard, EN은 Inter 폰트를 사용합니다.

---

## 주요 특징

- **자동 듀얼 시리즈 생성** — 한 번의 호출로 KR + EN 14~16장 (시리즈당 7~8장)
- **gpt-image-2 cover hero 일러스트** — Codex CLI를 통해 표지·강조 카드의 큰 일러스트 자동 생성
- **본문 아이콘 4-tier 시스템** — Lucide Icons + 56개 dental SVG 자산 + 큐레이션 라이브러리 + 폴백
- **LINK DENS 브랜드** — 카드 마무리에 LINK DENS 로고 자동 임베드
- **시리즈 간 시각 차별화** — 컬러 팔레트와 톤이 매번 자동으로 다르게 결정
- **검수 룰 내장** — 어절 보호·잘림 방지·시각 일관성 등 12가지 디자인 룰 적용

## 입력 / 출력

**입력**: `.docx` 파일 1개 (보통 `Desktop/<주제 폴더>/<주제>.docx`)

**출력**: 같은 폴더에 `output/` 자동 생성
```
<docx 폴더>/output/
├── kr/
│   ├── 01-cover.png
│   ├── 02-<keyword>.png
│   └── ...
└── en/
    └── ...
```

## 사용법

Claude Code에서 docx 파일 경로와 함께 skill을 호출하면 됩니다:

```
@/Users/<you>/Desktop/<주제 폴더>/<주제>.docx /linkdens-cardnews-words
```

또는 docx 경로만 알려주고 "이 워드로 카드뉴스 만들어줘"라고 요청해도 됩니다.

---

## 의존성

이 plugin이 작동하려면 다음이 필요합니다:

| 의존성 | 용도 | 설치 |
|---|---|---|
| **Python 3** | 스크립트 실행 | macOS 기본 포함 |
| **Playwright (chromium)** | HTML → PNG 렌더링 | `pip3 install playwright && playwright install chromium` |
| **Codex CLI** | cover hero 일러스트 생성 | [`codex` plugin](https://github.com/openai/codex-plugin-cc) 설치 + ChatGPT 로그인 |
| **python-docx** | docx 파싱 | `pip3 install python-docx` |

자산(LINK DENS 로고 + dental SVG 56개)은 plugin에 포함되어 있어 별도 설정 불필요.

---

## Plugin 구조

```
linkdens-cardnews/
├── .claude-plugin/
│   └── plugin.json
├── assets/
│   ├── logo/                                 # LINK DENS 브랜드 로고
│   └── dental-svg/                           # 56개 dental SVG/PNG (치아·도구·인물·심볼)
├── skills/
│   └── linkdens-cardnews-words/
│       ├── SKILL.md                          # 메인 워크플로우
│       ├── references/                       # 디자인·아이콘·자산 가이드
│       └── scripts/
│           ├── render.py                     # HTML → PNG 렌더러
│           └── docx_read.py                  # docx 파서
└── README.md
```

`scripts/render.py`는 카드 HTML 안 `{{PLUGIN_ROOT}}` placeholder를 plugin의 실제 절대 경로로 자동 치환합니다 — 이 덕분에 user scope, marketplace cache, 심볼릭 링크 어떤 형태로 설치되어도 동일하게 작동합니다.

---

## 디자인 룰 요약

이 plugin은 12가지 디자인 룰을 자동으로 적용합니다:

1. KR 어절 보호 (`word-break: keep-all`)
2. 폴더 일련번호를 카드에 노출하지 않음
3. LINK DENS 로고는 SVG로 임베드 (배경별 자동 단색화)
4. 그리드 컬럼 잠금 (`minmax(0, 1fr)`)
5. 텍스트 배경 하이라이트 시 `inline-block` + 수직 padding 패턴
6. 박스 안 심볼은 SVG로 (글리프 중심 어긋남 방지)
7. 좌·우 분할 카드 시각 무게 균형
8. KR cover hero 스타일을 매 시리즈 변주
9. 본문 아이콘 4-tier 시스템 (Lucide → 자산 → 큐레이션 → 아이콘 빼기)
10. 자산을 본문 아이콘으로 직접 임베드
11. 깊은 해부학(편도·연구개 등)은 아이콘 없이 숫자/컬러 마커
12. 한 카드 안 모든 아이콘은 같은 비주얼 카테고리

자세한 가이드는 `skills/linkdens-cardnews-words/references/` 안의 8개 참고 문서를 보세요.

---

## 라이선스 / 자산

- 코드(SKILL·스크립트): AIOBIO group · 자유 사용
- 56개 dental SVG/PNG 자산: AIOBIO 자체 저작물, plugin 사용 한정
- **LINK DENS 로고**: LINK DENS 브랜드 자산 — 이 plugin이 LINK DENS와 연관된 콘텐츠를 위해 만들어졌으며, plugin 사용 시 자동으로 카드에 박힙니다. 브랜드 정책상 plugin 사용자는 LINK DENS 콘텐츠 제작 맥락에서 사용하는 것을 권장합니다.

---

Made by **LINK DENS** (AIOBIO group) · Maintained by [@chani1009](https://github.com/chani1009)
