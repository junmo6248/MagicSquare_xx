# MagicSquare_xx — Product Requirements Document (PRD)

| 항목 | 내용 |
|------|------|
| 프로젝트 | MagicSquare — 4×4 마방진 (ECB 설계 실습) |
| 워크북 ID | MagicSquare_xx |
| 문서 버전 | 1.0 |
| 작성일 | 2026-06-10 |
| SSOT 우선순위 | 본 문서 → `.cursorrules` → `Report/` |

---

## 1. 배경 · 문제 정의

### 1.1 프로젝트 맥락

4×4 마방진은 행·열·대각선의 합이 동일한 배열이다. 실습 과제는 1~16을 쓰는 4×4 격자에서 **빈 칸 2개**의 위치와 값을 찾아 채우며, 목표 합(마법상수)은 **34**이다.

본 프로젝트는 OO 설계 실습(ECB 패턴)과 Cursor **Rule · Command · Skill · Test Loop** 8계층 실습의 일환이다. Mom Test로 수집한 **진짜 문제**를 코드·규칙·테스트로 옮긴다.

### 1.2 Mom Test — 진짜 문제 (시뮬레이션)

| 항목 | 내용 |
|------|------|
| **페르소나** | 프로그래밍 수업(OO 설계 실습) 2학년 — 김민수(가명, **시뮬레이션**) |
| **진짜 문제** | 빈 칸 2개를 채운 뒤 행·열만 맞으면 완료라고 판단했지만, 보고서 작성 중 대각선을 처음 검산했을 때 틀림을 알게 되어, 이미 25~40분을 쓴 뒤 처음부터 다시 풀게 되는 일이 반복된다. |
| **증거 ①** | "행 네 개랑 열 네 개 합이 전부 34인지 확인했을 때 '됐다'고 느꼈어요." |
| **증거 ②** | "풀 때는 행·열만 맞추면 된다고 생각했고, 대각선은 보고서 쓸 때 처음 검산했어요." |
| **증거 ③** | "그때 시계 보니 과제 시작한 지 40분 넘었더라고요." |

> ⚠️ Mom Test 데이터는 **시뮬레이션**이다. 실제 사용자 경험과 혼합하지 않는다.

### 1.3 주제 (솔루션 최소화)

> 부분 마방진 과제에서 행·열만 검산한 채 '맞았다'고 판정하고, 대각선 오류는 보고서 단계에서야 발견해 25~40분을 잃는 패턴을 줄인다.

---

## 2. 목표 · 비목표

### 2.1 목표 (Goal)

| # | 목표 |
|---|------|
| G-1 | **"완료" 판정 전** 실제로 검산한 선(8선 vs 10선)을 드러내어, 대각선 누락을 **풀이·검증 단계**에서 잡는다. |
| G-2 | Rule·Command·Test Loop로 Mom Test 증거 3줄과 **검증 가능한 계약**을 연결한다. |
| G-3 | TDD(ARRR)로 `validate_lines` Control을 **RED → GREEN → REFACTOR** 순으로 구현한다. |

### 2.2 비목표 (Non-Goals)

| # | 하지 않을 것 | 이유 |
|---|-------------|------|
| NG-1 | 4×4 마방진 **자동 검증 앱** 전체 | 표면 문제 (Mom Test 위반) |
| NG-2 | **Solver** — 빈칸·대각선을 자동으로 맞춰 주는 기능 | 기능 요구 = 진짜 문제 회피 |
| NG-3 | **ECB 클래스 전체** 구현 (E001~E005) | 별도 STEP·트랙 |
| NG-4 | Hook · Automation · Canvas | 세션 범위 초과 |
| NG-5 | Mom Test 시뮬레이션과 실제 경험 **혼합** | 데이터 오염 |

---

## 3. 사용자 · 이해관계자

