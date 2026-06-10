# RED Test Plan — ARRR A단계 (Ask = RED ③)

**C2C 설계표·테스트 플랜만** 작성한다. 코드·테스트 파일은 생성하지 않는다.  
다음 단계 `/red-skeleton` 에 넘길 **RED 설계 산출물**을 만든다.

---

## 호출 방법

```
/red-test-plan
```

- **추가 인자·추가 질문 없이** `/red-test-plan` 만으로 동작한다.
- 세션 주제·Test ID·FR 매핑은 SSOT에서 **자동 추출**한다.

---

## Phase 선언 (필수)

답변 **첫 줄**은 반드시:

```
Phase: RED | Layer: entity | Track: Logic
```

| 필드 | 값 | 기본 (이 프로젝트) |
|------|-----|-------------------|
| `Phase` | `RED` | 고정 |
| `Layer` | `entity` \| `boundary` | `entity` (Control · `validate_lines`) |
| `Track` | `Logic` \| `UI` | `Logic` |

> **Track A (Boundary):** `Layer: boundary` 로만 바꾸면 본 Command를 **그대로 재사용**한다.

---

## SSOT — 자동 추출 우선순위

| 순위 | 소스 | 추출 대상 |
|------|------|-----------|
| 1 | `docs/PRD.md` | FR-n, 성공 기준, API 계약, 범위 밖 |
| 2 | `.cursorrules` | Entity·Control·Boundary·TDD 금지, API 시그니처 |
| 3 | `Report/03.MagicSquare_xx-세션3-워크북.md` | SC-1~3, Mom Test 증거, 8선 vs 10선 |
| 4 | 현재 채팅·최근 Report | 세션 주제, 확정 격자·fixture·진행 Test ID |

`docs/PRD.md` 가 없으면 SC-n 을 FR-n 대용으로 인용하고 출처를 명시한다.

---

## 역할 · 범위

| 허용 | 금지 |
|------|------|
| C2C 설계표 (마크다운 표) | `tests/`·`src/` 파일 생성·수정 |
| Track B 테스트 플랜 표 | GREEN / REFACTOR 작업 |
| ECB·Mock 점검 표 | `@pytest.mark.skip`, `xfail`, assert 완화 |
| pytest 명령·fixture **계획** (코드 아님) | Domain Mock 설계 (Logic Track) |
| | E001~E005 **emit** (코드·스텁·import) |
| | `git commit` (사용자 요청 전) |

---

## 출력 4블록 (필수)

답변 본문은 아래 **4개 블록을 순서대로** 표 형식으로 채운다.  
실제 테스트·구현 코드는 넣지 않는다.

### 블록 1 — C2C (Rule1~3)

| Rule | 내용 |
|------|------|
| **Rule1** | 인용한 FR마다 **To-Do 정확히 1개** |
| **Rule2** | To-Do마다 **Test ID 1개** |
| **Rule3** | Test ID마다 **Given / When / Then** 분리 |

| FR (인용) | To-Do (1개) | Test ID | Given | When | Then |
|-----------|-------------|---------|-------|------|------|
| FR-1 / SC-1: … | … | T-LOGIC-001 | … | … | … |
| FR-2 / SC-2: … | … | T-LOGIC-002 | … | … | … |
| FR-3 / SC-3: … | … | T-LOGIC-003 | … | … | … |

**Test ID:** `T-{TRACK}-{3자리}` — Logic `T-LOGIC-001` …

**Given/When/Then (Logic · `validate_lines`)**

- **Given:** 4×4 `list[list[int]]` (`PASS_GRID`, `KIM_MINSU_GRID`, 8선-only 리터럴 등)
- **When:** `validate_lines(grid)`
- **Then:** `status` (`pass` \| `fail` \| `incomplete`), `failed_lines` (`R1`…`D2`)

---

### 블록 2 — Track B 표 (Logic)

| Test ID | 대상 함수 | Given → Then (요약) | Invariant | Expected RED Failure |
|---------|-----------|---------------------|-----------|----------------------|
| T-LOGIC-001 | `validate_lines` | 8선-only → `incomplete`, `failed_lines=[]` | 8선-only 완료 금지 | `AssertionError` / `NotImplemented` |
| T-LOGIC-002 | `validate_lines` | 10선·API 계약 | `LINE_IDS` 10선 | 계약 미충족 |
| T-LOGIC-003 | `validate_lines` | 김민수 → `fail`, `{"D1","D2"}` | 합≠34 → fail | `status`/`failed_lines` 불일치 |

---

### 블록 3 — 테스트 플랜

| 항목 | 계획 값 |
|------|---------|
| **테스트 파일** | `tests/test_validate_lines.py` |
| **대상 함수** | `validate_lines` (`src/validate_lines.py`) |
| **import** | `entity`: `LINE_IDS`, `MAGIC`, `PASS_GRID` · `validate_lines`: `ValidateResult`, `validate_lines` |
| **conftest** | `kim_minsu_grid`, `eight_line_only_grid` (필요 시 경로·이름만) |
| **pytest** | `python -m pytest tests/test_validate_lines.py -v` |
| **RED 묶음 순서** | 1차 T-LOGIC-003 → 2차 T-LOGIC-001 → 3차 T-LOGIC-002·pass (**한 번에 1 ID**) |

---

### 블록 4 — ECB · Mock 점검

| 항목 | Logic Track | 판정 |
|------|-------------|------|
| Domain Mock | entity·MAGIC Mock **금지** | ❌ |
| E001~E005 emit | 코드·import **금지** | ❌ |
| ECB 클래스 전체 | Solver·Validator 범위 밖 | ❌ |

---

## 완료 한 줄 (필수)

답변 **마지막 줄**:

```
/red-skeleton 으로 넘길 준비됐다
```

---

## 다음 단계

| Command | 역할 |
|---------|------|
| `/red-skeleton` | 테스트 골격 1묶음 추가 |
| `/tdd-red` | AAA 본문·pytest FAILED 확인 |

---

## 참조

- `.cursorrules`, `docs/PRD.md`, `Report/03.MagicSquare_xx-세션3-워크북.md`
- `.cursor/commands/tdd-red.md`, `.cursor/commands/export-session.md`
- `.cursor/skills/magic-square-tdd/SKILL.md`
