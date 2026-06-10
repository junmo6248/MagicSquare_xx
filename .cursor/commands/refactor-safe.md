# Refactor Safe — ARRR R단계 (Reflect = REFACTOR ②)

`/refactor-smell` 표에서 **Safe ✅ 1건**만 골라 **동작 불변** 리팩터를 적용한다.

---

## 호출 방법

```
/refactor-safe
```

- **추가 인자·추가 질문 없이** `/refactor-safe` 만으로 동작한다.
- 대상 스멜은 smell 보고 **1순위 Safe** 항목에서 **자동 선택**한다.

---

## Phase 선언 (필수)

답변 **첫 줄**은 반드시:

```
Phase: REFACTOR | Layer: entity | Track: Logic
```

---

## 전제 조건

| # | 조건 |
|---|------|
| 1 | `/refactor-smell` 보고 존재 |
| 2 | Safe ✅ 스멜 ≥ 1건 |
| 3 | 리팩터 전 `pytest` 전체 **PASS** |

---

## 절차 (순서 고정)

| # | 단계 | 내용 |
|---|------|------|
| 1 | **스멜 1건 선택** | smell 표 1순위 Safe (없으면 중단) |
| 2 | **최소 diff** | 구조만 변경 — 분기·반환값 동일 |
| 3 | **pytest 전체** | PASS 유지 확인 |
| 4 | **golden** | matched 유지 (불일치 시 리팩터 롤백·원인 보고) |
| 5 | **잔여 스멜** | 있으면 smell 재실행 또는 다음 safe |

---

## 수정 범위

| 허용 | 금지 |
|------|------|
| `src/` — 선택 스멜 1건 대응 | 스멜 **2건 이상** 동시 해결 |
| `src/constants.py` — 상수 추출·이름 정리 | **동작·API·반환값** 변경 |
| private 헬퍼 추출 (`_line_sum` 등) | `tests/` assert 완화 |
| | E001~E005 emit |
| | Entity → Boundary/Control import 추가 |
| | `git commit` (사용자 요청 전) |

---

## 안전 리팩터 예 (Logic Track)

| Smell | 허용 예 | 금지 예 |
|-------|---------|---------|
| S-01 Magic Number | `MAGIC` import | 상수 값 변경 |
| S-02 Duplicated Logic | `_sum_line(grid, indexes)` 추출 | 검산 규칙 변경 |
| S-03 Long Function | 조기 return 정리 (동작 동일) | status 판정 로직 변경 |
| S-06 Naming | constants 별칭 통일 | public API rename |

---

## pytest 명령

```bash
python -m pytest tests/test_validate_lines.py -v
```

golden 연결 시:

```bash
python -m pytest tests/ -v
```

**FAIL 또는 golden mismatch** → 해당 리팩터 **즉시 롤백** 후 보고.

---

## 보고 형식 (완료 후)

```
## Refactor Safe 보고

- **처리 스멜:** S-0N — <한 줄>
- **변경 파일:** `src/…`
- **동작 변경:** 없음
- **pytest:** N passed — 회귀 없음
- **golden:** matched ✅ / 해당 없음
- **잔여 Safe 스멜:** … / 없음
- **다음:** `/refactor-smell` 재실행 또는 다음 RED 묶음
```

답변 **마지막 줄**:

```
/refactor-smell 또는 다음 RED 묶음
```

---

## Git

- 사용자 요청 시만 `git commit`.
- 메시지 초안: `refactor: S-01 constants SSOT 정렬 (동작 불변)`

---

## 참조

- `.cursorrules`, `docs/PRD.md`
- `.cursor/commands/refactor-smell.md`, `.cursor/commands/green-minimal.md`
- `.cursor/skills/magic-square-tdd/SKILL.md`
