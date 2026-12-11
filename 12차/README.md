<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=12%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Balance Compass · 새 연구 12차

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>


원본 계약과 연구 코드가 실행 경계를 통과할 때 같은 검사 계약을 유지하도록 보강한다.

| 검토 경계 | 수정 | 확인 범위 |
| :---: | :--- | :--- |
| **원본 계약 CSV** | 공통 strict_csv 적용 | NUL·중복/공란 머리글·빈 행·열 수 오류 거부 |
| **취득 근거** | 시간대 필수 | 서로 다른 현지 시각의 모호한 해석 방지 |
| **연구 코드** | 소스·Rust 실행파일 해시 목록 | 직접 엔진과 실행기의 단계별 변경 감지 |
| **전체 회귀** | 188개에서 200개 | 실제 학습 없는 제어 검사 |

[상세](docs/차수설명.md) · [직전 비교](docs/차수비교.md) · [전체 차수](docs/차수목록.md) · [English](../en/docs/round12.md)

실제 취득·학습은 중지 상태다. 단지 ID 미상 31행, 독립 위치 정답, 계약 당시 시설·인구·임대차 공개 판본은 여전히 미입증이다. 실제 예측 성능과 가설 지지는 측정하지 않았다. 4,845,086행 전수 감사는 8차 기록이며 이번에 다시 실행하지 않았다.

이번 검사는 모든 미지 오류의 부재나 논문 완성을 보장하지 않는다.

원천 수치의 float 범위 초과도 거부한다. 정상 수치 보존과 범위 초과 거부 2개 검사를 추가했다. [상세 근거](docs/12차_설계구조검증.md)에서 세 수정 경계와 재검증 기록을 확인할 수 있다.

[H5 절댓값 가설표](docs/12차_설계구조검증.md#user-content-h5-readable)
