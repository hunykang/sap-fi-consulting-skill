# 03. ECC / S/4HANA on-premise·PCE / Public Cloud

## 1. 판별 규칙

질문에 릴리스·배포판이 없으면 먼저 확인한다. 답변 첫머리에
**"ECC/PCE 기준인지, Public Cloud 기준인지"**를 명시한다.

| 항목 | ECC | S/4HANA on-premise/PCE | Public Cloud |
|---|---|---|---|
| 원장 | `BSEG`·합계 테이블 중심 | `ACDOCA` 단일원장 | `ACDOCA` 단일원장 |
| 설정 | IMG/SPRO | IMG + Fiori, 릴리스별 전환 | CBC / Configuration Activity |
| 사용 | GUI T-code | GUI와 Fiori 병행 | 표준 Fiori 앱·권한 카탈로그 |
| 확장 | 고객 개발 범위 넓음 | Clean Core 권장 | Key User / Developer Extensibility, 허용 BAdI 범위 |
| 데이터 | 기존 테이블 | Universal Journal·CDS | 공개 API/CDS·앱 |
| 검증 | 릴리스·지원팩 | FPS/SPS·scope item | Public release / What's New |

방향성 비교다. 실제 경로·앱 ID는 릴리스·scope item·지역화에 따라 다르므로 SAP Help와
시스템에서 검증한다. Config Compare가 `확인 중`으로 표시한 Public 경로는 빈칸을 사실로 채우지 않는다.

## 2. 업무별 비교

### 고정자산
- **ECC**: `ABUMN` 등 고전 T-code, 보험가치를 마스터에서 정의하는 구버전 옵션.
- **PCE**: `ACDOCA` 통합 자산원장, 보험가치는 전용 감가상각영역으로 관리.
- **Public**: *Post Asset Transfer* 등 Fiori 앱으로 전액/부분·회사코드 간 이체.
  감가상각영역과 BAdI 제약 준수.
- **Public 2608 감가상각 프로파일(configurable depreciation profiles)**:
  표준 감가상각키에 없는 계산 규칙을 직접 정의해 지역 법정 요건 등
  표준 방법으로 안 맞는 상각을 수기 워크어라운드 없이 처리하는 방향이다.
  기존 감가상각키와의 관계, 활성화 범위·일반 제공 시점은 테넌트 릴리스
  기준으로 확인 필요 (SAP Community, Finance in SAP Cloud ERP 2608,
  ba-p/14476320). ECC/PCE의 감가상각키·계산 방법 설정과 같은 것으로
  단정하지 않는다.
- ECC는 상각 실적이 `ANEP` 중심, S/4HANA는 `ACDOCA` 반영.

### 재고평가 · 자재원장
- **ECC/PCE**: `MR21`, `MR22`, `CKMLCP` 등 T-code.
- **Public**: 레거시 단가 조정 T-code가 노출되지 않을 수 있어 가격 변경 앱과 허용된
  이동유형(예: `501`/`521`) 조합 등 승인된 절차로 처리 (시나리오별 확인 필요).

### 생산오더 실제원가 · 오더 재평가 (`CON2`)

| 항목 | ECC / PCE | Public Cloud |
|---|---|---|
| 오더 실제단가 재평가 | `CON2` (개별 `CON1`)로 오더 투입 활동을 실제 활동단가로 재평가 | **미제공.** 향후 제공 계획 없음 (SAP KBA 2959209, 3637158) |
| 오더 정산 | `KO88`/`CO88` | *Run Actual Settlement*, *Settle Orders – Optimized*, *Schedule Product Costing Jobs* 템플릿 (앱 ID 확인 필요) |
| 실제원가 반영 경로 | 오더 재평가 후 정산, 또는 자재원장 `CKMLCP` | Actual Costing(`33Q`) 실행에서 활동 소비를 실제단가로 재평가 → 자재원장·재고·매출원가 반영. 오더 원가는 그대로 |
| 생산원가 회계 방식 | 기간 말 정산 중심 | `3F0` Event-Based Production Accounting (BEI 후속. BEI는 2408 deprecated, 2602 decommission 예정). `3F0`/BEI도 오더 재평가 없음 |

- **함정**: "Public에서도 생산오더 실제원가 정산이 된다"는 말은 정산·Actual Costing을 가리킬 때가 많다.
  CON2식 오더 재평가와 구분한다. 오더 단위 실제단가 리포트가 요건이면 Public 갭으로 식별하고,
  KBA 3637158의 우회안을 검토한다.
- 이벤트 기반 결과분석 키를 쓰는 오더, 또는 *Production Settlement in Parallel Ledgers* job으로
  정산한 오더는 실제 정산 앱에서 오류 `KD136`이 날 수 있다 (KBA 확인 필요).
- 근거는 SAP KBA 검색 요약 기준(2026-12 확인)이며, KBA 원문과 테넌트의 활성 scope item으로 재검증한다.

### eDocument / DRC · 워크플로 · AI
- 세무당국 승인 eDocument는 원문 취소 대신 정정 문서. 표준 취소 제한을 BAdI로 우회하면
  승인 상태와 취소 상태가 불일치할 위험.
- 발생엔진은 전액/차액 전기 구조를 구분해 수기 역분개 혼동을 피한다.
- Joule 등 AI 에이전트 가용 범위는 에디션·릴리스·권한·Human-in-the-loop 거버넌스에 따라 다르다.
- **Journal Entry Agent(Public)**: Joule에 엑셀(.xlsx)·CSV를 올리면 열을 전표
  필드에 맞춰 전표 **제안**을 만든다(파일당 최대 999건). 전표일·전기일·전표유형·
  회사코드·거래통화·G/L 계정·차변/대변금액 같은 일반전표 필수값이 파일에 있어야
  하고, 제안은 바로 전기되지 않고 *Manage Journal Entry Proposals* 앱에서
  담당자가 검토·수정·확인한 뒤 전기한다. 가용 범위(릴리스·자격)는 SAP 담당
  확인이 필요하다 (SAP Help Portal, Working with the Agent).
