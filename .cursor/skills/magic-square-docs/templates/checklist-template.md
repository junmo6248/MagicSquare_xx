# MagicSquare_xx — ARRR 세션 체크리스트

| 항목 | 내용 |
|------|------|
| 세션 | <제목> |
| 작성일 | YYYY-MM-DD |
| Track | Logic / UI · Layer entity / boundary |

---

## A — Ask (RED)

| # | 항목 | 완료 | 비고 |
|---|------|------|------|
| A-1 | SSOT 확인 (PRD / `.cursorrules` / 워크북) | ⬜ | |
| A-2 | `/red-test-plan` — C2C 4블록 | ⬜ | FR→To-Do→Test ID |
| A-3 | `/red-skeleton` — 골격 1묶음 | ⬜ | `pytest.fail` |
| A-4 | `/tdd-red` — AAA·fixture | ⬜ | **FAILED** 확인 |
| A-5 | ECB·Mock 점검 (E001~E005 emit 없음) | ⬜ | |
| A-6 | `src/` 미변경 (RED) | ⬜ | |

**현재 RED 묶음 Test ID:** T-LOGIC-___

---

## R — Respond (GREEN)

| # | 항목 | 완료 | 비고 |
|---|------|------|------|
| R-1 | `/green-minimal` — 최소 구현 1묶음 | ⬜ | constants SSOT |
| R-2 | pytest 단일 **PASS** | ⬜ | |
| R-3 | pytest 전체 회귀 **PASS** | ⬜ | |
| R-4 | `/golden-master` — `UPDATE_GOLDEN=1` 생성 | ⬜ | |
| R-5 | golden **matched** (수동 편집 없음) | ⬜ | int[6]·에러코드 포맷 |
| R-6 | 1커밋=1 RED 묶음 (commit은 사용자 요청 시) | ⬜ | |

**PASS Test ID:** T-LOGIC-___  
**golden 경로:** `tests/golden/t-logic-___.approved.txt`

---

## R — Reflect (REFACTOR)

| # | 항목 | 완료 | 비고 |
|---|------|------|------|
| R-7 | `/refactor-smell` — 스멜 표 | ⬜ | 코드 수정 없음 |
| R-8 | `/refactor-safe` — Safe 1건 | ⬜ | 동작 불변 |
| R-9 | pytest·golden 회귀 없음 | ⬜ | |

**처리 스멜:** S-___

---

## FR / SC 추적

| FR | SC | Test ID | RED | GREEN | Golden |
|----|-----|---------|-----|-------|--------|
| FR-1 | SC-1 | T-LOGIC-001 | ⬜ | ⬜ | ⬜ |
| FR-2 | SC-2 | T-LOGIC-002 | ⬜ | ⬜ | ⬜ |
| FR-3 | SC-3 | T-LOGIC-003 | ⬜ | ⬜ | ⬜ |

---

## 금지 체크 (전 Phase)

| # | 금지 | 준수 |
|---|------|------|
| X-1 | assert 완화·skip·xfail | ⬜ |
| X-2 | E001~E005 emit | ⬜ |
| X-3 | Entity→Boundary/Control import | ⬜ |
| X-4 | Solver·ECB 클래스 전체 | ⬜ |
| X-5 | golden 수동 편집 우회 | ⬜ |

---

## 세션 마무리

| # | 항목 | 완료 |
|---|------|------|
| E-1 | `/export-session` — Report+Transcript | ⬜ |
| E-2 | 체크리스트 Report 반영 | ⬜ |

**한 줄 요약:** <>
