<!-- ky-reader:start -->
<p><a href="../README.md">프로젝트</a> &nbsp;·&nbsp; <a href="README.md">한국어</a> &nbsp;·&nbsp; <a href="../en/README.md">English overview</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=9%EC%B0%A8%2FREADME.md">웹에서 보기 ↗</a></p>
<p><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md">LEVEL 1</a> &nbsp;·&nbsp; <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md">LEVEL 2</a> &nbsp;·&nbsp; <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md">LEVEL 3</a> &nbsp;·&nbsp; <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md">LEVEL 4</a> &nbsp;·&nbsp; <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md">LEVEL 5</a></p>
<!-- ky-reader:end -->

# Balance Compass · 새 연구 9차

**전국 아파트 임대료 예측과 예측구간 신뢰성 연구의 저장 결과 대조를 보강한다.**

실제 학습은 중지 상태이며 실측 성능은 없다.

| 검증 경로 | 9차 처리 | 한계 |
| :--- | :--- | :--- |
| **양쪽 저장 summary** | 반환값과 저장 JSON을 분석 폴더 생성 전에 대조 | 원자료의 과거 사실성을 인증하지 않음 |
| **홀드아웃 보정 계약** | 일반 보정 자료에서 서울 제외 후 원행 집합·관측값 일치 확인 | 예측값은 모델별 차이를 허용 |
| **회귀 검사** | 기존 168개에 3개 검사 추가, 총 171개 통과 | 제어 입력 검사이며 실제 학습 아님 |
| **연구 상태** | 8가설·15개 평가·분할·수식·문턱 유지 | 실제 학습 중지·성능 미측정 |

[차수 상세](docs/차수설명.md) · [직전 비교](docs/차수비교.md) · [전체 차수](docs/차수목록.md) · [실행 안내](사용안내.md) · [수식·인용](docs/논문_가설과_수식.md)

[English · Round 9](../en/docs/round9.md)