- **AI-Assisted Error Resolution for Product Cost Accounting(Public 2608)**:
  제품원가·원가회계 처리 중 발생한 오류를 Intelligent Situation Handling
  알림과 *My Home* To-Do로 알려 주거나, Joule에 회사코드 단위로 오류를
  물어 목록을 본다. Joule이 원인 분석과 단계별 해결 안내를 제시하지만
  전기를 대신하지는 않으므로, 안내대로 마스터·설정을 고친 뒤 담당자가
  재처리한다. SAP Finance 2608 소개는 배부·내부 정산·기말 결산 작업의
  오류까지 범위로 적고, 제품원가 쪽은 스콥 아이템 `3F0`(Event-Based
  Production Accounting) 오류와 연결된다. 실제 대상 오류 유형과 Joule
  가용 릴리스는 테넌트 기준으로 확인 필요 (SAP Community, Finance in
  SAP Cloud ERP 2608; SAP UX Q3/2026 Update Part 2).
- **AI-Assisted Payment Exception Analysis(Public 2608)**: 지급 제안
  실행 뒤 남은 지급 오류를 *Revise Payment Proposals* 앱에서 분석해
  원인과 단계별 해결 안내를 제시한다. AP 담당자가 지급 로그를 한 줄씩
  뒤지는 대신 고칠 곳부터 보는 용도이며, 지급 실행·승인 자체를
  대신하지는 않는다. ECC/PCE의 `F110` 로그 분석과 혼동하지 않는다
  (SAP Community, SAP UX Q3/2026 Update Part 2).
- **Receivables and Payables Clearing Agent(Public 2608.2 예정)**:
  AR/AP 미결항목을 분석해 참조 필드 등으로 송장과 지급을 짝짓는
  **균형 잡힌 반제 제안**을 만들고, 매칭 근거를 설명한다. 담당자가
  Fiori 앱에서 검토·검증·승인한 뒤 반제 전표로 전기되는 구조라,
  자동반제(`F.13` 계열 규칙 실행)와 달리 제안·승인이 중심이다.
  2608 본 릴리스가 아니라 2608.2 예정으로 소개됐으니 테넌트
  서브릴리스와 자격을 먼저 확인한다 (SAP Community, Finance in
  SAP Cloud ERP 2608 ba-p/14476320; What's New in SAP Business AI
  ba-p/14434537).
- **Accounting Accruals Agent(Public, Restricted Availability)**:
  Joule에서 회사 회계정책 핸드북(PDF, 비용 범주 최대 5개 권장)을
  읽어 월말 수기 발생(미지급비용 등) 제안을 만든다. 제안마다 적용한
  정책 규칙과 금액 계산 근거를 제시하고, 이미 전기된 발생이 있는지
  확인해 중복을 막으며, 담당자가 수락·조정·거절한 뒤 전기한다.
  준비 단계로 스콥 아이템 `J58` 활성화가 안내됐고, 자격은 SAP 담당
  확인이 필요하다. 발생엔진(Accrual Engine, `ACEPOSTINGRUN`의
  규칙 기반 정기 전기)과는 다른 물건이다 — 에이전트는 정책 문서를
  해석해 제안을 만드는 쪽이고, 발생엔진은 등록된 발생 객체를
  규칙대로 전기하는 쪽이다 (SAP Community, Automating Month-End
  Accruals ba-p/14476174; SAP Help Portal ACCOUNTING_ACCRUALS_AGENT).
- **Financial Close Assistant(Public 2608.03)**: 결산 담당자가
  반제·대사·전표·분석 에이전트 팀을 정해진 경계 안에서 지휘하는
  오케스트레이션 계층이다. 채권 반제, 내부거래 대사, KPI 분석
  같은 결산 활동을 에이전트들이 나눠 실행하고, 담당자는 경계와
  승인 지점을 정한다. 개별 에이전트(반제·전표·발생)와 달리
  이쪽은 결산 전체 흐름을 묶는 역할이므로, AFC 결산 작업
  스케줄링·모니터링과 역할이 겹치는지 테넌트 기준으로 확인한다
  (확인 필요). 2608 본 릴리스가 아니라 2608.03으로 소개됐으니
  서브릴리스와 자격을 먼저 확인한다 (SAP Community, What's new
  in Artificial Intelligence in SAP S/4HANA Cloud 2608
  ba-p/14441478).
- **Payment Inquiry Handling Agent(Public)**: AP 지급 문의를 Joule
  대화로 받는 에이전트다. 자연어로 묻거나 파일을 올려 송장을
  특정하면 실시간 재무 데이터를 조회해 지급 가능 여부와 지급
  방법을 제안하고 문의부터 해결까지 안내한다. Accounts Payable
  Assistant 아래 에이전트 중 하나로, 지급 실행·승인 자체는
  담당자 경계로 남겨야 한다 — 에이전트가 어디까지 실행하는지는
  테넌트·자격 기준으로 확인 필요 (SAP Community, Finance in SAP
  Cloud ERP 2608 ba-p/14476320; SAP News, AI Release Highlights
  Q3 2026).
- **Analytical Business Insights Agent(Public 2608.2·PCE 2025)**:
  재무 KPI를 변동률 순으로 계산하고 KPI 정의·산식·업무 해석까지
  드릴다운해, 계정 성격별 분해와 기여도 분석으로 변동 원인을
  짚은 뒤 경영 보고용 요약 리포트를 만든다. Financial Closing
  Assistant 아래 분석 에이전트로, 전표·반제 제안 에이전트와 달리
  데이터를 바꾸지 않고 읽고 설명하는 쪽이라 도입 경계는 조회
  권한 범위가 중심이다. PCE 쪽은 Early Adopter Care 안내가 있어
  정식 가용 여부는 테넌트 기준으로 확인 필요 (SAP Community,
  SAP Cloud ERP Private 2025 FPS2 Release Highlights
  ba-p/14503752; SAP News, AI Release Highlights Q3 2026).

