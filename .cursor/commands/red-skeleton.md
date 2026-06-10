# RED Skeleton — ARRR A단계 (Ask = RED ④)

`/red-test-plan` 산출물을 바탕으로 **RED 묶음 1개**의 테스트 **골격만** `tests/`에 추가한다.  
AAA 본문·fixture 값은 `/tdd-red` 에 맡긴다.

---

## 호출 방법

```
/red-skeleton
```

- **추가 인자·추가 질문 없이** `/red-skeleton` 만으로 동작한다.
- 대상 Test ID·함수명·파일 경로는 `/red-test-plan`·채팅·Report에서 **자동 추출**한다.

---

## Phase 선언 (필수)

답변 **첫 줄**은 반드시:

```
Phase: RED | Layer: entity | Track: Logic
```

| 필드 | 값 | 기본 |
|------|-----|------|
| `Phase` | `RED` | 고정 |
| `Layer` | `entity` \| `boundary` | `entity` |
| `Track` | `Logic` \| `UI` | `Logic` |

> **Track A (Boundary):** `Layer: boundary` 로만 바꾸면 재사용.

---

## 전제 조건

| # | 조건 |
|---|------|
| 1 | `/red-test-plan` 완료 또는 동등 C2C·플랜이 채팅·Report에 존재 |
| 2 | 이번 RED 묶음 Test ID가 플랜에 정의됨 |
| 3 | 해당 Test ID 테스트가 **아직 없음** (있으면 다음 미작성 ID로 자동 진행) |

---

## 절차 (순서 고정)

| # | 단계 | 내용 |
|---|------|------|
| 1 | **ID 확정** | RED 묶음 순서상 **다음 Test ID 1개** 자동 선택 (기본: T-LOGIC-003 → 001 → 002) |
| 2 | **골격 추가** | `tests/test_validate_lines.py`에 `def test_<이름>():` + `# Test ID: T-LOGIC-00N` 주석 + `pytest.fail("RED skeleton T-LOGIC-00N")` |
| 3 | **수집 확인** | `pytest --collect-only` 로 신규 1건 수집 (실행은 `/tdd-red`) |
| 4 | **범위 점검** | `src/` 미변경, 기존 테스트 assert 미변경 |

---

## 골격 템플릿

```python
def test_kim_minsu_rows_cols_34_diagonals_31_returns_fail():
  # Test ID: T-LOGIC-003 | FR-3 / SC-3
  pytest.fail("RED skeleton T-LOGIC-003")
```

- 함수명은 Given/Then을 반영한 **snake_case** (`/red-test-plan` 블록 3·C2C에서 유도).
- Arrange·Act·Assert **본문은 넣지 않는다** (`/tdd-red` 범위).
- `import pytest` 가 없으면 파일 상단에 추가.

---

## 수정 범위

| 허용 | 금지 |
|------|------|
| `tests/test_validate_lines.py` — 함수 1개·주석·import | `src/` 전체 |
| `tests/conftest.py` — **빈 fixture 선언만** (본문·값 없음) | AAA assert·격자 리터럴 (tdd-red) |
| | Test ID **2개 이상** 동시 추가 |
| | assert 완화·skip·xfail |
| | `git commit` (사용자 요청 전) |

---

## Test ID ↔ 골격 매핑 (기본)

| Test ID | 함수명 (예) | pytest.fail 메시지 |
|---------|-------------|-------------------|
| T-LOGIC-003 | `test_kim_minsu_rows_cols_34_diagonals_31_returns_fail` | `RED skeleton T-LOGIC-003` |
| T-LOGIC-001 | `test_rows_cols_ok_diagonals_not_checked_returns_incomplete` | `RED skeleton T-LOGIC-001` |
| T-LOGIC-002 | `test_pass_grid_all_ten_lines_34_returns_pass` | `RED skeleton T-LOGIC-002` |

---

## 보고 형식 (완료 후)

```
## RED Skeleton 보고

- **Test ID:** T-LOGIC-00N
- **추가 함수:** `test_<이름>` — 골격만
- **수집:** 1건 추가 (전체 N건)
- **다음:** `/tdd-red` — AAA·fixture·pytest FAILED
```

답변 **마지막 줄**:

```
/tdd-red 으로 넘길 준비됐다
```

---

## 금지 요약

- `src/` 수정
- 골격에 완성 assert·격자 값
- 플랜 외 Test ID 동시 추가
- 사용자 재질문

---

## 참조

- `.cursorrules`, `docs/PRD.md`
- `.cursor/commands/red-test-plan.md`, `.cursor/commands/tdd-red.md`
- `.cursor/skills/magic-square-tdd/SKILL.md`
