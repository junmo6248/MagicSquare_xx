# TDD RED — `validate_lines`

`validate_lines(grid)`에 대한 **실패하는 테스트만** 추가한다. 구현은 GREEN까지 미룬다.

---

## Phase 선언 (필수)

- 답변 **첫 줄**은 반드시: `Phase: RED`
- 한 번에 **테스트 1개**(또는 동일 행위 1건)만 추가한다.
- RED 완료 조건: `pytest`가 **의도한 이유로** 실패한다.

---

## 수정 범위

| 허용 | 금지 |
|------|------|
| `tests/test_validate_lines.py` | `src/` 전체 (`entity.py`, `validate_lines.py` 등) |
| `tests/` 하위 fixture·헬퍼 (필요 시) | assert 완화·삭제, `@pytest.mark.skip`, `xfail` |
| | `try/except`로 실패 숨기기, `git commit` (사용자 요청 전) |

---

## AAA 절차

각 테스트는 **Arrange → Act → Assert** 순서로 작성한다.

1. **Arrange** — 4×4 격자 `list[list[int]]` 준비. `0`=빈칸, 완성 격자는 1~16.  
   - 통과 기준 격자: `entity.PASS_GRID` 재사용 가능  
   - 김민수 회귀: 행·열 8선=34, D1·D2=31 → `status "fail"`  
   - 8선-only: 행·열만 34, 대각 미충족/미검산 → `status "incomplete"`
2. **Act** — `result = validate_lines(grid)` 호출
3. **Assert** — 반환 dict 계약 검증  
   - 키: `status`, `failed_lines`  
   - `status`: `"pass"` | `"fail"` | `"incomplete"`  
   - `failed_lines`: 선 ID 문자열 목록 (`"R1"`…`"D2"`). pass·incomplete 시 `[]`

---

## pytest 예시

### SC-3 — 김민수 회귀 (fail)

```python
def test_kim_minsu_rows_cols_34_diagonals_31_returns_fail():
    # Arrange — 4×4 리터럴. 행 R1~R4=34, 열 C1~C4=34, D1=31, D2=31 (선 합 검증 후 고정)
    kim_minsu_grid = ...  # list[list[int]]

    # Act
    result = validate_lines(kim_minsu_grid)

    # Assert
    assert result["status"] == "fail"
    assert set(result["failed_lines"]) == {"D1", "D2"}
```

> 격자 값은 Arrange에서 **선 합을 직접 검증**한 뒤 고정한다. 틀린 fixture는 RED 의미가 없다.

### 10선 통과 (pass)

```python
def test_pass_grid_all_ten_lines_34_returns_pass():
    # Arrange
    grid = PASS_GRID

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "pass"
    assert result["failed_lines"] == []
```

### 8선-only (incomplete)

```python
def test_rows_cols_ok_diagonals_not_checked_returns_incomplete():
    # Arrange — 행·열 8선=34, 대각에 0(빈칸) 포함
    grid = [
        [16, 3, 2, 13],
        [5, 10, 11, 8],
        [9, 6, 7, 12],
        [4, 15, 14, 0],
    ]

    # Act
    result = validate_lines(grid)

    # Assert
    assert result["status"] == "incomplete"
    assert result["failed_lines"] == []
```

---

## 실행

```bash
python -m pytest tests/test_validate_lines.py -v
```

RED 성공 시: **FAILED** (구현 없음·`NotImplemented`/AssertionError).  
RED 실패 시: 테스트 0건 수집·전부 PASS → 테스트가 부족하거나 `src/`를 건드린 것.

---

## 보고 형식 (RED 완료 후)

답변 마지막에 아래 template을 채운다.

```
## RED 보고

- **추가 테스트:** `test_<이름>` — <한 줄 의도 (SC-1/2/3 연결)>
- **Arrange:** <격자 출처·선 합 요약>
- **기대:** status=<pass|fail|incomplete>, failed_lines=<...>
- **pytest:** FAILED — <실패 메시지 한 줄>
- **다음:** GREEN (`/tdd-green` 또는 사용자 지시) — `src/validate_lines.py` 최소 구현
```

---

## 참조

- 도메인·API·TDD 규칙: 프로젝트 루트 `.cursorrules`
- Entity 상수: `src/entity.py` (`MAGIC`, `LINE_IDS`, `PASS_GRID`)
- Control 시그니처: `validate_lines(grid) -> ValidateResult` (`src/validate_lines.py`, **RED에서 수정 금지**)
