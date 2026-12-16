# 01. FI 코어 아키텍처와 전표 메커니즘

## 1. 핵심 모델

FI는 회사코드·원장·회계연도·기간·통화·계정과목표를 기준으로 외부보고를 만든다.
S/4HANA에서는 Universal Journal `ACDOCA`가 G/L, CO, AA, ML 데이터를 단일
line-item 원장으로 통합한다. `BKPF`는 전표 헤더, `BSEG`는 호환성과 일부 전표 항목
조회에 쓰이며, 실제 사용 가능 필드는 릴리스와 앱/CDS에 따라 확인한다.

- **입력뷰(entry view) vs 원장뷰(ledger/G/L view)**: `BSEG`는 입력한 그대로의
  전표 항목(항목번호 `BUZEI` 3자리, 전표당 최대 999건)이고, `ACDOCA`는 원장
  (`RLDNR`)별로 문서분할과 원장 특정 전기가 반영된 항목(항목번호 `DOCLN` 6자리)이다.
  두 뷰의 줄 수가 다른 것은 오류가 아니다. 원장뷰에서 분할돼 늘어난 줄을
  매입채무 미결항목이 하나 더 생긴 것으로 읽지 않는다. 미결항목·반제·지급
  상세는 입력뷰 쪽, 원장·세그먼트·손익센터 기준 잔액은 원장뷰 쪽으로 본다.
- **선행원장·병행원장**: 선행원장(표준 기본값 `0L`)은 모든 회사코드에 배정되고
  같은 회계연도 변형을 쓰며, 연결결산(Group Reporting)의 기준이다. 병행원장은
  IFRS와 현지 회계기준처럼 회계원칙별로 금액을 따로 계산·저장한다. 표준원장은
  스코핑이 끝나면 추가·삭제할 수 없으므로, 필요 없는 원장을 미리 켜 두면
  결산을 모든 표준원장에서 실행해야 하는 부담만 남는다.
- **Universal Parallel Accounting(UPA)**: 원장별로 원가 요율·배부·정산 규칙·
  자재 가격까지 다르게 평가하는 기능이다. Public Cloud에서는 항상 활성화돼
  있고, PCE·on-premise에서는 비즈니스 기능으로 활성화한다(활성화 여부 확인 필요).
  UPA가 없으면 병행원장도 선행원장 평가액을 그대로 가져오는 경우가 있어,
  원장 간 금액이 같다고 해서 설정이 틀린 것은 아니다.
- **확장원장(extension ledger)**: 표준원장에 배정돼 관리회계용 차이(delta) 항목만
  저장하고 법정 보고에는 영향을 주지 않는다. Public Cloud 기본값은 관리회계
  확장원장 `0C`와 약정(commitment) 확장원장 `0E`다. 확장원장 보고는 기준
  표준원장과 확장원장을 합쳐 보여주므로, `ACDOCA`에서 확장원장 행만 합산하면
  기준원장에서 상속되는 금액이 빠져 잔액이 틀린다.
- **그룹평가원장 `4G`**: 회사 간 거래의 이익을 거래 단위로 제거해 그룹 관점
  관리 보고를 만드는 원장이다. 연결결산의 기준은 선행원장이므로 `4G`를
  연결결산 기준으로 쓰지 않는다. Public Cloud에서는 초기 스코핑 때 스콥
  아이템 `5W2`로만 추가할 수 있고 삭제는 지원되지 않는다(지원 범위는
  SAP Note 3100892·3093830 확인).

출처: SAP Community, Ledger Setup and its Role in Management Accounting in
SAP S/4HANA Cloud
<https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/ledger-setup-and-its-role-in-management-accounting-in-sap-s-4hana-cloud/ba-p/14299804>

## 2. 조직구조와 글로벌 세팅

- **글로벌 기본**: 국가 정의(`OY01` – 일자 포맷, 소수점, Tax Procedure),
  국가별 점검 규칙(`OY17` – 우편번호, 은행계좌, 세금번호 길이·체크),
  지역코드(`OVK2`), 측정단위(`CUNI`).
- **기업구조**: Company ↔ Company Code 연결. FI 직접 전표용 기본 여신관리영역은
  영업조직별 여신관리영역과 구분한다.

## 3. 진단 순서

1. 전기일·회사코드·원장·통화·세금코드
2. 전표 헤더와 line item: 계정, Dr/Cr, 금액, 세그먼트, 손익센터·코스트센터·오더·수익성 특성
3. 고객/공급업체/자산 보조원장과 G/L 조정계정 대조
4. 미결항목·반제 문서·환율·기간 잠금(`OB52`)

## 4. 대표 분개

| 이벤트 | 차변 | 대변 |
|---|---|---|
| 고객 청구 | 매출채권 | 매출·부가세예수금 |
| 공급업체 송장 | 비용/재고·부가세대급금 | 매입채무 |
| 일반 지급 | 매입채무 | 은행 |
| 자산 취득 | 자산 | 공급업체/은행 |

