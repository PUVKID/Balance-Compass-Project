# 새 연구 7차

<!-- portfolio-doc-nav:start -->

[프로젝트 개요](../README.md) · [English](../en/docs/round7.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&view=doc&file=7%EC%B0%A8%2FREADME.md)

<!-- portfolio-doc-nav:end -->

| 이 차수의 읽기 수준 | 이동 |
| --- | --- |
| 한국어 | [레벨 1 입문](docs/차수설명.md#user-content-reading-level-1) · [레벨 2 초급](docs/차수설명.md#user-content-reading-level-2) · [레벨 3 중급](docs/차수설명.md#user-content-reading-level-3) · [레벨 4 고급](docs/차수설명.md#user-content-reading-level-4) · [레벨 5 전문가](docs/차수설명.md#user-content-reading-level-5) |
| English | [Level 1](../en/docs/round7.md#user-content-reading-level-1) · [Level 2](../en/docs/round7.md#user-content-reading-level-2) · [Level 3](../en/docs/round7.md#user-content-reading-level-3) · [Level 4](../en/docs/round7.md#user-content-reading-level-4) · [Level 5](../en/docs/round7.md#user-content-reading-level-5) |

외부 특징·저장 예측 입력과 확정 판정 근거를 보강하고 학습 없는 사전 검사 CLI를 추가했다.

[수준 1](docs/차수설명.md#user-content-reading-level-1) · [수준 2](docs/차수설명.md#user-content-reading-level-2) · [수준 3](docs/차수설명.md#user-content-reading-level-3) · [수준 4](docs/차수설명.md#user-content-reading-level-4) · [수준 5](docs/차수설명.md#user-content-reading-level-5)

| 범위 | 기존 위험 | 7차 처리 |
| :---: | :--- | :--- |
| **CSV 입구** | 중복 머리글·빈 행·행 폭/NUL 오류를 일부 허용 | NUL/원문 구조를 먼저 검사하고 동일 바이트를 파싱 |
| **특징 값** | 유한한 숫자면 음수 개수·소수 시설도 통과 | 정의역·정수 개수·기존 단위 계약 검사 |
| **특징 manifest** | feature/source 목록만으로 좁은 스키마 통과 | 전체 관측 칼럼·유효기간·공표시점·중복 ID 검사 |
| **H5 재분석** | 직접 writer에서는 고정 버전·인자 비교 누락 | runner와 writer가 공통 설정 검증 사용 |
| **군집 근거** | 저장 예측 cluster 칼럼 누락을 암묵적 강등 | 필수 칼럼으로 검사; 값 미상은 불확실성 미산출 유지 |
| **분석 설정** | 소수 반복수·NaN 군집 수 등이 생성됨 | 개수·시드 타입과 범위 검사 |
| **확정 판정** | 변경된 과학 설정/부족한 재표집 근거를 확정으로 표시 가능 | 고정 조건·반복수·군집 수·유효 반복 근거 검사 |
| **사전 검사** | 외부 특징 기술 검증을 별도로 확인하기 어려움 | 모델 import/fit 없는 CLI와 새 파일 보고서 추가 |

| 확인 | 이번 관측 | 남은 조건 |
| :---: | :--- | :--- |
| **기술 검사** | 161개 통과 | 실측 성능 미측정 |
| **사전 검사** | 정상/미제공/부적합/덮어쓰기 거부 제어 통과 | 계약 조인·실험 전체 readiness 별도 |
| **실제 입력** | 특징 미제공 missing_input 확인 | 최종 특징 동결 미완료 |
| **실행 상태** | 학습 중지 유지 | 역사·물리정답·자원 검증 별도 |

[입력 계약·명령·수식·한계](docs/7차_입력무결성.md) · [직전 비교](docs/차수비교.md) · [전체 차수](docs/차수목록.md) · [기존 수식과 인용](docs/논문_가설과_수식.md)

실제 학습은 중지 상태이고 원자료·역사·전국 완전성·연결 정답은 새 코드만으로 입증하지 않는다. 완성 원고와 실측 성능은 없다.