- **Cash Management AI Assistant vs Cash Management Agent**: 이름이
  비슷하지만 다른 물건이다. Assistant는 *Cash Position*·*Liquidity
  Forecast* 등 자금관리 Fiori 앱 안에 붙은 Joule 대화 층으로, 보고 있는
  자금 포지션·예측의 변동 원인과 이상 징후를 읽고 설명·요약만 한다 —
  전표 전기·지급 실행·데이터 변경은 하지 않는다. 설명 품질은 과거
  포지션 스냅샷(정기 스냅샷 설정이 전제), *Manage Alerts* 알림, 깨끗한
  은행명세 데이터에 좌우되므로, 도입 전에 스냅샷·알림부터 점검한다.
  Agent(PCE)는 목표를 받아 포지션 조회→예측 확인→최소잔액 임계 비교→
  자금집중 이체 제안까지 다단계로 수행하는 쪽으로, 이체·메모기록·지급
  제안은 자금 담당자 승인 전에는 실행되지 않는다. SAP Community 글은
  Agent를 2026년 4분기 Beta·2027년 1분기 GA 예정, PCE 전용 로드맵으로
  소개하고 전제로 BTP의 SAP AI Core를 적는다 — 정식 가용 릴리스와
  자격은 테넌트 기준으로 확인 필요. Public의 반제·전표 제안 에이전트와
  혼동하지 말고, "설명만 하는가, 제안까지 만드는가"로 경계를 가른다
  (SAP Community, What is the Cash Management AI Assistant in S/4HANA
  ba-p/14543663).

- **Asset Accounting Anomaly Detection Agent · Financial Consistency
  Analysis Agent(PCE)**: Financial Closing Assistant 아래 결산 점검
  에이전트다. 전자는 자산 회계에서 부정확·유효하지 않은 전기 후보를
  표시해 감사 대응을 돕고, 후자는 숨은 프로세스 불일치와 데이터
  오류를 드러낸다. 둘 다 전표 제안 에이전트와 달리 이상·불일치를
  찾아내는 쪽이므로, 표시된 건의 정정 전기·마스터 수정은 담당자가
  검토·승인한 뒤 실행하는 경계로 둔다. SAP Community 글은 PCE 2025
  FPS2 맥락에서 Early Adopter Care로 소개하고 GA는 2026년 4분기부터
  2027년 1분기까지 단계적 확대 예정으로 적으며, 에이전트별 최소
  릴리스는 SAP Note 3789370과 Discovery Center로 확인하라고 안내한다
  — Public 가용 여부와 자격은 테넌트 기준으로 확인 필요
  (SAP Community, Exploring AI in SAP Cloud ERP Private 2025 FPS2
  ba-p/14497888; SAP, Financial Closing Assistant).

- **Accounts Payable Assistant**: 지급 문의(Payment Inquiry Handling
  Agent)와 반제 제안(Receivables and Payables Clearing Agent)만으로
  설명하면 절반이다. SAP 소개 기준 이 어시스턴트의 범위는 여섯 갈래다
  — 지급 문의, 사전검증(속성·컴플라이언스·위험 점검 후 수정 제안),
  공급업체 은행계좌 검증, 지급 예외 표시·설명·라우팅, 거래처 분석
  (DPO·현금흐름·할인 기회), 거래처 명세 대사. 갈래들을 묶는 쪽이
  Accounts Payable Orchestration Agent다. 승인 경계는 갈래마다 다르다:
  분석·설명은 조회 권한이 중심이지만, 은행계좌 검증 결과로 마스터를
  바꾸거나 예외를 해소해 지급을 실행하는 단계는 담당자 승인이
  경계다. 특히 은행계좌 변경은 에이전트 제안만으로 반영하지 않고
  별도 확인 절차를 거치는 쪽으로 설계한다. PCE 2025 FPS2 맥락에서는
  Early Adopter Care로 소개되고 GA는 2026년 4분기부터 2027년 1분기까지
  단계적 확대 예정이며, Public 쪽 에이전트별 릴리스·자격은 테넌트
  기준으로 확인 필요 (SAP Community, Exploring AI in SAP Cloud ERP
  Private 2025 FPS2 ba-p/14497888; SAP News, AI Release Highlights
  Q3 2026).
- **Invoicing Assistant**: Accounts Payable Assistant와 헷갈리지만
  맡는 구간이 다르다. AP Assistant가 지급 문의·지급 예외처럼
  이미 전기된 채무의 뒤쪽을 본다면, Invoicing Assistant는 송장
  수취(capture), 중복 송장 탐지, 지급 제안(payment proposal)까지
  송장 처리 앞쪽을 자동화해 지급 일정까지 잇는 쪽으로 소개된다.
  승인 경계는 구간마다 나눈다: 송장 데이터 추출과 중복 의심
  표시는 에이전트가 해도 되지만, 계정지정·세금 판정을 확정해
  송장을 전기하거나 지급 제안을 확정하는 단계는 담당자 승인이
  경계다. 중복으로 표시된 송장을 지우는 판단도 마찬가지다.
  에디션·릴리스별 가용 범위와 자격은 테넌트 기준으로 확인 필요
  (SAP News, Enabling Autonomous Spend Management, Sapphire 2026;
  SAP, Joule Assistants).
- **Billing Assistant**: Invoicing Assistant가 매입 송장 쪽이라면
  Billing Assistant는 매출 청구 쪽이다. SAP 소개 기준 구성은 청구
  기한 목록(billing due list) 우선순위와 청구문서 생성(Billing
  Creation Agent), 비정상 세금 계산과 이상 청구 표시(Billing
  Anomaly Agent), 채권 쪽 청구 전기 오류 설명과 수정 제안(Billing
  Posting Agent), 분쟁이나 사용자 요청에 따른 청구 취소와 재발행
  (Billing Adjustment Agent), 오류 메시지 설명(Error Explanation
  and Resolution Agent), 프로젝트 청구 가격 검증(Project Billing
  Price Verification Agent)을 Billing Orchestration Agent가 묶는
  형태다. FI 담당자가 볼 지점은 청구문서가 회계전표로 넘어가는
  구간이다. 계정결정(VKOA)과 세금코드가 틀리면 청구문서는 만들어져도
  전기가 막히거나 매출과 부가세가 어긋난 채 전기되므로, 이상 표시와
  오류 설명은 에이전트가 해도 되지만 청구문서 생성 확정, 전기 확정,
  취소와 재발행 실행은 담당자 승인이 경계다. 특히 취소 후 재발행은
  매출 취소 전표와 세금 신고 금액에 닿으므로 분쟁 사유와 승인 기록을
  함께 남기는 쪽으로 설계한다. 에디션과 릴리스별 가용 범위, 자격은
  테넌트 기준으로 확인 필요 (SAP, Billing Assistant 공식 소개
  페이지).
