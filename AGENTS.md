# AGENTS.md — SAP FI Consulting Skill (universal entry point)

This repository is an AI-agent skill for SAP FI & cross-module consulting.
It is AI-Driven / AI-Native oriented: answers distinguish what AI can take
over (lookup, explanation, proposals) from what stays behind a human
approval boundary (postings, payments, filings).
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
   - `references/06-wikidocs-index.md` — 참고자료용 Wikidocs 절 색인(절 딥링크)
   - `references/07-zcbo-spec-patterns.md` — CBO 개발 판단, 인터페이스 spec 설계, PG 정산 패턴
   - `references/08-ai-driven-native.md` — AI-Driven/AI-Native 구분, 승인 경계, 에이전트 도입 판단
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

## 업데이트 규칙 (이 저장소를 고치는 에이전트용)

1. 작업은 브랜치에서 하고, 병합 전에 main을 최신화한 뒤 병합·푸시한다.
   브랜치는 만든 날 병합한다. (다른 에이전트도 매일 main에 마이너
   업그레이드를 푸시하므로 오래 묵히면 충돌한다.)
2. 병합 전에 변경 diff를 사용자에게 보여주고 승인을 받는다.
3. 공개 저장소다. 고객사명·프로젝트명·회사코드·금액·계정코드·전표번호·
   실명·내부 URL을 절대 넣지 않는다. 사례는 일반 개념으로만 쓴다.
4. SKILL.md의 원칙·답변 형식 같은 큰틀 변경은 먼저 제안하고,
   승인받은 뒤에만 반영한다. references 보강·링크 교체·오타 수정 같은
   마이너 변경은 바로 반영해도 된다.
5. 사실 주장은 근거를 단다. SAP KBA·Help Portal 번호를 인용하고,
   원문을 확인하지 못한 건 "(확인 필요)"로 표시한다. 단정하지 않는다.
6. 워딩은 보통의 SAP 프로젝트 언어로 쓴다. Scope Item은 "스콥 아이템",
   전표는 "건"으로 세고, 3-way matching·특별GL 표기를 쓴다.
7. 참고자료 링크는 우리 책(위키독스 5권·config 사이트) 중 닿는 페이지만
   한두 개 단다. 절 딥링크를 알면 책 소개보다 절 링크를 우선한다.
8. 커밋 메시지는 무엇을 왜 바꿨는지 한 줄로 쓴다.
9. 커밋 author는 이름 "hksap", 메일은 GitHub noreply 메일만 쓴다.
   실명·회사 메일을 커밋 author에 찍지 않는다. 작업 전에
   `git config user.name "hksap"`와
   `git config user.email "76808644+hunykang@users.noreply.github.com"`를
   확인한다.
