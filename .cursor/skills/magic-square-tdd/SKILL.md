---
name: magic-square-tdd
description: >-
  MagicSquare_xx ARRR TDD 워크플로. validate_lines RED→GREEN→REFACTOR,
  /red-test-plan·/red-skeleton·/tdd-red·/green-minimal·/golden-master·
  /refactor-smell·/refactor-safe Command 연계. TDD Phase·Test ID·ECB 규칙 적용 시 사용.
---

# MagicSquare_xx — ARRR TDD Skill

4×4 마방진 **10선 검증** (`validate_lines`) TDD 실습용 Skill.  
Command는 **슬래시명만** 호출 — 추가 입력·사용자 재질문 없이 SSOT에서 자동 추출.

---

## SSOT

| 우선순위 | 파일 |
|----------|------|
| 1 | `docs/PRD.md` |
| 2 | `.cursorrules` |
| 3 | `Report/03.MagicSquare_xx-세션3-워크북.md` (PRD 없을 때 SC→FR) |
| 4 | `.cursor/commands/export-session.md` (세션 Export) |

---

## ARRR ↔ Command 매핑

| ARRR | 단계 | Command | Phase 선언 |
|------|------|---------|------------|
| **A** Ask | RED ③ 설계 | `/red-test-plan` | `Phase: RED \| Layer: entity \| Track: Logic` |
| **A** Ask | RED ④ 골격 | `/red-skeleton` | 동일 |
| **A** Ask | RED ⑤ 본문 | `/tdd-red` | `Phase: RED` |
| **R** Respond | GREEN | `/green-minimal` | `Phase: GREEN \| Layer: entity \| Track: Logic` |
| **R** Respond | Approval | `/golden-master` | `Phase: GREEN \| …` (구현 변경 없음) |
| **R** Reflect | 스멜 | `/refactor-smell` | `Phase: REFACTOR \| …` |
| **R** Reflect | 안전 리팩터 | `/refactor-safe` | `Phase: REFACTOR \| …` |

**1 RED 묶음 = Test ID 1개.** GREEN도 1묶음씩. REFACTOR는 Safe 스멜 1건씩.

---

## 권장 루프 (Logic Track)

```
/red-test-plan
  → /red-skeleton
  → /tdd-red          # pytest FAILED
  → /green-minimal    # pytest PASS (1묶음)
  → /golden-master    # matched
  → (다음 ID 반복)
  → /refactor-smell
  → /refactor-safe    # 1스멜씩
```

**RED 묶음 기본 순서:** T-LOGIC-003 (김민수 fail) → T-LOGIC-001 (incomplete) → T-LOGIC-002 (pass)

---

## 도메인 요약

- 4×4 격자, `0`=빈칸, 완성 시 1~16 각 1회, `MAGIC=34`
- 10선: R1~R4, C1~C4, D1, D2
- 0 포함 선 → 검산 불가
- API: `validate_lines(grid) -> {status, failed_lines}`
  - `pass` | `fail` | `incomplete`
  - 8선-only 완료 **금지** → `incomplete`

---

## ECB · 금지 (전 Phase 공통)

| 항목 | 규칙 |
|------|------|
| E001~E005 | MagicSquare, Cell, SolveResult, GridUI, InputHandler/ResultDisplay — emit·raise·return **금지** |
| Entity | boundary/control import **금지** |
| Logic Track | Domain Mock **금지** |
| TDD | skip, xfail, assert 완화, try/except로 실패 숨기기 **금지** |
| Git | `commit`/`push` — 사용자 명시 요청 시만 |
| 범위 밖 | Solver, ECB 클래스 전체, Hook·Automation·Canvas |

---

## Phase 첫 줄 규칙

- RED Command: `Phase: RED | Layer: entity | Track: Logic`
- GREEN Command: `Phase: GREEN | Layer: entity | Track: Logic`
- REFACTOR Command: `Phase: REFACTOR | Layer: entity | Track: Logic`
- 레거시 `/tdd-red`: `Phase: RED` (첫 줄만)

**Track A:** `Layer: boundary` 로만 교체하면 동일 Skill·Command 재사용.

---

## 파일 맵

| 계층 | 경로 |
|------|------|
| Entity | `src/entity.py`, `src/constants.py` |
| Control | `src/validate_lines.py` |
| Boundary | `tests/test_validate_lines.py` |
| Golden | `tests/_approval.py`, `tests/golden/*.approved.txt` |

---

## Command 경로

- `.cursor/commands/red-test-plan.md`
- `.cursor/commands/red-skeleton.md`
- `.cursor/commands/tdd-red.md`
- `.cursor/commands/green-minimal.md`
- `.cursor/commands/golden-master.md`
- `.cursor/commands/refactor-smell.md`
- `.cursor/commands/refactor-safe.md`

문서 Export: `.cursor/skills/magic-square-docs/SKILL.md`