- **Accounts Receivable Assistant(PCE 중심)**: 채권 회수, 분쟁 처리,
  여신 위험 관리를 묶는 오케스트레이션 계층으로, 연체 항목, 잔액,
  분쟁 케이스, 지급 약속, 재제출, 연락 이력을 거래처 단위로 모아
  보여 준다. 아래 에이전트들은 승인 경계가 서로 다르므로 한 덩어리로
  설명하지 않는다.
  - *Receivable Account Analysis Agent*: 잔액, 송장, 에이징, 분쟁,
    독촉 레벨을 모아 보여 주는 조회/설명 쪽이다. 데이터를 바꾸지
    않으므로 경계는 조회 권한 범위다.
  - *Collection Account Preparation Agent*: 회수 담당자가 거래처에
    연락하기 전에 계정 배경과 다음 조치 후보를 준비한다. 실제
    연락 내용과 조치는 담당자가 정한다.
  - *Dunning Insights Agent*: 지급 이력과 독촉 이력을 분석해 다음
    조치를 제안한다. 독촉 차단 설정/해제 같은 변경은 담당자 승인
    뒤에 실행하는 경계로 둔다.
  - *Dispute Creation Agent*: 거래처 메일이나 Joule 프롬프트에서
    분쟁 케이스를 만들고 문서와 중복 케이스를 검증한다. 케이스
    생성 자체가 데이터를 바꾸므로 생성 전 확인을 경계로 둔다.
  - *Dispute Resolution Agent*: 열린 분쟁 케이스를 맥락과 함께
    보여 주고 해결 다음 조치를 제안한다. 대변메모 같은 해결
    실행은 담당자가 승인한다.
  - *Collections Email Outreach Agent*: 연체 회수 메일을 작성해
    발송하는 쪽이라 회사 밖으로 나가는 실행이다. 발송 전 담당자
    검토를 경계로 두지 않으면 문안과 금액이 그대로 거래처에
    나간다.
  SAP Community 글은 PCE 2025 FPS2 맥락에서 이 어시스턴트와
  에이전트들을 Early Adopter Care로 소개하고 GA는 2026년 4분기부터
  2027년 1분기까지 단계적 확대 예정으로 적으며, 최소 릴리스는
  SAP Note 3789370과 Discovery Center로 확인하라고 안내한다.
  Public 쪽은 Dispute Resolution Agent와 Accounts Receivable
  Agent의 베타 소개가 있어, 에디션별 가용 여부와 자격은 테넌트
  기준으로 확인 필요 (SAP, Accounts Receivable Assistant;
  SAP Community, Exploring AI in SAP Cloud ERP Private 2025 FPS2
  ba-p/14497888, SAP UX Q1/2026 Update Part 3 ba-p/14320120).

- **Recurring Receivables Assistant**: Accounts Receivable
  Assistant가 일반 채권 회수 쪽이라면 이쪽은 구독·반복 청구
  (BRIM) 쪽이다. SAP 소개 기준 구성은 구독 계약 변경
  (Subscription Lifecycle Agent), 통합청구(Convergent Invoicing)
  청구 오류 탐지와 수정(Convergent Invoice Execution Agent),
  회수 우선순위와 다음 조치 제안(Collection Insights Agent),
  계약계정 연체 위험 점수 설명(Contract Account Risk Insights
  Agent), 미확인 입금 탐색과 오배분 재배정 제안(Contract
  Accounting Payment Resolution Agent)을 묶는 형태다. FI 담당자가
  볼 지점은 청구 수정과 입금 재배정이 계약계정 잔액과 매출
  전기, 부가세에 닿는 구간이다. 오류 탐지, 위험 점수 설명,
  회수 우선순위 제안은 에이전트가 해도 되지만 청구서 수정
  실행, 구독 계약 변경 확정, 오배분 입금 재배정 실행은 담당자
  승인이 경계다. 특히 청구 수정은 취소와 재발행으로 이어져
  매출 취소 전표와 세금 신고 금액에 닿으므로 수정 사유와 승인
  기록을 함께 남긴다. SAP Community 글은 PCE 2025 FPS2 맥락에서
  Early Adopter Care로 소개하고 GA는 2026년 4분기부터 2027년
  1분기까지 단계적 확대 예정으로 적으며, 최소 릴리스는 SAP Note
  3789370과 Discovery Center로 확인하라고 안내한다. 에디션별
  가용 여부와 자격은 테넌트 기준으로 확인 필요 (SAP Community,
  Exploring AI in SAP Cloud ERP Private 2025 FPS2 ba-p/14497888;
  SAP, Recurring Receivables Assistant 공식 소개 페이지).
- **Tax and Compliance Assistant**: 세무와 규제 준수를 묶는
  어시스턴트로, SAP 소개 기준 전 세계 세무와 규제 준수, 현지
  업무 관행을 자율적으로 운영하는 쪽이다. SAP Community 글은
  BEPS Pillar 2와 글로벌 e-invoicing 의무를 대표 범위로 적고,
  SAP Joule Assistants 목록에서는 세무 준수와 규제 요건 관리로
  소개한다. FI 담당자가 볼 지점은 DRC eDocument 오류 해결,
  법정 보고 분석처럼 이미 있는 에이전트들과 이 어시스턴트의
  역할 구분이다. 법령 변경 모니터링, 오류 원인 설명, 보고
  분석은 에이전트가 해도 되지만 세금 처리 판단 확정, 신고
  제출 실행, e-invoicing 재전송 확정은 담당자 승인이 경계다.
  세무 쪽은 깊게 단정하지 않고, 가용 상태(Early Adopter Care
  여부 포함)와 에디션별 범위는 테넌트 기준으로 확인 필요
  (SAP, Tax and Trade Management 공식 소개 페이지; SAP
  Community, SAP Joule Assistants Plug & Play ba-p/14511969).
