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

## 3. 답변 템플릿

- ECC: 기존 T-code·IMG 경로, 전환 시 호환성 영향
- PCE/on-premise: Fiori 앱·CDS·IMG 병행 여부
- Public: CBC activity·앱·공개 API·확장 제약
- 공통: 회계 분개, 마스터·조직, 권한, 감사추적

**초보 팁**: Public Cloud에서 "T-code가 안 보인다"면 Fiori 앱 대체 여부와
CBC/Clean Core 제약부터 점검한다.

참고: [Config Compare](https://hunykang.github.io/sap-config-compare/),
[SAP Help – S/4HANA Cloud](https://help.sap.com/docs/SAP_S4HANA_CLOUD)
