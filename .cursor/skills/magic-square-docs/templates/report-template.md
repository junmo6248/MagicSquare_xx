# MagicSquare_xx — <세션 제목>

| 항목 | 내용 |
|------|------|
| 프로젝트 | MagicSquare — 4×4 마방진 (ECB 설계 실습) |
| 워크북 ID | MagicSquare_xx |
| 단계 | STEP N — <ARRR·TDD·Mom Test 등> |
| 작성일 | YYYY-MM-DD |
| 출처 | <이전 Report / PRD / 워크북 링크> |

---

## 1. 세션 요약

<이번 세션에서 한 일·결정·산출물 3~5문장. ARRR 단계 명시.>

---

## 2. ARRR 체크리스트 요약

| ARRR | Command / 산출 | 상태 |
|------|----------------|------|
| Ask — RED 설계 | `/red-test-plan` | ⬜ / ✅ |
| Ask — RED 골격 | `/red-skeleton` | ⬜ / ✅ |
| Ask — RED 본문 | `/tdd-red` | ⬜ / ✅ |
| Respond — GREEN | `/green-minimal` | ⬜ / ✅ |
| Respond — Golden | `/golden-master` | ⬜ / ✅ |
| Reflect — Smell | `/refactor-smell` | ⬜ / ✅ |
| Reflect — Safe | `/refactor-safe` | ⬜ / ✅ |

상세: [체크리스트](<동일 NN checklist 또는 §6>)

---

## 3. 핵심 산출물

| 산출물 | 경로·상태 |
|--------|-----------|
| Rule | `.cursorrules` |
| Command | `.cursor/commands/*.md` |
| Skill | `.cursor/skills/magic-square-tdd/`, `magic-square-docs/` |
| Control | `src/validate_lines.py` |
| Boundary | `tests/test_validate_lines.py` |
| Golden | `tests/golden/*.approved.txt` |

---

## 4. 성공 기준 / FR 검증

| # | FR / SC | 결과 | 근거 (Test ID) |
|---|---------|------|----------------|
| FR-1 / SC-1 | 8선-only 완료 금지 | ⬜ / ✅ | T-LOGIC-001 |
| FR-2 / SC-2 | 10선 검산·API | ⬜ / ✅ | T-LOGIC-002 |
| FR-3 / SC-3 | 김민수 조기 fail | ⬜ / ✅ | T-LOGIC-003 |

---

## 5. TDD·검증 (해당 시)

| Test ID | Phase | pytest | golden matched |
|---------|-------|--------|----------------|
| T-LOGIC-003 | GREEN | PASSED | ✅ |
| … | … | … | … |

---

## 6. 다음 단계

- <다음 Command·Test ID·Export>

---

*Transcript: [`Prompting/NN.MagicSquare_xx-<슬러그>-Export-Transcript.md`](../Prompting/...)*
