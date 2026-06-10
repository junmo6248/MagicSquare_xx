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

## 테스트 플랜

[`docs/PRD.md` §7.1](docs/PRD.md) · Mom Test SC-1~3 ↔ FR-1~3에 대응하는 `validate_lines` RED 설계입니다.  
**1 RED 묶음 = Test ID 1개.** GREEN·커밋도 동일 단위로 진행합니다.

### C2C (FR → Test ID → Given / When / Then)

| FR (인용) | To-Do | Test ID | Given | When | Then |
|-----------|-------|---------|-------|------|------|
| FR-3 / SC-3: 행·열=34·대각≠34 격자에서 조기 fail | 김민수 격자 회귀 | **T-LOGIC-003** | `KIM_MINSU_GRID` — 행·열 8선 합=34, D1=31, D2=31 (모두 검산 가능) | `validate_lines(KIM_MINSU_GRID)` | `status == "fail"`, `failed_lines == ["D1", "D2"]` |
| FR-1 / SC-1: 8선-only 완료 금지 | 대각 미검산·미충족 → incomplete | **T-LOGIC-001** | `EIGHT_LINE_ONLY_GRID` — 행·열 8선=34, 대각에 `0`(검산 불가) | `validate_lines(EIGHT_LINE_ONLY_GRID)` | `status == "incomplete"`, `failed_lines == []` |
| FR-2 / SC-2: 10선 검산·API 계약 | 10선 통과 → pass | **T-LOGIC-002** | `PASS_GRID` (`entity.py`) — 10선 모두 검산 가능·합=34 | `validate_lines(PASS_GRID)` | `status == "pass"`, `failed_lines == []` |

**판정 우선순위 (Entity E-DOM-06):** 검산 가능 선 중 합≠34 → `fail` > 8선-only·대각 미충족 → `incomplete` > 10선=34 → `pass`

### Track B 요약

| Test ID | 대상 | Given → Then (요약) | Invariant | Expected RED Failure |
|---------|------|---------------------|-----------|----------------------|
| T-LOGIC-003 | `validate_lines` | 김민수 → `fail`, `{"D1","D2"}` | 합≠34인 검산 가능 선은 fail | `status`/`failed_lines` 불일치 |
| T-LOGIC-001 | `validate_lines` | 8선-only → `incomplete`, `[]` | 8선-only 완료(pass) 금지 | `pass` 오반환 |
| T-LOGIC-002 | `validate_lines` | `PASS_GRID` → `pass`, `[]` | `LINE_IDS` 10선·API 계약 | 계약 미충족 |

### RED 묶음 순서 · 하네스

| 항목 | 값 |
|------|-----|
| **실행 순서** | 1차 T-LOGIC-003 → 2차 T-LOGIC-001 → 3차 T-LOGIC-002 |
| **테스트 파일** | `tests/test_validate_lines.py` |
| **대상** | `validate_lines` (`src/validate_lines.py`) |
| **import** | `entity`: `LINE_IDS`, `MAGIC`, `PASS_GRID` · `validate_lines`: `ValidateResult`, `validate_lines` |
| **fixture** | `kim_minsu_grid`, `eight_line_only_grid` (`tests/conftest.py` 또는 테스트 모듈 상수) |
| **pytest** | `python -m pytest tests/test_validate_lines.py -v` |

### 참조 격자 (Given)

**김민수 회귀 — `KIM_MINSU_GRID` (T-LOGIC-003)**

```python
KIM_MINSU_GRID = [
    [1, 4, 16, 13],
    [16, 6, 8, 4],
    [16, 9, 8, 1],
    [1, 15, 2, 16],
]
# 행·열 8선=34, D1=31, D2=31
```

**8선-only — `EIGHT_LINE_ONLY_GRID` (T-LOGIC-001)**

```python
EIGHT_LINE_ONLY_GRID = [
    [16, 3, 2, 13],
    [5, 10, 11, 8],
    [9, 6, 7, 12],
    [4, 15, 14, 0],  # 대각에 0 → D1 검산 불가
]
```

**통과 기준 — `PASS_GRID` (T-LOGIC-002)** — `src/entity.py`에 정의, 10선 합=34.

### 완료 판정 전 검산 선 고정

각 Test ID는 아래 10선을 대상으로 판정함을 전제합니다.

| 선 ID | 범위 |
|-------|------|
| R1~R4 | 행 4 |
| C1~C4 | 열 4 |
| D1, D2 | 대각 2 |

`0`이 포함된 선은 검산하지 않습니다 (E-DOM-05).

### Golden Master (GREEN 후)

| Test ID | golden 파일 | 1행 | 2행 (선 인덱스) |
|---------|-------------|-----|-----------------|
| T-LOGIC-003 | `tests/golden/t-logic-003.approved.txt` | `fail` | `9,10,0,0,0,0` (D1=9, D2=10) |

갱신: `UPDATE_GOLDEN=1` 로만. 수동 편집 금지.

### ECB · Mock 점검

| 항목 | Logic Track | 판정 |
|------|-------------|------|
| Domain Mock | `MAGIC`·선 정의 Mock 금지 | ❌ |
| E001~E005 | Solver·GridUI 등 emit 금지 | ❌ |
| assert 완화 | skip·xfail·try/except로 실패 숨기기 금지 | ❌ |

---

## TDD · ARRR 워크플로

Cursor에서 슬래시 명령만으로 Phase를 진행합니다. 테스트 설계는 위 [테스트 플랜](#테스트-플랜)을 SSOT로 사용합니다.

| 순서 | Command | Phase |
|------|---------|-------|
| 1 | `/red-test-plan` | RED — C2C·테스트 플랜 (코드 없음) |
| 2 | `/red-skeleton` | RED — 테스트 골격 |
| 3 | `/tdd-red` | RED — AAA·pytest FAILED |
| 4 | `/green-minimal` | GREEN — 최소 구현 |
| 5 | `/golden-master` | GREEN — Approval Test |
| 6 | `/refactor-smell` → `/refactor-safe` | REFACTOR |
| — | `/export-session` | Report + Transcript Export |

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
