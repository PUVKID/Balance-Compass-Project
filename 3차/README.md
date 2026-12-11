<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=3%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

<div align="center">

# Balance Compass

전국 아파트 임대료 예측과 예측구간 신뢰성 연구 · 새 연구 3차

[사용 안내](사용안내.md) · [8개 가설과 수식](docs/논문_가설과_수식.md) · [전체 차수](docs/차수목록.md) · [변경 기록](변경기록.md)

</div>

공식 공개 CSV를 검사하고 전세 보증금·월임대료를 별도 예측한다. Python 연구 처리와 Rust 원 단위 정규화, 읽기 전용 대시보드를 연결했다. 3차는 입력·실행·화면 오류 수정과 학습 후 자동 가설 분석을 추가한다.

**2022–2025년 48개월, 원문 4,845,086행을 확보했다. 실제 실험은 사용자 요청으로 중지되어 있으며 완료된 실측 성능은 없다.** 이 행 수는 정제 후 학습 행 수가 아니다. 합성 검사는 기술 검증이다. 논문 원고·게재 성과는 아직 없다. 과거 클라우드 V10 복원본이 아닌 별도 새 연구다.

| 차수 | 기능 | 실제 확인 상태 | 상세 |
| :---: | :--- | :--- | :---: |
| **새 연구 1차** | 설계·Rust 초기 소스 | 보존 원문 | [1차](history/1차/차수설명.md) |
| **새 연구 2차** | 연구 엔진·조회 화면 신규 구현 | 당시 실제 자료 미확보 | [2차 공개 소스](https://github.com/PUVKID/Balance-Compass-Project/tree/659574cdd32707e31a5c8c3cfb0474bacf33df1b) |
| **새 연구 3차** | 엄격 입력·중단/복구·화면·8가설 자동 계산 | 실측 중지, 기술 검사 | [상세](docs/차수설명.md) · [2→3 비교](docs/차수비교.md) |

| 읽기 수준 | 연결 |
| :--- | :---: |
| **LEVEL 1 · Beginner** | [결과 읽기](#user-content-reading-level-1) |
| **LEVEL 2 · Explorer** | [자료와 실행 흐름](#user-content-reading-level-2) |
| **LEVEL 3 · Practitioner** | [실행·실패 처리](#user-content-reading-level-3) |
| **LEVEL 4 · Advanced** | [모델·가설 설계](#user-content-reading-level-4) |
| **LEVEL 5 · Expert** | [추론과 재현 한계](#user-content-reading-level-5) |

<a id="reading-level-1"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

**예측 금액의 평균 오차와 실제 금액이 예측 범위에 들어오는 비율을 함께 본다.**

작은 오차가 모든 집의 정확한 예측을 뜻하지 않는다. 화면에는 수집 완료와 실험 중지를 따로 표시한다. 없는 결과는 0으로 만들지 않는다.

| 확인할 곳 | 의미 | 주의 |
| :---: | :--- | :--- |
| **진행 상태** | 수집 48개월 완료·실험 중지 | 수집 완료가 학습 완료는 아님 |
| **예측 평가** | 전세·월세 오차와 구간 | 두 금액을 섞어 비교하지 않음 |
| **가설 8개** | 사전에 정한 질문의 수치 평가 | 표본 부족은 미산출·판정 보류 |

[같은 수준 상세](docs/읽기안내/레벨1.md). 월세는 관측 보증금 조건의 예측이며 계약조건의 인과효과를 계산하지 않는다.

<a id="reading-level-2"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

**원본 SHA·행 수·출처를 검사하고 새 폴더에 정제·예측·가설 결과를 저장한다.**

이미 있는 출력은 덮어쓰지 않는다. 기존 자료는 보존하고 단지·원행 연결 키는 별도 로컬 변환으로 추가한다.

| 단계 | 기간·자료 | 산출 |
| :---: | :--- | :--- |
| **학습** | 2022–2023 | 전처리·모델·가격 경계 |
| **선택** | 2024 상반기 | 검증 MAE 최소 모델 |
| **보정** | 2024 하반기 | 전체·지역 구간 반경 |
| **최종 평가** | 2025 | 예측 CSV·15개 가설 평가 |

[같은 수준 상세](docs/읽기안내/레벨2.md). 대시보드는 결과를 읽으며 학습을 시작하는 버튼은 없다.

<a id="reading-level-3"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

Python 3.12와 requirements, Rust CLI를 준비한다. 수집·실험 실행기는 기본으로 계획만 출력한다. `--execute`를 명시해야 실행한다. 중단 상태는 자동 재시작하지 않는다.

| 명령 | 동작 | 보호 조건 |
| :--- | :--- | :--- |
| `python -m rentlab validate --manifest 경로` | 입력 검사 | 해시·행 수·칼럼·금액·월 형식 |
| `python -m rentlab smoke --output 새폴더` | 합성 기술 검사 | 실측 성과로 판정하지 않음 |
| `python -m rentlab.experiment_runner --root 자료 --run-dir 새폴더 --with-holdout 서울특별시` | 두 실행의 계획 | execute 없으면 무쓰기 |
| `python run_dashboard.py --result 결과폴더` | 읽기 전용 조회 | 엄격 summary·파일 허용 목록 |

[실행 명세](사용안내.md) · [같은 수준 상세](docs/읽기안내/레벨3.md). 단일 실행 잠금·원자적 상태 저장·KeyboardInterrupt 중단 처리를 사용한다.

<a id="reading-level-4"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

**학습 분할에서만 전처리·범주·중앙값을 추정한다.**

AI 후보와 기준 모델은 검증에서 선택한다. 부스팅은 80회 고정(early_stopping=False), Ridge는 희소 지역 인코딩을 쓴다. 지역 홀드아웃은 서울을 학습·검증·보정에서 모두 제외한다.

| 분석 | 비교 | 제한 |
| :---: | :--- | :--- |
| **H1·H2** | AI/기준·보증금 특징 제외 | 예측 파이프라인 비교, 인과 아님 |
| **H3·H4** | 전체·지역 포함률 | 동등성 ±2%p, 지역 편차와 이질성 구분 |
| **H5·H6** | 서울 이동·가격대 오차 | 동일 계약 짝맞춤·학습 경계 고정 |
| **H7·H8** | 지역 보정·반기 감소 | 적격 지역·최소 단지 조건 |

[수식 명세](docs/논문_가설과_수식.md) · [같은 수준 상세](docs/읽기안내/레벨4.md). 신고 지연·갱신·분위수 모델 민감도는 미측정이다.

<a id="reading-level-5"></a>

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

**잔차 순위 ceil((m+1)×0.90)의 split conformal을 쓴다.**

단지 군집 percentile bootstrap 9,999회와 15평가 Bonferroni 원칙을 적용한 근사 구간을 계산한다. 시간 이동에서 90% 포함률이나 정확한 가족 95% 보장을 주장하지 않는다.

모델 재학습 불확실성은 포함하지 않는다.

| 재현 요소 | 기록 | 경계 |
| :---: | :--- | :--- |
| **자료** | 원본 SHA·스냅숏·요청 조건 | 역사적 지역·모집단 완전성 미검증 |
| **모델** | 버전·설정·분할·후보 예측 | 고정 CPU 설정, 대규모 완료 성능 없음 |
| **가설** | 효과·구간·n·군집·유효 반복·코드 SHA | 표본 부족은 partial/unmeasured |
| **제안 지표** | BC_loss·3개 가중치 민감도 | 검증 전 조합 지표, 모델 선택에 미사용 |

[문헌과 수식](docs/논문_가설과_수식.md) · [BibTeX](docs/참고문헌.bib) · [같은 수준 상세](docs/읽기안내/레벨5.md). 원자료·실측 결과·개인 설정은 공개 소스와 분리한다. 금액의 정수 정규화 후 학습 계산은 부동소수다. 나눔고딕 [OFL](web/OFL.txt)을 동봉한다.
