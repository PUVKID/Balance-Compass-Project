<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=7%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 새 연구 7차

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>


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
