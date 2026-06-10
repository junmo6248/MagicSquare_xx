# GREEN Minimal — ARRR R단계 (Respond = GREEN)

**RED 1묶음당 최소 구현**만 `src/`에 추가한다.  
**1커밋 = 1 RED 묶음** (커밋은 사용자 요청 시에만).

---

## 호출 방법

```
/green-minimal
```

- **추가 인자·추가 질문 없이** `/green-minimal` 만으로 동작한다.
- 대상 Test ID는 채팅·최근 RED 보고·**첫 FAILED 테스트**에서 **자동 선택**한다.

---

## Phase 선언 (필수)

답변 **첫 줄**은 반드시:

```
Phase: GREEN | Layer: entity | Track: Logic
```

| 필드 | 값 | 기본 |
|------|-----|------|
| `Phase` | `GREEN` | 고정 |
| `Layer` | `entity` \| `boundary` | `entity` |
| `Track` | `Logic` \| `UI` | `Logic` |

> **Track A (Boundary):** `Layer: boundary` 로만 바꾸면 재사용.

---

## 절차 (순서 고정)

| # | 단계 | 내용 |
|---|------|------|
| 1 | **RED 재확인** | 대상 Test ID가 **의도한 이유로 FAILED** 인지 `pytest` 확인. PASS면 중단·보고. |
| 2 | **`src/` 최소 구현** | **이번 RED 묶음 1개**만 통과시키는 최소 코드. |
| 3 | **테스트 정리** | `pytest.fail`·플레이스홀더 제거. AAA assert **미변경**. |
| 4 | **PASS 확인** | 단일 테스트 PASS → 파일 전체 회귀 확인. |

---

## 수정 범위

| 허용 | 금지 |
|------|------|
| `src/validate_lines.py` (최소 구현) | 이번 묶음 **외** Test ID 동시 해결 |
| `src/constants.py` — 상수 SSOT (없으면 생성) | REFACTOR |
| `src/entity.py` — constants 정렬 시 재export | assert 완화·skip·xfail |
| `tests/` — `pytest.fail` 제거만 | E001~E005 raise/return/emit |
| | `git commit` (사용자 요청 전) |

---

## 상수 · 하드코딩

- 매직넘버·리터럴 상수 금지 → **`src/constants.py` SSOT**.
- `34`, `status` 문자열, 선 ID는 constants(또는 entity 경유)만 참조.
- Control 안에 격자 하드코딩 금지.

---

## ECB · 의존 방향

| 규칙 | 내용 |
|------|------|
| **Entity** | `boundary`·`control` import **금지** |
| **Control** | `entity`·`constants` 만 import |
| **E001~E005** | raise / return / 인스턴스 생성 **금지** |

---

## 구현 힌트 (묶음별 · 자동 ID에 맞게 1개만 적용)

| Test ID | 최소 GREEN 방향 |
|---------|-----------------|
| T-LOGIC-003 | 검산 가능 선 합 ≠ `MAGIC` → `fail`, `failed_lines` |
| T-LOGIC-001 | 8선만 34·대각 미검산 → `incomplete`, `failed_lines []` |
| T-LOGIC-002 / pass | 10선=34 → `pass`, `failed_lines []` |

0 포함 선은 **검산 불가** (`.cursorrules`).

---

## pytest 명령

**단일 테스트**

```bash
python -m pytest tests/test_validate_lines.py::test_kim_minsu_rows_cols_34_diagonals_31_returns_fail -v
```

**파일 전체 (회귀)**

```bash
python -m pytest tests/test_validate_lines.py -v
```

회귀 실패 시 **즉시 수정** 후 재실행.

---

## 보고 형식 (완료 후)

```
## GREEN 보고

- **PASS Test ID:** T-LOGIC-00N — `test_<함수명>`
- **변경 파일:** `src/validate_lines.py`, …
- **최소 구현 요약:** <한 줄>
- **pytest (단일):** PASSED
- **pytest (전체):** <N passed> — 회귀 시 수정 내역
- **다음:** `/golden-master` 또는 다음 RED 묶음
```

답변 **마지막 줄**:

```
/golden-master 으로 넘길 준비됐다
```

---

## Git

- 사용자 **명시 요청 시만** `git commit`.
- 메시지 초안: `green: T-LOGIC-003 김민수 fail 최소 구현`
- **1커밋 = 1 RED 묶음**.

---

## 참조

- `.cursorrules`, `docs/PRD.md`
- `.cursor/commands/red-test-plan.md`, `.cursor/commands/tdd-red.md`
- `.cursor/skills/magic-square-tdd/SKILL.md`
