# Balance Compass · 새 연구 10차

<!-- portfolio-doc-nav:start -->

[프로젝트 개요](../README.md) · [English](../en/docs/round10.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&view=doc&file=10%EC%B0%A8%2FREADME.md)

<!-- portfolio-doc-nav:end -->

| 이 차수의 읽기 수준 | 이동 |
| --- | --- |
| 한국어 | [레벨 1 입문](docs/차수설명.md#user-content-reading-level-1) · [레벨 2 초급](docs/차수설명.md#user-content-reading-level-2) · [레벨 3 중급](docs/차수설명.md#user-content-reading-level-3) · [레벨 4 고급](docs/차수설명.md#user-content-reading-level-4) · [레벨 5 전문가](docs/차수설명.md#user-content-reading-level-5) |
| English | [Level 1](../en/docs/round10.md#user-content-reading-level-1) · [Level 2](../en/docs/round10.md#user-content-reading-level-2) · [Level 3](../en/docs/round10.md#user-content-reading-level-3) · [Level 4](../en/docs/round10.md#user-content-reading-level-4) · [Level 5](../en/docs/round10.md#user-content-reading-level-5) |

**외부 특징과 위치 연산의 입력 경계를 보강한다.**

실제 학습은 중지 상태이며 실측 성능은 없다.

| 검증 경로 | 10차 수정 | 검증 범위 |
| :---: | :--- | :--- |
| **위치 계산** | 중복 인덱스를 내부 행 위치와 분리 | 원 인덱스·순서·단지별 값 보존 |
| **식별키** | 숫자/문자 혼합을 임의 변환하지 않고 거부 | 문자열 `01`과 `1`은 구분, 미상 키는 결측 유지 |
| **특징 열** | 값/출처/결측 표시 열 모두 충돌 검사 | 기존 계약 열 덮어쓰기 거부 |
| **회귀·산술** | 178개 검사 및 독립 직선거리 산술 대조 | 실제 위치 정답·역사적 시설 운영 인증 아님 |

[차수 상세](docs/차수설명.md) · [직전 비교](docs/차수비교.md) · [전체 차수](docs/차수목록.md) · [사용 안내](사용안내.md) · [English](../en/docs/round10.md)
