# SAP FI & Cross-Module Consulting Skill

SAP FI와 MM/SD/CO/PP/AA/TR/FSCM/Tax(DRC) 통합 컨설팅·진단·트러블슈팅을 위한
AI 에이전트 스킬입니다. 설정값을 대신 결정하는 도구가 아니라, **회계적 영향 →
분개 → 계정결정 → 에디션 차이 → 검증 절차**를 일관되게 안내합니다.
방향은 **AI-Driven·AI-Native**입니다. 기존 구축·운영을 AI로 바꾸는 갈래와
에이전트 전제로 설계된 업무를 구분하고, 업무마다 AI가 맡을 단계(조회·설명·제안)와
담당자가 승인할 단계(전기·지급·신고)를 함께 제시합니다. 판단 기준은
[references/08-ai-driven-native.md](references/08-ai-driven-native.md)에 있습니다.

## 자주 묻는 질문

### 전표 차대변이 안 맞으면 어떻게 하나요?

SAP는 차대변이 맞지 않는 전표를 전기하지 않습니다. 시뮬레이션에서 차이 금액을
먼저 확인하고, 세금 라인·환율 차이·자동계정결정으로 생기는 라인이 빠졌는지,
문서분할(전표분할) 특성값이 비어 분할이 막히는지 순서대로 점검합니다.
자세한 진단 순서는 [references/01-fi-core-architecture.md](references/01-fi-core-architecture.md)와
[references/05-troubleshooting-patterns.md](references/05-troubleshooting-patterns.md),
설정 배경은 [Configuring 02-21. 전표분할 설정](https://wikidocs.net/449006)을 참고하세요.

### 미결항목 반제가 안 되면 무엇을 확인하나요?

반제 대상이 미결항목 관리 계정인지, 반제일과 전기일이 열린 기간 안에 있는지,
금액·통화·거래처가 원 미결항목과 맞는지부터 확인합니다. 자동반제(`F.13`)가
실패하면 매칭 키 불일치·부분정산·수기 취소 전표가 섞였는지 분리해서 봅니다.
절차는 [references/01-fi-core-architecture.md](references/01-fi-core-architecture.md)의 반제 절과
[Process Guide 03-07. 입금·반제](https://wikidocs.net/499861)를 참고하세요.

### 외화평가는 어떤 순서로 실행하나요?

평가 기준일의 환율(OB08)이 입력됐는지 확인한 뒤 외화평가(`FAGL_FCV`)를
테스트 실행으로 돌려 평가손익 분개를 검토하고, 본 실행 후에는 역분개 여부와
재실행 시 중복 전기를 점검합니다. 결산 순서 안에서의 위치는
[references/04-closing-and-tax.md](references/04-closing-and-tax.md),
설정 배경은 [Configuring 09-02. 외화평가](https://wikidocs.net/449078)를 참고하세요.

### 감가상각이 실행되지 않거나 금액이 다르면요?

자산 마스터의 자본화일·감가상각키·내용연수와 감가상각영역 설정을 먼저 보고,
`AFAB`를 테스트 실행해 차액 전기 결과를 확인합니다. AuC에서 본자산으로
대체가 늦어지면 감가상각 개시가 밀려 손익이 왜곡될 수 있습니다.
점검 항목은 [references/02-cross-module-integration.md](references/02-cross-module-integration.md)의 AA 절과
[Process Guide 07-04. 감가상각](https://wikidocs.net/499888)을 참고하세요.

### 전자세금계산서 발행이 막히면 어디를 보나요?

세금코드·세금계정·신고기간·증빙일이 맞는지, 사업장 전자세금계산서 정보와
거래처 사업자 정보가 등록됐는지 확인합니다. 승인된 문서는 취소가 안 되므로
수정세금계산서나 신용메모로 처리하는 것이 원칙입니다. 한국 로컬라이제이션
체크포인트는 [references/04-closing-and-tax.md](references/04-closing-and-tax.md),
업무 흐름은 [Process Guide 03-03. 대금청구·세금계산서](https://wikidocs.net/499857)를 참고하세요.

## 구조

```text
sap-fi-consulting-skill/
├── SKILL.md                         # 스킬 본체 (역할·원칙·답변 형식·라우팅)
├── AGENTS.md                        # 범용 진입점 (Codex·Cursor 등 에이전트용)
├── references/
│   ├── 01-fi-core-architecture.md   # 전표, ACDOCA, Special G/L, 반제, F110, 발생엔진
│   ├── 02-cross-module-integration.md # MM/SD/CO/PP/AA/TR ↔ FI
│   ├── 03-edition-comparison.md     # ECC vs PCE vs Public Cloud(CBC)
│   ├── 04-closing-and-tax.md        # 결산, 한국 세무/DRC
│   ├── 05-troubleshooting-patterns.md # 빈출 오류 플레이북
│   ├── 06-wikidocs-index.md         # 위키독스 절 색인
│   ├── 07-zcbo-spec-patterns.md     # CBO·인터페이스 spec 설계 패턴
│   └── 08-ai-driven-native.md       # AI-Driven/AI-Native, 승인 경계, 에이전트 도입 판단
├── config-map.json                  # 키워드 → 레퍼런스/Config Compare 인덱스
├── scripts/
│   ├── query_config_map.py          # 키워드 검색
│   └── sync_references.py           # sources/ 메모 변경 기록 (검토용)
├── sources/                         # 직접 정리한 메모 (외부 원문 복사본 아님)
├── docs/
│   ├── data-sync.md                 # 데이터 갱신 운영 원칙
│   └── chatgpt-and-agents.md        # ChatGPT GPTs·Codex·기타 에이전트 사용법
└── .github/workflows/
    ├── validate.yml                 # push/PR마다 구조 검증
    └── sync-skill.yml               # 수동 실행: 변경 기록 → 검토 PR
```

## 설치

### 가장 쉬운 방법 — AI에게 주소 주고 설치 부탁하기 (주니어용)

명령어를 직접 치지 않아도 됩니다. Claude Code·Codex처럼 명령을 실행할 수 있는
AI 에이전트에게 아래 프롬프트를 그대로 복사해 붙여넣으면, 에이전트가 알아서
내려받아 설치합니다.

```text
아래 GitHub 저장소의 SAP FI 컨설팅 스킬을 설치해 줘.
https://github.com/hunykang/sap-fi-consulting-skill
설치 후 스킬 이름과 호출 방법을 알려 줘.
```

Claude.ai·ChatGPT 같은 웹 채팅에서는 설치까지는 안 되고, 주소를 주고 읽게 하면
그 대화 안에서만 규칙이 적용됩니다.

```text
아래 저장소의 SKILL.md를 읽고, 이 대화에서는 그 규칙대로 SAP FI 질문에 답해 줘.
https://github.com/hunykang/sap-fi-consulting-skill
```

계속 쓰려면 아래 방법 중 하나로 한 번만 설치해 두는 편이 편합니다.

### skills CLI (여러 에이전트 공통)

```bash
npx skills add hunykang/sap-fi-consulting-skill
```

skills CLI를 지원하는 에이전트(Claude Code, Codex, Cursor 등)에서 쓸 수
있습니다. 지원 범위는 도구마다 다르므로 설치 후 스킬이 로드되는지 확인하세요.

### Claude Code (개인 전역)

```bash
git clone https://github.com/hunykang/sap-fi-consulting-skill.git ~/.claude/skills/sap-fi-consulting
```

Windows PowerShell:

```powershell
git clone https://github.com/hunykang/sap-fi-consulting-skill.git "$env:USERPROFILE\.claude\skills\sap-fi-consulting"
```

### Claude Code (특정 프로젝트만)

```bash
git clone https://github.com/hunykang/sap-fi-consulting-skill.git .claude/skills/sap-fi-consulting
```

설치 후 Claude Code를 다시 시작하면 SAP FI 관련 질문에서 자동으로 스킬이 로드됩니다.
명시적으로 부르려면 `/sap-fi-consulting`을 입력합니다.

### Claude.ai / Claude Desktop

저장소를 ZIP으로 받아(폴더 최상위에 `SKILL.md`가 오도록) Settings → Capabilities →
Skills에서 업로드합니다.

### ChatGPT (GPTs) · Codex · 기타 에이전트

Claude가 아닌 환경에서도 같은 내용을 쓸 수 있습니다. 자세한 방법은
[docs/chatgpt-and-agents.md](docs/chatgpt-and-agents.md)에 정리해 뒀습니다.

- **ChatGPT GPTs**: 맞춤 GPT 지침에 문서 안의 복사용 블록을 붙여넣고,
  지식(Knowledge)에 `SKILL.md`와 `references/*.md`를 업로드
- **ChatGPT 일반 대화**: 저장소 ZIP이나 `SKILL.md`를 첨부하고 규칙대로 답하라고 지시
- **OpenAI Codex 등 코딩 에이전트**: 저장소를 클론하면 루트 `AGENTS.md`가
  자동으로 `SKILL.md`로 라우팅
- **Gemini CLI · Cursor · Copilot**: 각 도구 규칙 파일에
  "`SKILL.md`를 먼저 읽고 따른다" 한 줄 연결

### Cursor · 기타 에이전트

Skills 기능이 없으면 프로젝트 규칙/시스템 지침에 다음을 추가합니다.

```text
Read sap-fi-consulting-skill/SKILL.md. Load only the reference file
relevant to the question and follow its answer format.
```

## 사용 예시

```text
S/4HANA PCE에서 MIGO 후 GR/IR 잔액이 남았다.
프로세스 단계별 분개, 확인할 계정결정, 증거 수집 순서로 진단해 줘.
```

```text
Public Cloud에서 ABUMN이 안 보인다. 자산 이체는 어떻게 하고 ECC와 뭐가 다른가?
```

```text
VF01 빌링 시 "계정결정 오류"가 난다. VKOA 점검 순서를 알려줘.
```

```text
월결산 체크리스트를 MM→CO→FI 순서로 만들고 재실행 시 주의점을 표시해 줘.
```

질문에 **에디션(ECC/PCE/Public)·릴리스·오류 원문**을 같이 주면 답이 정확해집니다.

### 키워드 검색 스크립트

```bash
python scripts/query_config_map.py --query OBYC
python scripts/query_config_map.py --query F110 --json
```

## 업데이트 운영

1. 새 내용은 외부 자료를 옮겨 담지 않고, `sources/`에 **직접 정리한 메모**로 남깁니다. 책·블로그 원문은 복사하지 않고 링크와 출처만 기록합니다.
2. GitHub Actions → *Sync source digests (manual)* 실행 → 변경 기록 PR 생성.
3. PR에서 회계 분개·Public Cloud 가능 여부·출처를 검토하고 `references/*.md` 반영.
4. SAP 릴리스 변경 시 `references/03-edition-comparison.md` 재검토,
   Config Compare 변경은 `config-map.json`에 URL·확인일 기록.

## 범위와 면책

교육·분석 보조용입니다. 실제 전기·세무신고·회계정책·권한 변경은 고객의 SAP 릴리스,
설정, 현지 법규와 승인 절차로 검증해야 합니다. `(확인 필요)` 표시 항목은 시스템에서
확인 후 사용하세요.

## 참고 자료

- SAP Help Portal: <https://help.sap.com/>
- SAP Config Compare: <https://hunykang.github.io/sap-config-compare/>
- Wikidocs hksap FI 시리즈: [Configuring](https://wikidocs.net/book/21587) / [Usermenu](https://wikidocs.net/book/21803) / [Process Guide](https://wikidocs.net/book/22335) / [ZCBO Guide](https://wikidocs.net/book/22774) / [프로젝트 일지](https://wikidocs.net/book/22102) / [테크트리](https://wikidocs.net/book/21667)
- 삽질초보 블로그: [깃허브 sap fi 컨설팅 스킬 관련](https://hksap.tistory.com/870)
- AI 안내: [llms.txt](llms.txt) — 이 스킬 저장소의 AI용 안내 파일 · [비교 가이드 llms.txt](https://hunykang.github.io/sap-config-compare/llms.txt) · [랜딩 llms.txt](https://hunykang.github.io/llms.txt)
