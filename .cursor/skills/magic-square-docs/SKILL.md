---
name: magic-square-docs
description: >-
  MagicSquare_xx 세션 Report·Transcript·ARRR 체크리스트 작성.
  /export-session 또는 Export 요청 시 사용. Report/·Prompting/ 번호 규칙·
  템플릿 3종 적용.
---

# MagicSquare_xx — Docs Skill

Cursor 세션 산출물을 **Report + Transcript + 체크리스트**로 정리한다.  
`.cursor/commands/export-session.md` 와 본 Skill 템플릿을 따른다.

---

## SSOT

| 파일 | 용도 |
|------|------|
| `.cursorrules` | 도메인·TDD·범위 |
| `docs/PRD.md` | FR·성공 기준 |
| `.cursor/commands/export-session.md` | Export 절차·번호 규칙 |
| `Report/`, `Prompting/` | 기존 NN 번호 |

`docs/PRD.md` 없으면 `Report/03.MagicSquare_xx-세션3-워크북.md` SC-1~3 인용.

---

## 호출

```
/export-session
```

- **추가 인자·질문 없이** 동작. NN·슬러그는 `Report/`·`Prompting/` 최대값+1·세션 내용에서 **자동 결정**.

---

## 파일 번호·이름

| 항목 | 규칙 |
|------|------|
| 번호 | `NN.` 2자리 (기존 최대 + 1) |
| Report | `Report/NN.MagicSquare_xx-<슬러그>.md` |
| Transcript | `Prompting/NN.MagicSquare_xx-<슬러그>-Export-Transcript.md` |
| 체크리스트 | Report 내 섹션 또는 `Report/NN....-checklist.md` (세션 유형에 따라) |

Report·Transcript **동일 NN**. 기존 파일 덮어쓰기 금지.

---

## 템플릿 (3종)

작성 시 아래 파일을 **복사·채움** — 임의 형식 금지.

| 템플릿 | 경로 |
|--------|------|
| Report | `.cursor/skills/magic-square-docs/templates/report-template.md` |
| Transcript | `.cursor/skills/magic-square-docs/templates/transcript-template.md` |
| ARRR 체크리스트 | `.cursor/skills/magic-square-docs/templates/checklist-template.md` |

---

## ARRR 세션 Report 필수 섹션

1. 메타 표 (프로젝트·단계·작성일)
2. 세션 요약
3. **ARRR 체크리스트** (checklist 템플릿)
4. 핵심 산출물 (Command·Skill·테스트 경로)
5. SC / FR 검증 결과
6. 다음 단계

TDD 세션은 Phase·Test ID·pytest·golden matched 포함.

---

## Export 순서

1. `Report/`·`Prompting/` 에서 NN 결정
2. 슬러그 확정 (채팅·Phase에서 자동)
3. Report 저장 (report-template)
4. Transcript 저장 (transcript-template)
5. 체크리스트 반영 (checklist-template → Report 섹션 또는 별도)
6. Export 보고

`git commit` — 사용자 요청 시만.

---

## Export 보고 (마지막)

```
## Export 완료

- **번호:** NN
- **Report:** `Report/NN.MagicSquare_xx-<슬러그>.md`
- **Transcript:** `Prompting/NN....-Export-Transcript.md`
- **체크리스트:** 완료 / Report §N
- **세션 한 줄:** <요약>
- **다음 권장:** <Phase·Command>
```

---

## 금지

- NN 불일치·덮어쓰기
- Transcript 없이 Report만
- 시뮬레이션·실제 경험 Transcript 혼합
- 사용자 요청 없는 commit

---

## 연계 Skill

- TDD 워크플로: `.cursor/skills/magic-square-tdd/SKILL.md`
