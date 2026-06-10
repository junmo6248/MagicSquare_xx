# MagicSquare_xx

4×4 부분 마방진(빈칸 2개, 합 34) 과제에서 **행·열만 맞으면 완료**라고 착각하는 패턴을 줄이기 위한 ECB 설계·TDD 실습 프로젝트입니다.

Mom Test로 정의한 진짜 문제를 Cursor **Rule · Command · Skill · Test Loop**와 Python 테스트로 옮깁니다.

> 상세 요구사항: [`docs/PRD.md`](docs/PRD.md)

---

## 배경

프로그래밍 수업 학생(김민수, **시뮬레이션**)은 행·열 8선만 34로 맞춘 뒤 완료했다고 느꼈지만, 보고서 작성 중 대각선을 처음 검산하며 오류를 발견하고 25~40분을 잃었습니다.

본 프로젝트는 **10선(행4 + 열4 + 대각2)** 검산을 풀이 단계로 당기고, 8선-only 상태에서는 완료(`pass`)를 허용하지 않습니다.

---

## 핵심 API

```python
from validate_lines import validate_lines

result = validate_lines(grid)  # grid: list[list[int]], 4×4
# result["status"]       → "pass" | "fail" | "incomplete"
# result["failed_lines"] → 예: ["D1", "D2"]  (pass·incomplete 시 [])
```

| status | 의미 |
|--------|------|
| `pass` | 10선 모두 검산 가능하고 합=34 |
| `fail` | 검산 가능한 선 중 합≠34 |
| `incomplete` | 행·열만 34, 대각 미검산/미충족 (8선-only 완료 **금지**) |

**도메인:** `0`=빈칸, `MAGIC=34`, 선 ID `R1`~`R4` · `C1`~`C4` · `D1` · `D2`.  
`0`이 포함된 선은 검산하지 않습니다.

---

## 저장소 구조

```
MagicSquare_xx/
├── docs/PRD.md              # 요구사항 SSOT
├── .cursorrules             # Entity·Control·Boundary·TDD 규칙
├── .cursor/
│   ├── commands/            # ARRR TDD 슬래시 명령
│   └── skills/              # TDD·문서 Skill
├── src/
│   ├── entity.py            # 상수, 10선 정의, PASS_GRID
│   └── validate_lines.py    # Control — validate_lines
├── tests/
│   └── test_validate_lines.py
├── Report/                  # 세션 보고서
└── Prompting/               # Export Transcript
```

**ECB (현재 범위)**

| 계층 | 역할 |
|------|------|
| Entity | 도메인 상수·선 정의 |
| Control | `validate_lines` — 10선 검증·판정 |
| Boundary | pytest 계약 테스트 |

---

## 시작하기

### 요구 사항

- Python 3.x
- pytest

### 테스트 실행

```bash
python -m pytest tests/test_validate_lines.py -v
```

`pyproject.toml`에서 `testpaths`·`pythonpath`가 설정되어 있습니다.

---

## TDD · ARRR 워크플로

Cursor에서 슬래시 명령만으로 Phase를 진행합니다. **1 RED 묶음 = Test ID 1개.**

| 순서 | Command | Phase |
|------|---------|-------|
| 1 | `/red-test-plan` | RED — C2C·테스트 플랜 (코드 없음) |
| 2 | `/red-skeleton` | RED — 테스트 골격 |
| 3 | `/tdd-red` | RED — AAA·pytest FAILED |
| 4 | `/green-minimal` | GREEN — 최소 구현 |
| 5 | `/golden-master` | GREEN — Approval Test |
| 6 | `/refactor-smell` → `/refactor-safe` | REFACTOR |
| — | `/export-session` | Report + Transcript Export |

**RED 묶음 기본 순서**

| Test ID | 시나리오 | 기대 |
|---------|----------|------|
| T-LOGIC-003 | 김민수 격자 (행·열=34, 대각=31) | `fail`, `D1`·`D2` |
| T-LOGIC-001 | 8선-only (대각에 `0`) | `incomplete` |
| T-LOGIC-002 | `PASS_GRID` | `pass` |

Phase 규칙: RED는 `tests/`만, GREEN은 `src/` 최소 구현, assert 완화·skip·xfail 금지.

---

## 범위

### 하는 것

- `validate_lines` Control TDD
- 10선 검산·완료 판정 규칙 (`.cursorrules`)
- Mom Test SC-1~3 ↔ FR-1~3 검증

### 하지 않는 것

- 마방진 **Solver** (자동 채우기)
- ECB 클래스 전체 (`MagicSquare`, `GridUI` 등)
- Hook · Automation · Canvas

---

## 현재 상태

| 항목 | 상태 |
|------|------|
| Rule, Command, Skill, PRD | ✅ |
| Entity·Control 시그니처·하네스 | ✅ |
| `validate_lines` 구현·RED 테스트 | ⬜ 진행 예정 |

---

## 문서

| 문서 | 설명 |
|------|------|
| [`docs/PRD.md`](docs/PRD.md) | 기능 요구(FR)·API·테스트·ARRR SSOT |
| [`.cursorrules`](.cursorrules) | 런타임 도메인·TDD 규칙 |
| [`Report/03.MagicSquare_xx-세션3-워크북.md`](Report/03.MagicSquare_xx-세션3-워크북.md) | Mom Test·성공 기준 |
| [`Report/04.MagicSquare_xx-세션3-하네스-보고서.md`](Report/04.MagicSquare_xx-세션3-하네스-보고서.md) | 하네스·API 계약 |
| [`.cursor/skills/magic-square-tdd/SKILL.md`](.cursor/skills/magic-square-tdd/SKILL.md) | TDD Skill |

---

## 라이선스 · 기여

교육용 실습 워크북(`MagicSquare_xx`)입니다. Mom Test 데이터는 **시뮬레이션**이며 실제 사용자 경험과 혼합하지 않습니다.
