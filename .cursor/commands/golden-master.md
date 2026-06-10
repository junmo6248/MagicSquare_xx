# Golden Master — Approval Test 구축·검증

**GREEN PASS 직후** 대상 Test ID에 Golden Master를 연결·검증한다.  
`src/` 동작 변경 없이 **출력 스냅샷** 일치를 확인한다.

---

## 호출 방법

```
/golden-master
```

- **추가 인자·추가 질문 없이** `/golden-master` 만으로 동작한다.
- 대상 Test ID는 **방금 PASS한 테스트**·GREEN 보고에서 **자동 선택**한다.

---

## Phase 선언 (필수)

답변 **첫 줄**은 반드시:

```
Phase: GREEN | Layer: entity | Track: Logic
```

(GREEN 후속 · golden 연결 단계. 구현 변경 없음.)

---

## 전제 조건

| # | 조건 |
|---|------|
| 1 | 대상 Test ID **`pytest` PASS** |
| 2 | `/green-minimal` 완료 또는 동등 GREEN 보고 |
| 3 | `src/` **동작 변경 금지** |

미충족 시 중단하고 PASS 확보를 안내한다.

---

## 절차 (순서 고정)

| # | 단계 | 작업 |
|---|------|------|
| 1 | `tests/_approval.py`에 `assert_matches_golden` 없으면 **생성** |
| 2 | `tests/golden/{id}.approved.txt` 연결 (`T-LOGIC-003` → `t-logic-003`) |
| 3 | `UPDATE_GOLDEN=1` pytest → 기준 파일 **자동 생성** |
| 4 | `UPDATE_GOLDEN` 없이 재실행 → **matched** 확인 |

---

## Golden 파일 포맷 (고정)

| 줄 | 필드 | 형식 |
|----|------|------|
| 1 | 에러 코드 | `pass` \| `fail` \| `incomplete` |
| 2 | int[6] 1-index | 쉼표 구분 6정수. 실패 선 1-index (R1=1…D2=10), 없으면 `0` 패딩 |

**예 — T-LOGIC-003**

```
fail
9,10,0,0,0,0
```

- **수동 편집으로 통과 우회 금지.** 갱신은 `UPDATE_GOLDEN=1` 만.

---

## `assert_matches_golden` 계약

```python
def assert_matches_golden(test_id: str, actual: str) -> None:
    path = GOLDEN_DIR / f"{test_id}.approved.txt"
    if os.environ.get("UPDATE_GOLDEN") == "1":
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(actual, encoding="utf-8")
        return
    expected = path.read_text(encoding="utf-8")
    assert actual == expected, f"golden mismatch: {path}\n..."
```

---

## pytest 명령

**기준 생성**

```bash
$env:UPDATE_GOLDEN=1; python -m pytest tests/test_validate_lines.py::test_kim_minsu_rows_cols_34_diagonals_31_returns_fail -v
```

**matched 확인**

```bash
python -m pytest tests/test_validate_lines.py::test_kim_minsu_rows_cols_34_diagonals_31_returns_fail -v
```

---

## 수정 범위

| 허용 | 금지 |
|------|------|
| `tests/_approval.py`, `tests/golden/*.approved.txt` (UPDATE_GOLDEN=1) | golden **수동 편집** |
| 테스트에 golden assert **추가** (기존 AAA 유지) | `src/` 동작 변경 |
| `format_validate_golden` (`tests/`) | skip·xfail·assert 완화 |

---

## 보고 형식 (완료 후)

```
## Golden Master 보고

- **Test ID:** T-LOGIC-00N
- **golden 경로:** `tests/golden/t-logic-00n.approved.txt`
- **matched:** ✅ / ❌
- **diff 요약:** <없음 | 1행 | 2행 int[6] — expected … / actual …>
- **pytest (UPDATE_GOLDEN=1):** PASSED
- **pytest (matched):** PASSED / FAILED
- **다음:** 다음 RED 묶음 또는 `/refactor-smell`
```

답변 **마지막 줄** (전체 Test ID golden 완료 전):

```
다음 RED 묶음 또는 /refactor-smell
```

---

## 참조

- `.cursorrules`, `docs/PRD.md`
- `.cursor/commands/green-minimal.md`
- `.cursor/skills/magic-square-tdd/SKILL.md`