- **Financial Consolidation Assistant**: Financial Closing
  Assistant가 개별 회사 결산 쪽이라면 이쪽은 그룹 연결결산
  쪽이다. SAP 소개 기준 구성은 법인별 제출 데이터 수집,
  검증, 제출을 돕는 Financial Consolidation Data Submission
  Agent, 기간, 버전, 속성, 언어에 걸친 연결 기준정보를 비교,
  유지하는 Financial Consolidation Master Data Agent, 그리고
  이를 묶는 Financial Consolidation Orchestration Agent다.
  FI 담당자가 볼 지점은 제출 전 검증 오류가 로컬 계정에서
  그룹 보고항목으로의 매핑, 내부거래 파트너 정보 누락에서
  주로 나온다는 점이다. 오류 탐지와 수정 제안, 기준정보
  차이 설명은 에이전트가 해도 되지만 제출 확정, 연결
  기준정보 변경 확정, 연결 실행과 조정 전표 확정은 담당자
  승인이 경계다. SAP는 단계적 GA가 진행 중이라고 소개하며,
  에디션별 가용 여부와 자격은 테넌트 기준으로 확인 필요
  (SAP, Financial Consolidation Assistant 공식 소개 페이지;
  SAP, Joule Assistants for Finance 공식 소개 페이지).
- **Overhead Accounting Assistant**: 간접비 배부와 정산 쪽
  어시스턴트로, SAP Connect 2026 안내 기준 배부 정의 유지,
  원가센터와 손익센터 대량 변경, 통계키피겨(SKF) 유지,
  배부 결과와 통계 분석을 지원할 예정이다. FI, CO 담당자가
  볼 지점은 배부 사이클과 정산 규칙 변경이 기간 말 원가
  흐름 전체에 닿는다는 점이다. 배부 결과 설명, 이상치 탐지,
  변경 후보 제안은 에이전트가 해도 되지만 배부 정의와 정산
  규칙 변경 확정, 원가센터와 손익센터 대량 변경 실행,
  배부와 정산 실행은 담당자 승인이 경계다. 안내 문구가
  예정형이라 정식 출시 시점과 에디션별 범위는 확인 필요
  (SAP, SAP Connect 2026 Innovation News Guide; SAP,
  Joule Assistants for Finance 공식 소개 페이지).
- **Revenue Recognition Assistant**: Billing Assistant가 청구문서
  생성과 전기 구간이라면 이쪽은 수익인식 판단 구간이다. SAP 소개
  기준 구성은 결산을 막기 전에 수익 회계 오류를 탐지, 진단하는
  Revenue Accounting Closing Agent, IFRS 15 기준 복수요소계약
  (MEA) 결합 후보를 분석, 제안하는 Revenue Recognition Contract
  Combination Agent, 판매와 서비스 거래의 이벤트 기반 수익인식
  설정과 계산을 설명하는 Revenue Recognition Insights Agent
  (Sales, Services)를 묶는 형태다. 거래처별, 기간별 계약을 여러
  SAP 애플리케이션에 걸쳐 검토해 MEA 결합 후보를 제안하고,
  제안마다 적용한 수익인식 지침과 정책 인용을 붙이며, "왜 숫자가
  안 맞는가, 왜 매출이 전기되지 않았는가" 같은 질문에 답한다.
  FI 담당자가 볼 지점은 결합 판단이 수행의무 식별과 거래가격
  배분, 계약자산과 계약부채 잔액으로 이어지는 구간이다. 계산
  설명, 오류 탐지, 결합 후보와 수정 단계 제안은 에이전트가 해도
  되지만 MEA 결합 확정, 수익인식 정책 판단 확정, 정정 실행은
  담당자 승인이 경계다. SAP 소개도 정정 실행은 사람 승인 뒤로
  적는다. 이벤트 기반 수익인식 자체의 설정과 분개는
  references/02의 EBRR 구간과 함께 본다. 정식 출시 시점과
  에디션별 가용 범위, 자격은 테넌트 기준으로 확인 필요
  (SAP, Revenue Recognition Assistant 공식 소개 페이지).
- **Financial Planning Assistant**: 계획, 전망 구간이다. 변화 신호를
  감지해 사업 영향을 분석하고 실행안을 추천하는 형태로 소개되며,
  SAP Enterprise Planning과 Analytics Cloud 기반 연속 계획과 닿는다.
  영향 분석과 시나리오, 실행안 추천은 에이전트가 해도 되지만 계획
  확정과 예산 반영은 담당자 승인이 경계다. 정식 출시와 에디션별
  범위는 확인 필요 (SAP, Joule Assistants for Finance 공식 소개
  페이지; SAP Community ba-p/14511969).
- **Expense Management Assistant**: 경비 보고와 환급 구간이다.
  영수증부터 환급까지 경비 보고 자동화를 지향하며, Concur 쪽
  Expense Automation, Validation Agent와 닿는다. 경비 초안 작성과
  정책 위반 탐지, 수정 안내는 에이전트가 해도 되지만 제출, 승인과
  환급 확정은 담당자 승인이 경계다. 정식 출시와 에디션별 범위는
  확인 필요 (SAP, Joule Assistants 공식 소개 페이지; SAP Concur,
  Joule with SAP Concur).
- **Disclosure Assistant**: 외부 공시 마지막 구간이다. SAP Enterprise
  Financial Consolidation 안에서 데이터 수집, 태깅 제안, 서술 초안,
  발행 전 정합성 검증을 돕는 형태로 소개되며, Early Adopter Care는
  2027년 1분기 예정으로 안내됐다. 초안과 태깅 제안, 정합성 점검은
  에이전트가 해도 되지만 공시 내용 확정과 발행 승인은 담당자 경계다.
  기존 SAP Disclosure Management와 같은 제품으로 단정하지 않는다
  (SAP Connect 2026 Innovation News Guide; SAP Community ba-p/14517134).

