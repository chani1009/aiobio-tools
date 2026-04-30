# aiobio-tools

> AIOBIO group dental & healthcare tools for Claude Code

A marketplace of plugins maintained by **AIOBIO**, focused on automating content and operations for dental clinics and healthcare brands under the group (LINK DENS, etc.).

---

## 사용 가능한 plugin

| Plugin | 설명 | 버전 |
|---|---|---|
| [`linkdens-cardnews`](./linkdens-cardnews) | LINK DENS 치과 카드뉴스 자동 생성 — `.docx` 기획서로 KR + EN 인스타그램 카드뉴스 두 시리즈를 동시에 만듭니다. 각 시리즈는 고유한 레이아웃·팔레트·gpt-image-2 일러스트를 가집니다. | 0.1.0 |

향후 다른 AIOBIO·LINK DENS 도구(환자 기록, 인스타그램 스케줄러 등)도 같은 marketplace에 추가될 예정입니다.

---

## 설치

Claude Code에서:

```bash
# 1. marketplace 등록 (한 번만)
/plugin marketplace add chani1009/aiobio-tools

# 2. 원하는 plugin 설치
/plugin install linkdens-cardnews@aiobio-tools
```

설치 후 Claude Code가 자동으로 plugin의 skill을 인식합니다.

## 업데이트

```bash
/plugin update linkdens-cardnews@aiobio-tools
# 또는
/plugin marketplace update aiobio-tools
```

---

## 기여 / 문의

AIOBIO 그룹 내부 도구이지만, 의료·치과 콘텐츠 자동화에 관심 있는 분들이 사용·확장할 수 있도록 공개합니다. 이슈·PR 환영합니다.

---

Made by **AIOBIO** · Maintained by [@chani1009](https://github.com/chani1009)