전기키는 화면·국가·프로세스에 따라 다르므로 계정유형(`A`, `D`, `K`, `M`, `S`)과
전표 시뮬레이션을 함께 확인한다.

## 5. 전표 통제 · 임시전표 · Special G/L · 반제

- **통제 요소**: 전표유형, 전기키, 계정유형, 필드상태그룹, 전기기간 오픈/클로즈(`OB52`).
- **임시전표(Parked Document)**: ECC/PCE는 `FBV0` 헤더 변경과 `OBD1` 설정에 따라
  전기 전 전기일 변경이 가능하다. Public Cloud는 Flexible Workflow(Verify) 중심으로
  승인이 동작한다.
- **Special G/L**: 선수금·선급금·어음·보증금 등은 일반 조정계정(`KNB1-AKONT` /
  `LFB1-AKONT`)과 분리하기 위해 Special G/L 지시자와 대체 조정계정을 쓴다.
- **미결항목 반제**: `F-03`, `F-28`, `F-53`, `F-04`, 자동반제(`F.13`).
  반제는 잔액을 0으로 만드는 것이 아니라 원 미결항목·반제 문서·반제일·환차손익을
  남기는 통제다.

## 6. 자금 수납 · 자동지급 · 발생엔진

- **입금/미식별 입금**: 표준 `EBS` / `FEBAN` / Fiori *Manage Bank Statements*로 매핑.
  - 국내 CBO 패턴(고객별 확장): `입금 → 가계정(기타유동부채) 자동분개 →
    거래처 Mapping(금액 일치 검증) → 자금승인(조정계정 채권 반제)` 3단계.
    승인 후 취소는 반드시 **자금승인 취소 → Mapping 취소** 역순.
- **자동지급 `F110`**: 지급방법, 하우스뱅크(`FBZP`), 은행계좌관리(BAM)의
  `(하우스뱅크 ID + 계좌 ID)` 쌍이 일치해야 실행된다.
- **발생엔진(Accrual Engine)**:
  - 전액 전기(Full Posting): 직전 기간 발생액을 부호 반전 후 당기 금액을 전기 →
    수기 역분개를 추가하면 **이중 반전**.
  - 차액 전기(Delta Posting): 증감 차액만 전기 → 역분개 없음.
  - 두 갈래를 구분한다. **수기 발생(Manual Accruals)**은 계약형 기준 데이터를
    발생 객체(accrual object)로 만들고 기간 실행(`ACEPOSTINGRUN`, 애플리케이션
    컴포넌트 `ACAC`)으로 전기한다. **구매오더 발생(Purchase Order Accruals)**은
    구매오더 품목이 발생 객체로 넘어와 계획원가(`PLNCST`)에서 실제원가(`ACTCST`)를
    뺀 차액(`ACCRL`, 음수면 0)을 기간 발생액으로 계산한다. 입고·송장이 이미
    비용을 잡은 부분까지 다시 발생시키면 이중 계상이 된다.
  - S/4HANA 발생엔진 전기는 Universal Journal(`ACDOCA`) 라인아이템으로만
    저장되므로, 대사할 때는 발생 객체 잔액과 `ACDOCA` 전기 내역을 함께 본다.

## 7. Business Partner · CVI

S/4HANA에서는 고객·공급업체를 Business Partner(BP)로 생성·변경하는 것이
표준 진입점이다. ECC 전환 전에는 CVI(Customer/Vendor Integration)로 기존
고객·공급업체를 BP와 동기화해 두어야 한다 (SAP Note 2265093).

- **역할**: 고객 회계 `FLCU00`, 고객 영업 `FLCU01`, 공급업체 회계 `FLVN00`,
  공급업체 구매 `FLVN01`. 역할이 없으면 해당 조직 세그먼트(회사코드·영업영역·
  구매조직) 데이터가 만들어지지 않아 전기·주문이 막힌다.
- **동기화 진단**: 그룹핑↔계정그룹 매핑, 번호 부여(내부/외부·동일번호),
  동기화 방향 설정을 먼저 확인한다. 초기 동기화는 `MDS_LOAD_COCKPIT`,
  오류 후처리는 `MDS_PPO2`(Post Processing Office)에서 건별로 본다.
- **흔한 차단 오류**: 국가·우편번호 등 주소 필수값 누락, 세금번호 유형
  미등록, 조직용 호칭(Form of Address) 불일치. 마스터 데이터 정정과
  설정 변경 중 어느 쪽인지 구분해 처리한다.
- BP가 있는데 고객/공급업체가 안 생기거나 그 반대이면 마스터 손상이 아니라
  동기화 옵션·매핑·역할 누락을 먼저 의심한다.

## 참고

- SAP Help Portal: <https://help.sap.com/>
- SAP Config Compare의 Table/CDS View, UserMenu, Process 섹션
- Wikidocs: [Configuring Guide](https://wikidocs.net/book/21587),
  [Usermenu Guide](https://wikidocs.net/book/21803)
