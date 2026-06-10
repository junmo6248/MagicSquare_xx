# Refactor Smell — ARRR R단계 (Reflect = REFACTOR ①)

GREEN·Golden Master 이후 `src/`를 읽고 **코드 스멜 목록만** 산출한다.  
**리팩터링·파일 수정은 하지 않는다.**

---

## 호출 방법

```
/refactor-smell
```

- **추가 인자·추가 질문 없이** `/refactor-smell` 만으로 동작한다.
- 대상 범위·파일은 `src/`·최근 GREEN 변경·`.cursorrules`에서 **자동 추출**한다.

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
| 1 | 대상 RED 묶음 **GREEN PASS** (전체 또는 현재 묶음) |
| 2 | `pytest` 전체 **PASS** (또는 golden matched) |

미충족 시 스멜 분석 중단 → GREEN 먼저.

---

## 절차

| # | 단계 | 내용 |
|---|------|------|
| 1 | **범위 읽기** | `src/validate_lines.py`, `src/constants.py`, `src/entity.py` |
| 2 | **스멜 식별** | 아래 체크리스트로 표 작성 |
| 3 | **우선순위** | 안전도·영향도로 정렬 (1건씩 `/refactor-safe`) |
| 4 | **산출만** | 코드 diff **없음** |

---

## 스멜 체크리스트

| ID | 스멜 | 탐지 기준 |
|----|------|-----------|
| S-01 | Magic Number | `34` 등 literals — `constants.py` 미사용 |
| S-02 | Duplicated Logic | 선 합·검산 분기 중복 |
| S-03 | Long Function | `validate_lines` 단일 함수 과다 책임 |
| S-04 | ECB 위반 | entity→control/boundary import, Control→Boundary |
| S-05 | Dead Code | 미사용 변수·분기 |
| S-06 | Naming | status·선 ID 문자열 불일치 constants |
| S-07 | E001~E005 누출 | ECB 클래스 스텁·import 흔적 |

---

## 출력 표 (필수)

| Smell ID | 위치 (파일:줄) | 설명 | 심각도 | 제안 리팩터 (1줄) | Safe? |
|----------|----------------|------|--------|-------------------|-------|
| S-01 | `validate_lines.py:…` | … | 높음/중/낮 | constants import | ✅/⚠️ |

- **Safe?** ✅ 이면 `/refactor-safe` 1회 1스멜 후보.
- 스멜 **0건**이면 "현재 묶음 기준 스멜 없음" 명시.

---

## 범위

| 허용 | 금지 |
|------|------|
| `src/` **읽기**·스멜 표 | `src/`·`tests/` **수정** |
| pytest 결과 **참조** (실행은 보고용 인용만) | assert·golden 변경 |
| | 동작 변경 제안을 코드로 적용 |
| | `git commit` |

---

## 보고 형식 (완료 후)

```
## Refactor Smell 보고

- **대상:** T-LOGIC-00N 묶음 GREEN 이후 `src/`
- **스멜 N건:** S-01, …
- **1순위 Safe:** S-0N — <한 줄>
- **다음:** `/refactor-safe` (1스멜 1회)
```

답변 **마지막 줄**:

```
/refactor-safe 으로 넘길 준비됐다
```

(스멜 0건이면: `다음 RED 묶음 또는 세션 Export`)

---

## 참조

- `.cursorrules`, `docs/PRD.md`
- `.cursor/commands/green-minimal.md`, `.cursor/commands/refactor-safe.md`
- `.cursor/skills/magic-square-tdd/SKILL.md`
