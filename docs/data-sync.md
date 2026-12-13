# 데이터 동기화 운영안

## 원칙

원문을 무단 복제하지 않고, 공개 링크와 검토된 요약·판단 규칙만 갱신한다.
SAP Help의 릴리스별 변경은 사람이 검토한 뒤 merge한다. 자동화는 “변경 감지와
초안 생성”까지만 수행하고 회계·세무 결론을 자동 배포하지 않는다.

## 권장 파이프라인

1. **수집**: Wikidocs/GitHub 원본과 Config Compare의 공개 페이지 또는
   공식 데이터 파일의 변경 시각·URL을 기록한다.
2. **정규화**: 릴리스, 모듈, 프로세스, T-code/Fiori, IMG/CBC, 계정결정 키,
   출처를 동일한 JSON 스키마로 만든다.
3. **차이 비교**: 이전 `config-map.json`과 비교해 신규·삭제·변경 항목을
   Markdown 초안으로 만든다.
4. **검토 PR**: 회계 분개, 에디션 차이, Public Cloud 가능 여부, 출처를
   FI 컨설턴트가 확인한다.
5. **검증**: JSON 파싱, 링크, 필수 문서, 예제 검색을 GitHub Actions로 검사한다.
6. **배포**: 승인된 PR만 main에 병합한다.

## 구현 예시

실제 Config Compare 저장소의 데이터 파일 경로가 공개될 때 다음 파일을
추가한다.

```text
scripts/
  fetch_sources.py       # 허용된 공개 URL에서 원자료를 읽고 캐시
  normalize_sources.py   # 릴리스/모듈/키/출처 스키마로 변환
  diff_config_map.py     # 이전 map과 변경 리포트 생성
.github/workflows/
  sync-sources.yml       # schedule + workflow_dispatch, PR 생성
```

자동 PR에는 반드시 다음 메타데이터를 넣는다.

```yaml
source_url: https://...
retrieved_at: 2026-12-13
sap_release: "확인 필요"
review_required: true
```

현재 저장소는 외부 원문을 자동 다운로드하지 않으며, 사람이 확인한
`config-map.json`을 안전한 최소 인덱스로 유지한다. 사이트의 Public 경로가
`확인 중`인 항목은 빈 값을 자동으로 채우지 않는다.
