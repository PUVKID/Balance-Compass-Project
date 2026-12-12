<!-- ky-reader:start -->
<p><a href="../README.md">프로젝트</a> &nbsp;·&nbsp; <a href="README.md">한국어</a> &nbsp;·&nbsp; <a href="../en/README.md">English overview</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=10%EC%B0%A8%2FREADME.md">웹에서 보기 ↗</a></p>
<p><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md">LEVEL 1</a> &nbsp;·&nbsp; <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md">LEVEL 2</a> &nbsp;·&nbsp; <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md">LEVEL 3</a> &nbsp;·&nbsp; <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md">LEVEL 4</a> &nbsp;·&nbsp; <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md">LEVEL 5</a></p>
<!-- ky-reader:end -->

# Balance Compass · 새 연구 10차

**외부 특징과 위치 연산의 입력 경계를 보강한다.**

실제 학습은 중지 상태이며 실측 성능은 없다.

| 검증 경로 | 10차 수정 | 검증 범위 |
| :---: | :--- | :--- |
| **위치 계산** | 중복 인덱스를 내부 행 위치와 분리 | 원 인덱스·순서·단지별 값 보존 |
| **식별키** | 숫자/문자 혼합을 임의 변환하지 않고 거부 | 문자열 `01`과 `1`은 구분, 미상 키는 결측 유지 |
| **특징 열** | 값/출처/결측 표시 열 모두 충돌 검사 | 기존 계약 열 덮어쓰기 거부 |
| **회귀·산술** | 178개 검사 및 독립 직선거리 산술 대조 | 실제 위치 정답·역사적 시설 운영 인증 아님 |

[차수 상세](docs/차수설명.md) · [직전 비교](docs/차수비교.md) · [전체 차수](docs/차수목록.md) · [사용 안내](사용안내.md) · [English](../en/docs/round10.md)
