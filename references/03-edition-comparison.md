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

## 3. 답변 템플릿

- ECC: 기존 T-code·IMG 경로, 전환 시 호환성 영향
- PCE/on-premise: Fiori 앱·CDS·IMG 병행 여부
- Public: CBC activity·앱·공개 API·확장 제약
- 공통: 회계 분개, 마스터·조직, 권한, 감사추적

**초보 팁**: Public Cloud에서 "T-code가 안 보인다"면 Fiori 앱 대체 여부와
CBC/Clean Core 제약부터 점검한다.

참고: [Config Compare](https://hunykang.github.io/sap-config-compare/),
[SAP Help – S/4HANA Cloud](https://help.sap.com/docs/SAP_S4HANA_CLOUD)