| 역할 | 설명 |
|------|------|
| **실습자** | Mom Test → Rule/Command/Skill/Test Loop를 구축하는 학습자 |
| **페르소나 (김민수)** | 8선만 검산하고 완료 착각하는 학생 — 회귀 시나리오 기준 |
| **에이전트 (Cursor)** | `.cursorrules`·Command·Skill에 따라 TDD Phase를 수행 |

---

## 4. 기능 요구사항 (FR)

Mom Test 성공 기준 SC-1~3과 1:1 대응한다.

### FR-1 — 8선-only 완료 금지 (SC-1)

| 항목 | 내용 |
|------|------|
| **요구** | 행·열 **8선만** 합=34인 상태에서 **"완료"(pass)를 허용하지 않는다.** 대각선 2선(D1, D2)이 미검산 또는 미충족이면 **미완료**로 판정한다. |
| **API** | `status: "incomplete"`, `failed_lines: []` |
| **연결 증거** | ① 행·열만 34일 때 '됐다'고 느낌 |
| **Test ID** | T-LOGIC-001 |

**수용 조건**

- 행 R1~R4·열 C1~C4 모두 검산 가능하고 합=34
- 대각 D1 또는 D2에 `0`(빈칸)이 있거나, 검산 가능하나 합≠34
- → `incomplete`, `failed_lines`는 빈 배열 (아직 실패 선으로 확정하지 않음)

---

### FR-2 — 10선 검산·API 계약 (SC-2)

| 항목 | 내용 |
|------|------|
| **요구** | 풀이·검증 단계에서 **10선(행4+열4+대각2)** 을 검산 대상으로 고정한다. 반환값에 **검산 결과**(`status`, `failed_lines`)를 명시한다. |
| **선 ID** | `R1`~`R4`, `C1`~`C4`, `D1`(↘), `D2`(↙) — `entity.LINE_IDS` 와 동일 |
| **연결 증거** | ② 대각선은 보고서가 아니라 풀이 단계에서 검산 |
| **Test ID** | T-LOGIC-002 |

**수용 조건**

- `validate_lines(grid)` 반환 dict 키: `status`, `failed_lines`
- `status` 값: `"pass"` \| `"fail"` \| `"incomplete"` 만 허용
- `failed_lines`: 선 ID 문자열 목록. `pass`·`incomplete` 시 `[]`
- 10선 모두 검산 가능하고 합=34 → `pass`

---

### FR-3 — 김민수 회귀·조기 실패 (SC-3)

| 항목 | 내용 |
|------|------|
| **요구** | 행·열 8선=34이나 대각선 합이 34가 아닌 **김민수 격자**에서 **조기 fail** 한다. 10선=34인 격자에서만 pass 한다. |
| **연결 증거** | ③ 25~40분 손실 방지 |
| **Test ID** | T-LOGIC-003 |

**수용 조건**

- 김민수 격자: 행·열 8선=34, D1=31, D2=31
- → `status: "fail"`, `failed_lines`에 `D1`, `D2` 포함
- `PASS_GRID`(10선=34) → `status: "pass"`, `failed_lines: []`

---

## 5. 도메인 규칙 (Entity)

| 규칙 ID | 규칙 |
|---------|------|
| E-DOM-01 | 격자 크기: **4×4** |
| E-DOM-02 | 셀 값: `0`(빈칸) 또는 `1`~`16`. 완성 격자는 1~16 **각 1회** (회귀 격자는 학생 오류로 중복 허용 가능) |
| E-DOM-03 | 마법상수 **MAGIC = 34** |
| E-DOM-04 | **10선**: 행 R1~R4, 열 C1~C4, 대각 D1·D2 |
| E-DOM-05 | **선 합**: 해당 선의 모든 칸이 `0`이 **아닐 때만** 계산. `0`이 하나라도 있으면 그 선은 **검산 불가** |
| E-DOM-06 | 판정 우선순위: 검산 가능 선 중 합≠34 → `fail` > 8선-only·대각 미충족 → `incomplete` > 10선=34 → `pass` |

### 5.1 상수 · 참조 격자 (`src/entity.py`)

