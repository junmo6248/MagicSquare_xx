# Export Session — Report + Transcript

이번 Cursor 세션을 **Report 보고서**와 **Prompting Transcript** 두 파일로보낸다.

---

## 호출 방법

```
/export-session
```

- **추가 인자·추가 질문 없이** `/export-session` 만으로 동작한다.
- NN·슬러그는 `Report/`·`Prompting/` 최대값+1·세션 내용에서 **자동 결정**한다.

---

## 파일 번호·이름 규칙

| 항목 | 규칙 |
|------|------|
| 번호 | 2자리 `01.` `02.` … (기존 최대 + 1) |
| 프로젝트 ID | `MagicSquare_xx` 고정 |
| Report | `Report/NN.MagicSquare_xx-<슬러그>.md` |
| Transcript | `Prompting/NN.MagicSquare_xx-<슬러그>-Export-Transcript.md` |

**기존 파일 (번호 중복 금지)**

```
Report/01.MagicSquare_xx-MomTest-보고서.md
Report/02.MagicSquare_xx-MomTest-역할분리-보고서.md
Report/03.MagicSquare_xx-세션3-워크북.md
Report/04.MagicSquare_xx-세션3-하네스-보고서.md
```

---

## 작업 순서

1. **번호 결정** — `Report/`·`Prompting/` 최대 NN → +1
2. **슬러그 확정** — 세션·ARRR Phase·산출물에서 자동
3. **Report** — `.cursor/skills/magic-square-docs/templates/report-template.md` 채움
4. **Transcript** — `transcript-template.md` 채움
5. **체크리스트** — `checklist-template.md` → Report §2 또는 부록
6. **Export 보고**

`git commit` / `git push` — 사용자 요청 시에만.

---

## Export 보고 (완료 후)

```
## Export 완료

- **번호:** NN
- **Report:** `Report/NN.MagicSquare_xx-<슬러그>.md`
- **Transcript:** `Prompting/NN.MagicSquare_xx-<슬러그>-Export-Transcript.md`
- **체크리스트:** Report §2
- **세션 한 줄:** <요약>
- **다음 권장:** <Phase·Command>
```

---

## 금지

- NN 불일치·기존 파일 덮어쓰기
- Transcript 없이 Report만
- 시뮬레이션·실제 Transcript 혼합
- 사용자 요청 없이 `git commit`

---

## 참조

- Skill: `.cursor/skills/magic-square-docs/SKILL.md`
- 템플릿: `.cursor/skills/magic-square-docs/templates/`
- `.cursorrules`, `docs/PRD.md`
- TDD: `.cursor/skills/magic-square-tdd/SKILL.md`
- 레거시: `.cursor/commands/export.md` (동일 목적)