### 프로젝트 재무 보고서 · Margin Analysis (Public)

- Public의 Margin Analysis는 Universal Journal(`ACDOCA`) 기반이라 원가·수익이
  전기 시점에 시장세그먼트까지 붙어, 기간 말 별도 정산 없이 재무와 맞는다.
  계획 데이터도 Universal Journal 쪽(`ACDOCP`)에서 읽으므로, 고객 프로젝트
  계획이 안 보이면 먼저 *Sync with Finance*(진행 중 계획)·*Update Baseline*
  (기준 계획) 동기화부터 확인한다. EAC는 *Review Customer Projects*(`F1659`)에서
  ETC를 고친 뒤 *Transfer Project Forecast to Finance*(`F7292`)로 넘겨야
  계획 범주 `PRO03`로 반영된다.
- 주요 앱: *Project Profitability Overview*(`F2794`, 매출·마진·WIP KPI,
  회사코드 통화만 지원), *Project Financial Booklet – Professional Services*
  (`F7479`), *Project Financial Booklet – Projects with Revenue*(`F8698`,
  ETO·프로젝트 기반 판매), *Projects – Plan/Actuals (New Version)*(`F9661`,
  전 프로젝트 유형의 G/L 전표·잔액). 투자 프로젝트용 booklet(`F9819`)은
  2702 예정으로 소개됐으니 현 릴리스 제공 여부는 확인 필요. 구 앱
  `W0052`·`F0961`·`W0080`·`F2334`는 위 앱들로 대체되어 단계적으로
  deprecated 예정이다.
- **함정 — booklet에 실적이 안 보이는 경우**: `F7479`·`F8698`의 지표는
  재무제표버전(FSV) `YPS2`의 semantic tag(예: 실제원가는 `ACT_COST`)로
  G/L 계정을 묶어 계산한다. `F9661`에는 보이는데 booklet에 없으면 대개
  그 계정이 `YPS2`에 매핑되지 않은 것이다. 자체 CoA를 쓰면 `YPS2`를 복사해
  자체 FSV를 만들고, 변경 뒤에는 *Replicate Runtime Hierarchy*를 반드시
  실행한다. 대차대조표 계정에 `ACT_COST`를 붙이지 않는다(프로젝트 재고 관련 제외).
- 계획원가·계획수익 분류는 semantic tag가 아니라 원가요소 범주
  (수익은 `11`/`12`, 계획 범주 `PRO01`)로 갈리므로, 계획 화면과 booklet
  숫자가 다르면 동기화 여부 다음에 이 분류 차이부터 본다. 작업패키지에
  수기로 넣은 경비 계획수익은 재무 계획으로 넘어가지 않고 계획원가와
  같게 잡힌다 (SAP Community, Project Financial Reports in Margin
  Analysis, ba-p/14542842).

### 확장 기술 — 유효성·대체, User-Exit, SMOD/CMOD, BAdI, BTE

"전표 값이 왜 이렇게 들어갔나"를 설명하려면 활성 확장 목록부터 본다.
검토 순서는 설정(유효성·대체) → BTE·BAdI → Customer Exit → Form User-Exit → 수정.

| 기술 | 관리 | 특징 |
|---|---|---|
| 유효성 점검·대체 | `GGB0`/`GGB1`, 활성화 `OB28`/`OBBH`, Exit 폼 `ZGGBR000`/`ZGGBS000` | 설정 중심. 호출점 1 헤더·2 라인·3 전체 전표. **CMOD와 무관** |
| Form User-Exit | SAP 프로그램 안 빈 FORM (예: SD `RV61AFZB`) | 수정 키 필요 |
| Customer Exit | `SMOD`(SAP 정의 카탈로그·조회) / `CMOD`(고객 프로젝트·활성화) | 고객 인클루드 `ZX…`에 코드, 수정 키 불필요 |
| BAdI | `SE18`/`SE19`, Enhancement Spot | 객체지향·다중 구현. 예: `AC_DOCUMENT` |
| BTE | `FIBF` (P/S·Process 모듈) | FI 전용 이벤트. 예: `00001030`, `00001120` (확인 필요) |

**SMOD / CMOD 요점**
- Enhancement 하나에 컴포넌트 4종: 함수 Exit(`CALL CUSTOMER-FUNCTION 'nnn'` →
  `EXIT_<프로그램>_<nnn>` 안의 `INCLUDE ZX…`), 화면 Exit(`CALL CUSTOMER-SUBSCREEN`),
  메뉴 Exit(`+` 기능코드), 테이블 Exit(`CI_…` 인클루드).
- 프로젝트가 비활성이면 `CALL CUSTOMER-FUNCTION`은 건너뛴다. 비활성화는 코드를 지우지
  않고 호출만 멈추므로 장애 시 차단 스위치로 쓴다.
- 하나의 Enhancement는 한 프로젝트에만 할당된다. 할당이 안 되면 `MODACT`에서 기존 프로젝트를 찾는다.
- 활성 Exit 조회: `MODATTR`(프로젝트·활성 상태) → `MODACT`(프로젝트↔Enhancement) →
  `MODSAP`(Enhancement·컴포넌트).
- FI·CO에서 자주 보는 Enhancement (번호·내용 확인 필요): `FEB00001` EBS 반제·배정,
  `F050S001`~ FI IDoc, `RFKORIEX` 통지서, `COPA0001` CO-PA, `AFAR0004` 고객 감가상각.
- 함정: 운송에 프로젝트 활성 상태가 빠져 개발에선 되고 운영에선 안 된다.
  S/4 전환 뒤 해당 프로그램이 Fiori 앱·새 API로 대체돼 Exit를 타지 않는 경우가 있다
  (Simplification Item·ATC로 점검, 확인 필요).

