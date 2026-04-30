# DEPRECATED — 사용하지 않음

이 파일은 더 이상 사용되지 않습니다. **dental 컨셉의 SVG path를 인라인으로 카피·임베드하는 방식이 1초 인식 실패 빈도가 높아 폐기**되었습니다.

새 룰 (3-tier 시스템):
- 자산 56개에 있는 dental 컨셉 → `references/assets-catalog.md`의 자산 직접 임베드
- 자산에 없는 dental 컨셉 → **codex로 작은 line-art PNG 생성** — `references/icons.md`의 "Tier 2b · codex 본문 아이콘 생성" 참고
- codex 실패 또는 컨셉 너무 복잡 → **아이콘 빼기** (큰 번호·컬러 박스 위계)

⛔ **모델은 dental 컨셉을 인라인 SVG path로 다루지 않는다** — 새로 그리든, 이 파일 또는 외부 라이브러리에서 path를 카피해 인라인 임베드하든 모두 금지.

이전에 이 파일에 있던 path 컬렉션은 git history (`git log -- references/dental-icons.md`)에서 참고 가능. 다만 카드 생성에 다시 임베드하지 말 것.
