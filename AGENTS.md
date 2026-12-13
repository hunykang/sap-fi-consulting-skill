# AGENTS.md — SAP FI Consulting Skill (universal entry point)

This repository is an AI-agent skill for SAP FI & cross-module consulting.
It works with any agent that can read Markdown files: Claude Code, OpenAI
Codex, Cursor, Gemini CLI, Copilot, and others. `SKILL.md` is the single
source of truth; this file only routes you to it.

## How to use

1. Read `SKILL.md` first. Follow its role, principles, and answer format
   (회계적 본질 → 표준 분개 → 설정·모듈 연동 → 에디션 차이 →
   트러블슈팅 체크포인트 → 가정·확인 질문).
2. Load only the reference file that matches the question, per the routing
   table in `SKILL.md`:
   - `references/01-fi-core-architecture.md` — G/L, ACDOCA, 반제, F110, 발생엔진
   - `references/02-cross-module-integration.md` — OBYC, VKOA, GR/IR, 정산, AuC
   - `references/03-edition-comparison.md` — ECC vs PCE vs Public Cloud(CBC)
   - `references/04-closing-and-tax.md` — 결산, 외화평가, 부가세, DRC, K-IFRS
   - `references/05-troubleshooting-patterns.md` — 오류·불일치·IDoc·지급 실패
3. For keyword lookup, run `python scripts/query_config_map.py --query <키워드>`
   or read `config-map.json` directly.

## Hard rules (from SKILL.md, do not override)

- Accounting first: explain financial-statement impact before T-codes or IMG paths.
- Distinguish ECC / PCE / Public Cloud; never assume Public Cloud from "S/4HANA" alone.
- Mark unconfirmed IMG paths, Public app IDs, tables, and keys as `확인 필요`.
  Do not invent them.
- Amounts and account numbers in examples are illustrative only.
- Never expose customer names, internal project codes, or internal labels.
- This is an education/analysis aid. Real postings, tax filings, and policy
  changes must be verified against the customer's release, configuration,
  local law, and approval process.