**에디션**
- ECC: 위 다섯 가지 모두 사용.
- PCE: 모두 사용 가능하지만 Clean Core상 공개 BAdI 우선. 전환 시
  "활성 CMOD·BTE 목록 → 업무 필요성 → 표준·공개 BAdI 대체 가능 여부"를 정리한다.
- Public: User-Exit·SMOD/CMOD·BTE 불가. 유효성·대체는 *Manage Substitution and
  Validation Rules* 앱, 코드 확장은 공개 BAdI(Custom Logic) 또는 Developer Extensibility.

### IFRS 18 — SAP 자문 노트 4건과 에디션별 접근

IFRS 18은 IAS 1을 대체해 2027년 1월 1일 이후 시작하는 회계기간부터
적용되고 소급 적용되므로, 2027년 재무제표의 비교 수치는 2026년 숫자를
새 표시 방식으로 다시 보여주는 것이다. 손익을 영업·투자·재무·법인세·
중단영업 범주로 나누고 영업손익과 재무·법인세 차감 전 손익이라는
필수 소계를 둔다. 측정 방식이 아니라 표시·공시 방식의 변경이며,
SAP에서는 연결보다 먼저 재무회계 쪽 분류(비용 범주, 외화평가,
현금흐름 분류, 계정 계층)에서 일이 생긴다.

**자문 노트 체계** — 총괄 노트 아래 에디션별 노트가 갈린다.
답변할 때는 먼저 어느 에디션 노트 기준인지 밝히고, 다른 에디션
노트의 문구를 그대로 옮겨 적용하지 않는다.

| 노트 | 대상 |
|---|---|
| `3670330` | 총괄(umbrella) |
| `3694359` | S/4HANA Cloud Public Edition |
| `3696338` | Private Cloud / S/4HANA on-premise |
| `3700153` | SAP ERP |

- Public 노트는 2026년 중 전환을 시작해 시스템 설정 점검과
  마스터데이터 정비를 하라고 권고한다. Private·ERP 노트는 여기에
  감사인과 상의하라는 문구를 더한다. 즉 준비 시점은 적용 연도가
  아니라 그 전해인 2026년이다.
- 일부 내용은 고객 협의로 다듬는 중이라고 노트 스스로 밝히므로,
  설계 확정 전에는 노트 최신본을 다시 확인한다 (확인 필요).

**범주를 어디에 담는가**
- Public: 비용 범주 분류에 기능영역(Functional Area) 사용을
  SAP가 권고한다. 스콥 아이템 `J58`·`J55`를 쓰는 고객은 이미
  활성화된 경우가 많고, 추가 기능영역은 SSCUI `102363`으로 만든다.
  계정 자체로 범주가 정해지는 경우는 G/L 계정도 몫을 나눈다.
  핵심 질문은 기능영역을 쓸 수 있는지가 아니라, 지금 기능영역
  배정이 IFRS 18이 요구하는 의미와 맞는가이다. 느슨하게 운영해
  왔으면 기술 구축이 아니라 데이터 정비 과제가 된다.
- 재무제표버전 계층: Public 노트는 Manage Global Hierarchies에서
  보고 노드 하나는 기능영역 기준이거나 G/L 계정 기준이어야 하고
  한 노드 안에 둘을 섞을 수 없다고 적는다(노드마다 기준을 달리하는
  것은 가능). Private·온프레 노트는 기능영역·G/L 계정·조합으로
  구조화한다고 적고 노드 단위 제약을 적지 않는다. 어느 쪽이
  틀렸다고 단정하지 말고, 자기 시스템에서 동작을 시험한 뒤
  계층 설계를 확정한다.
- 2608에 샘플 계층 `YPL0`(기능별)·`YPL1`(성격별) 제공이
  예정돼 있다. 둘 다 고객 맞춤 작업이 필요하고 Manage Global
  Hierarchies에서 유지보수하며 Manage Financial Statement Versions
  앱에서는 편집할 수 없다. 조회는 Public이 Financial Statements
  Review Booklet(`F8587`), Private·온프레가 Balance Sheet/Income
  Statement(`F0708`)이며, Private·온프레는 `OB58`로 버전을
  만드는 길도 있다.

**외화손익·현금흐름·MPM**
- 외화손익은 발생시킨 항목의 범주를 따라 표시한다. 매출채권·
  매입채무 외화손익은 영업, 현금·현금성자산은 투자, 발행 사채는
  재무가 예시다. Advanced Valuation은 평가 단계의 semantic tag로
  화폐성 항목을 분류하고 단계마다 미실현손익 계정을 둔다.
  고전 평가를 유지하면 Public은 SSCUI `100297`, Private·온프레는
  `OB09`로 미실현손익 계정을 바꾸고, 반제 때 생기는 실현
  외화손익은 거래키 `KDF`에 계정을 나눠 배정할 수 있다.
- 현금흐름: 영업손익에서 출발하는 조정(reconciliation)이
  의무화·표준화된다. 이자·배당 분류 선택은 제한되며, 특정
  주요사업활동(specified main business activities)이 있는지에
  따라 갈린다. 없는 기업은 이자·배당 수취는 투자, 이자·배당
  지급은 재무로 분류한다. 있는 기업은 이자 수취·이자 지급·배당
  수취를 각각 하나의 범주로 분류하고 배당 지급은 재무로 둔다.
  이 구분을 빼고 외운 요약은 모든 기업에 맞지 않으니 자기 사례를
  먼저 확인한다. SAP 방향은 G/L 계정·기능영역·금융거래유형 등
  차원 조합으로 보고 규칙을 거는 것이며, 노트 `3737199`가 그
  종단 간 과정을 다룬다.
- 경영진 정의 성과지표(MPM)는 주석에 단일 공시와 가장 가까운
  IFRS 소계와의 조정이 필요하고 감사 대상이다. Public 노트는
  재무회계 주석 콘텐츠를 제공하지 않으므로 MPM용 추가 콘텐츠도
  제공하지 않으며, 분석 기능으로 고객이 조립해야 한다고 밝힌다.
  릴리스가 해결해 주는 항목이 아니므로, 공표해 온 MPM 목록과
  정의 합의부터 일찍 시작한다.