| 이름 | 용도 |
|------|------|
| `MAGIC`, `BLANK`, `GRID_SIZE`, `CELL_MIN`, `CELL_MAX` | 도메인 상수 |
| `LINE_IDS`, `LINE_INDEXES` | 10선 ID·좌표 |
| `PASS_GRID` | 10선 통과 회귀 기준 |

**김민수 회귀 격자** (`tests/` fixture, RED에서 고정):

```python
KIM_MINSU_GRID = [
    [1, 4, 16, 13],
    [16, 6, 8, 4],
    [16, 9, 8, 1],
    [1, 15, 2, 16],
]
# 행·열 8선=34, D1=31, D2=31
```

**8선-only 예시** (대각에 `0`):

```python
[
    [16, 3, 2, 13],
    [5, 10, 11, 8],
    [9, 6, 7, 12],
    [4, 15, 14, 0],
]
```

---

## 6. Control API

### 6.1 시그니처

```python
def validate_lines(grid: list[list[int]]) -> ValidateResult

class ValidateResult(TypedDict):
    status: Literal["pass", "fail", "incomplete"]
    failed_lines: list[str]
```

- 구현 위치: `src/validate_lines.py`
- Control은 **Entity 규칙만** 사용. UI·입력 파싱은 Boundary.

### 6.2 판정표

| status | 조건 | failed_lines |
|--------|------|--------------|
| `pass` | 10선 모두 검산 가능하고 합=34 | `[]` |
| `fail` | 검산 가능한 선 중 하나 이상 합≠34 | 합≠34인 선 ID 목록 |
| `incomplete` | `fail` 아님, 행·열만 34이고 대각 미검산/미충족 | `[]` |

---

## 7. Boundary · 테스트

| 항목 | 규칙 |
|------|------|
| 테스트 파일 | `tests/test_validate_lines.py` |
| 격자 표현 | `list[list[int]]` 리터럴 |
| import | `entity`, `validate_lines` |
| 완료 판정 전 | 검산 선 목록(행4·열4·대각2)을 테스트로 **고정** |
| pytest | `python -m pytest tests/test_validate_lines.py -v` |
| 설정 | `pyproject.toml` — `testpaths`, `pythonpath` |

### 7.1 Test ID · RED 묶음 순서

| Test ID | FR | 시나리오 | 기대 status | failed_lines |
|---------|-----|----------|-------------|--------------|
| T-LOGIC-003 | FR-3 | 김민수 격자 | `fail` | `D1`, `D2` |
| T-LOGIC-001 | FR-1 | 8선-only (대각 `0`) | `incomplete` | `[]` |
| T-LOGIC-002 | FR-2 | `PASS_GRID` | `pass` | `[]` |

**1 RED 묶음 = Test ID 1개.** GREEN·커밋도 1묶음 단위.

### 7.2 Golden Master (Approval Test)

GREEN PASS 후 `/golden-master`로 연결.

| 항목 | 규칙 |
|------|------|
| 헬퍼 | `tests/_approval.py` — `assert_matches_golden` |
| 기준 파일 | `tests/golden/{id}.approved.txt` (예: `t-logic-003`) |
| 갱신 | `UPDATE_GOLDEN=1` 로만 생성·갱신. **수동 편집 금지** |
| 포맷 1행 | `pass` \| `fail` \| `incomplete` |
| 포맷 2행 | int[6] 1-index — R1=1…D2=10, 실패 선 인덱스, 없으면 `0` 패딩 |

**예 — T-LOGIC-003**

```
fail
9,10,0,0,0,0
```

---

## 8. 아키텍처 (ECB)

### 8.1 현재 범위 (구현·테스트)

| 계층 | 경로 | 책임 |
|------|------|------|
| **Entity** | `src/entity.py`, `src/constants.py`(GREEN 시) | 상수, 선 정의, `PASS_GRID` |
| **Control** | `src/validate_lines.py` | `validate_lines` — 10선 검증·판정 |
| **Boundary** | `tests/test_validate_lines.py` | 계약 테스트, fixture, golden |

