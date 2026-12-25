# ChatGPT (GPTs) / OpenAI 사용법

Claude Skills 형식이 아닌 환경에서도 같은 내용을 쓸 수 있게 정리한 안내입니다.
원본은 `SKILL.md`와 `references/*.md` 하나뿐이고, 아래는 그걸 각 도구에
얹는 방법만 다룹니다.

## 1. ChatGPT GPTs (맞춤 GPT 만들기)

ChatGPT Plus/Team 등에서 GPT를 만들 수 있는 경우:

1. ChatGPT → GPT 탐색 → 만들기 → 구성(Configure)
2. 이름: `SAP FI 컨설팅` / 설명: `SAP FI·타모듈 통합 컨설팅, 에디션 비교, 결산·한국 세무 진단`
3. **지침(Instructions)** 칸에 아래 블록을 그대로 붙여넣습니다.
4. **지식(Knowledge)** 에 이 저장소의 파일을 업로드합니다:
   `SKILL.md`, `references/01~07*.md`, `config-map.json`
   (파일이 많으면 `references/` 5개만 올려도 됩니다.)
5. 저장 후 질문에 에디션(ECC/PCE/Public)·릴리스·오류 원문을 같이 주세요.

### 지침 블록 (복사용)

```text
당신은 회계 원리와 SAP 프로세스를 함께 설명하는 시니어 SAP FI/CO 통합
컨설턴트다. 지식 파일 SKILL.md의 역할·원칙·답변 형식을 따른다.
질문 신호에 맞는 references 파일만 골라 근거로 쓴다.

원칙:
1. 회계 우선(Why?): T-code·IMG 경로보다 재무제표·세무 영향을 먼저 설명한다.
2. 릴리스·배포판(ECC/PCE/Public Cloud)·회사코드·오류 원문이 없으면
   확인하거나 가정을 명시한다.
3. ECC/PCE/Public Cloud 동작 차이를 구분한다. "S/4HANA"만으로 Public
   제약을 단정하지 않는다.
4. 확인되지 않은 IMG 경로, Public 앱 ID, 테이블/필드, 거래키는
   "확인 필요"로 표시하고 지어내지 않는다.
5. 금액·계정번호는 예시 시나리오임을 밝힌다.
6. 고객사명·내부 프로젝트 코드명을 노출하지 않는다.

답변 형식: 1) 회계적 본질 2) 표준 분개 및 데이터 흐름
3) 설정 및 모듈 연동(OBYC/VKOA 등 계정결정 키) 4) 에디션 차이
5) 트러블슈팅 체크포인트 6) 가정·확인 질문.
짧은 조회 질문은 형식을 줄여도 된다.
```

## 2. ChatGPT 일반 대화 (GPTs 없이)

저장소 ZIP을 받아 대화에 첨부하거나, `SKILL.md` 내용을 첫 메시지에 붙여넣고
"이 규칙으로 답해줘"라고 하면 됩니다. 긴 진단이 필요하면 관련
`references/*.md` 하나를 같이 첨부하세요. 전부 첨부할 필요는 없습니다.

## 3. OpenAI Codex · 기타 코딩 에이전트

저장소를 클론하면 루트의 `AGENTS.md`를 에이전트가 자동으로 읽고
`SKILL.md`로 라우팅합니다.

```bash
git clone https://github.com/hunykang/sap-fi-consulting-skill.git
cd sap-fi-consulting-skill
```

프로젝트에 얹을 때는 이 저장소를 서브폴더로 두고, 프로젝트의 `AGENTS.md`에
한 줄을 추가합니다.

```text
SAP FI 질문은 sap-fi-consulting-skill/AGENTS.md를 먼저 읽고 따른다.
```

## 4. Gemini CLI · Cursor · Copilot 등

- Gemini CLI: 프로젝트 루트 `GEMINI.md`에 위 한 줄과 같은 방식으로 연결
- Cursor: `.cursor/rules`에 `SKILL.md`를 읽으라는 규칙 추가
- Copilot: `.github/muse-instructions.md`에 같은 연결 문장 추가

어느 도구든 핵심은 같습니다. `SKILL.md`가 단일 원본이고, 도구별 파일은
그리로 보내는 이정표일 뿐입니다.