- 기능별 표시를 택하면 성격별 공시가 주석에 따라오는데 대상은
  감가상각·무형자산상각·종업원급여·손상·재고 평가손실 다섯
  범주다. SAP 접근은 주석 범주용 재무제표버전을 따로 두고
  리포트 빌더에서 기능영역·G/L 계정 필터를 거는 방식이다.
- Group Reporting: 연결 손익계산서와 간접법 현금흐름 구조를
  새 표시 요건에 맞추는 콘텐츠 변경이 예정돼 있다. 신규 클라우드
  고객은 기본으로 받지만 기존 고객은 자체 설정을 덮지 않도록
  자동으로 받지 않으므로, 채택 검토를 따로 계획한다. 법인마다
  같은 거래를 다르게 분류하면 연결 단계에서 고칠 수 없으니,
  분류는 법인 재무회계에서 먼저 맞아야 한다.
- TRM까지 닿는다. Private 노트는 관련 영역에 Treasury and
  Risk Management를 적고, Public 2608 CBC에는 TRM용 스콥
  아이템 `83D`와 기능영역 `YB60`(영업)·`YB61`(투자)·
  `YB62`(재무) 기준 콘텐츠가 있다. 자세한 내용은 config
  사이트 프로세스 자금 노드를 본다.

근거: SAP Community, IFRS 18 in SAP S/4HANA: reading the four
advisory notes side by side (ba-p/14490251) — SAP 자문 노트
`3670330`·`3694359`·`3696338`·`3700153`·`3737199`를 나란히 읽은
정리이며, 노트 원문 자체는 SAP Support Portal에서 확인한다.
우리 책: [4권 06-08 재무제표](https://wikidocs.net/499884),
[1권 02-20 재무제표버전 정의](https://wikidocs.net/449005).

### 기준정보관리(MDM) — MDG, Reltio, 솔루션 없이 설계

마스터 등록은 전표를 만들지 않지만 이후 전표의 계정·귀속을 정한다(BP 조정계정,
자재 평가클래스, 관계회사). 중복 거래처는 채권·채무 분산과 이중 지급으로, 계좌 무단
변경은 지급 사기로 이어지므로 거래처·계좌부터 통제한다.

**솔루션 (2026-12 확인)**

| 솔루션 | 범위 | 유의점 |
|---|---|---|
| MDG on S/4HANA (온프레미스/PCE) | 고객·공급업체·제품·재무·설비·리테일, 고객 정의 객체 | 허브(별도 시스템) 또는 공동 배치. 라이선스 확인 필요 |
| Public Edition용 MDG | BP·제품의 통합(중복 정리)·대량처리·품질관리 | 이 세 기능은 추가 라이선스. 재무 마스터·중앙 승인 지원은 교육자료에 언급이 없어 확인 필요 |
| SAP Reltio | SAP·비SAP 데이터 통합 | 2026-05 인수 완료. Business Data Cloud에 통합 예정, 단독 제품도 당분간 유지 |
| MDG cloud edition (BTP) | BP 핵심 속성 | **단종 공지**. 기존 구독은 계약 종료까지, 갱신 불가. 신규 제안에서 제외 |

- NetWeaver MDM은 구세대 제품이라 신규 도입 대상이 아니다(유지보수 종료 시점 확인 필요).

**솔루션 없이 설계** (SAP 1~2대면 먼저 검토)
- 흐름: 신청 → 중복 점검(사업자번호·계좌·명칭) → 주관부서 승인 → 단일 창구 등록 →
  주변 시스템 배포·수신 확인 → 정기 점검(중복·미사용·필수값 누락).
- 먼저 정할 것: 마스터별 원천 시스템 한 곳, 필드 단위 데이터 오너(조정계정·지급조건·계좌는
  FI), 의미를 넣지 않은 코드, 승인 방식(그룹웨어·워크플로·CBO), 품질 지표.
- 직무 분리: 신청·승인·등록을 나누고, 계좌 변경자와 지급 실행자는 반드시 분리한다.
  ECC·PCE는 민감 필드 이중 승인으로 확인 전 지급을 막고, `CDHDR`/`CDPOS`로 변경을 점검한다.
- MDG를 검토할 신호: SAP가 여러 대, 비SAP 배포 대상이 많음, 법인별 코드가 다름,
  승인 단계·이력 요건이 복잡함.
- 함정: 코드 표준·오너 없이 솔루션부터 도입, 중복 정리 없이 이관, 긴급 등록의 사후 승인
  누락, 배포 실패 방치(인터페이스 전표 오류로 나타남).

근거: [MDG cloud edition FAQ](https://pages.community.sap.com/topics/master-data-governance/faq),
[Reltio 인수 완료](https://news.sap.com/2026/05/sap-completes-acquisition-of-reltio/),
[MDG 배치 방식](https://learning.sap.com/courses/introducing-sap-master-data-governance/describing-deployment-options-and-landscapes),
[Public Edition용 MDG](https://learning.sap.com/courses/introducing-sap-master-data-governance/introducing-sap-s-4hana-cloud-public-edition-for-master-data-governance).
절 링크: Process Guide 01-02. 마스터 관리 <https://wikidocs.net/499842>,
Configuring 03-03. CVI 통합 설정 <https://wikidocs.net/449015>

## 3. 답변 템플릿

- ECC: 기존 T-code·IMG 경로, 전환 시 호환성 영향
- PCE/on-premise: Fiori 앱·CDS·IMG 병행 여부
- Public: CBC activity·앱·공개 API·확장 제약
- 공통: 회계 분개, 마스터·조직, 권한, 감사추적

**초보 팁**: Public Cloud에서 "T-code가 안 보인다"면 Fiori 앱 대체 여부와
CBC/Clean Core 제약부터 점검한다.

참고: [Config Compare](https://hunykang.github.io/sap-config-compare/),
[SAP Help – S/4HANA Cloud](https://help.sap.com/docs/SAP_S4HANA_CLOUD)