### 8.2 의존 방향

```
Boundary → Control → Entity / constants
Entity ↛ Control, Boundary
```

### 8.3 미래 ECB 후보 (범위 밖 · 참고만)

| ID | 클래스 | 계층 |
|----|--------|------|
| E001 | `MagicSquare` | Entity |
| E002 | `Cell` | Entity |
| E003 | `SolveResult` | Entity |
| E004 | `GridUI` | Boundary |
| E005 | `InputHandler`, `ResultDisplay` | Boundary |

**현재 세션:** E001~E005 **emit·raise·return 금지.**

---

## 9. TDD · ARRR 워크플로

### 9.1 Phase 규칙

| Phase | 수정 범위 | 완료 조건 |
|-------|-----------|-----------|
| **RED** | `tests/` 만 | pytest **FAILED** (의도적) |
| **GREEN** | `src/` 최소 구현 | 대상 Test ID **PASSED** |
| **REFACTOR** | `src/` 구조 (동작 불변) | pytest·golden 회귀 없음 |

**금지:** assert 완화, `skip`, `xfail`, try/except로 실패 숨기기, RED 중 `src/` 수정.

### 9.2 ARRR ↔ Command

| ARRR | Command |
|------|---------|
| **A** Ask — 설계 | `/red-test-plan` |
| **A** Ask — 골격 | `/red-skeleton` |
| **A** Ask — RED 본문 | `/tdd-red` |
| **R** Respond — GREEN | `/green-minimal` |
| **R** Respond — Golden | `/golden-master` |
| **R** Reflect — 스멜 | `/refactor-smell` |
| **R** Reflect — 안전 리팩터 | `/refactor-safe` |
| Export | `/export-session` |

### 9.3 Cursor 산출물

| 계층 | 경로 |
|------|------|
| Rule | `.cursorrules` |
| Command | `.cursor/commands/*.md` |
| Skill | `.cursor/skills/magic-square-tdd/`, `magic-square-docs/` |
| Report / Transcript | `Report/`, `Prompting/` |

---

## 10. 품질 · 제약

| # | 제약 |
|---|------|
| Q-1 | 매직넘버 금지 — `src/constants.py` SSOT (GREEN 이후) |
| Q-2 | Logic Track: Domain Mock 금지 |
| Q-3 | `git commit` / `git push` — 사용자 명시 요청 시만 |
| Q-4 | 사용자-facing 설명·주석·커밋 메시지: **한국어** |
| Q-5 | Phase 답변 첫 줄: `Phase: RED` \| `GREEN` \| `REFACTOR` (+ Layer, Track) |

---

## 11. 현재 구현 상태 (2026-06-10)

| 항목 | 상태 |
|------|------|
| `.cursorrules`, Command, Skill | ✅ |
| `entity.py`, `validate_lines` 시그니처 | ✅ |
| `validate_lines` 구현 (GREEN) | ⬜ 미착수 |
| RED 테스트 본문 | ⬜ 미착수 |
| Golden Master | ⬜ 미착수 |
| FR-1~3 검증 | ⬜ Test Loop 대기 |

---

## 12. 참조 문서

| 문서 | 경로 |
|------|------|
| Rule (런타임 SSOT) | `.cursorrules` |
| 워크북 · SC 정의 | `Report/03.MagicSquare_xx-세션3-워크북.md` |
| 하네스 보고 | `Report/04.MagicSquare_xx-세션3-하네스-보고서.md` |
| Mom Test (시뮬레이션) | `Report/02.MagicSquare_xx-MomTest-역할분리-보고서.md` |
| TDD Skill | `.cursor/skills/magic-square-tdd/SKILL.md` |
| Docs Skill | `.cursor/skills/magic-square-docs/SKILL.md` |

---

*본 PRD는 MagicSquare_xx 저장소 산출물을 통합한 요구사항 단일 출처(SSOT)이다. 충돌 시 본 문서와 `.cursorrules`를 우선하고, Mom Test·시뮬레이션 라벨을 유지한다.*
