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

### eDocument / DRC · 워크플로 · AI
- 세무당국 승인 eDocument는 원문 취소 대신 정정 문서. 표준 취소 제한을 BAdI로 우회하면
  승인 상태와 취소 상태가 불일치할 위험.
- 발생엔진은 전액/차액 전기 구조를 구분해 수기 역분개 혼동을 피한다.
- Joule 등 AI 에이전트 가용 범위는 에디션·릴리스·권한·Human-in-the-loop 거버넌스에 따라 다르다.

## 3. 답변 템플릿

- ECC: 기존 T-code·IMG 경로, 전환 시 호환성 영향
- PCE/on-premise: Fiori 앱·CDS·IMG 병행 여부
- Public: CBC activity·앱·공개 API·확장 제약
- 공통: 회계 분개, 마스터·조직, 권한, 감사추적

**초보 팁**: Public Cloud에서 "T-code가 안 보인다"면 Fiori 앱 대체 여부와
CBC/Clean Core 제약부터 점검한다.

참고: [Config Compare](https://hunykang.github.io/sap-config-compare/),
[SAP Help – S/4HANA Cloud](https://help.sap.com/docs/SAP_S4HANA_CLOUD)
