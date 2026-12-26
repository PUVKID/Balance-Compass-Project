<a id="balance-compass--새-연구13차"></a>

# Balance Compass · 새 연구 13차

<!-- portfolio-doc-nav:start -->

[프로젝트 개요](../README.md) · [English](../en/docs/round13.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&view=doc&file=13%EC%B0%A8%2FREADME.md)

<!-- portfolio-doc-nav:end -->

| 이 차수의 읽기 수준 | 이동 |
| --- | --- |
| 한국어 | [레벨 1 입문](docs/차수설명.md#user-content-reading-level-1) · [레벨 2 초급](docs/차수설명.md#user-content-reading-level-2) · [레벨 3 중급](docs/차수설명.md#user-content-reading-level-3) · [레벨 4 고급](docs/차수설명.md#user-content-reading-level-4) · [레벨 5 전문가](docs/차수설명.md#user-content-reading-level-5) |
| English | [Level 1](../en/docs/round13.md#user-content-reading-level-1) · [Level 2](../en/docs/round13.md#user-content-reading-level-2) · [Level 3](../en/docs/round13.md#user-content-reading-level-3) · [Level 4](../en/docs/round13.md#user-content-reading-level-4) · [Level 5](../en/docs/round13.md#user-content-reading-level-5) |

실제 학습 없이 자료·연구설계·확장실행의 연결을 보강했다.

| 영역 | 13차 변경·관측 | 경계 |
| :---: | :--- | :--- |
| **전수 자료 감사** | 48개월 4,845,086행 재대조; 적격 2,857,449행 | 원문 21항목·원행/군집 ID 일치; 과거 공개판 인증 아님 |
| **외부 표와 입력** | 14개 CSV 427,418행; 기존 9열 투영 동일 | 원응답 전체 재검사와 구분 |
| **확장 실행** | 연구 코드 전체 목록을 시작·게시 전 비교 | 변경 시 최종 출력 미게시·임시 결과 정리 |
| **학습 전 준비** | 감사 분모·8분할·군집 결손·특징 결합률 검사 | 과거 이력·독립 정답·학습 승인 아님 |
| **검사·안정성** | Python 회귀 검사 214개를 23.453초에 통과했습니다. 격리 프로세스 5개에서 메모리 PNG를 각각 10회, 총 50회 생성했습니다. | 실제 데이터 학습과 예측 성능 측정은 수행하지 않았습니다. |

[상세](docs/차수설명.md) · [연구준비](docs/13차_연구준비.md) · [직전비교](docs/차수비교.md) · [전체차수](docs/차수목록.md) · [English](../en/docs/round13.md)

실제 학습은 stopped_by_user 상태로 유지했다. 단지 ID 미상 31행(최종 테스트 전세 3·월세 1)을 임의 삭제하거나 가짜 ID로 보완하지 않았다.

독립 위치 정답과 계약 당시 라벨·시설·인구의 공개 판본은 미입증이다. 실제 예측 성능·가설 지지는 미측정이고 완성 원고도 없다. 12차의 Python native 종료 원인은 미확정이며 이번 재현 진단 통과가 원인 수리를 뜻하지 않는다.

13차 대시보드는 1초 간격으로 상태를 확인하고 완료량과 전체량을 함께 표시합니다. 분모가 확정되지 않은 항목과 학습 중단 상태도 표시합니다. 별도의 JavaScript 화면 제어 검사 22개가 통과했고, 실제 데스크톱 브라우저에서 표시를 확인했습니다. 작은 화면의 실제 브라우저 렌더링은 시험하지 않았습니다.
