<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=6%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 새 연구 6차

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>


**저장 결과·서울 전체 홀드아웃·모드·화면 수치·시설 원천 자격 검증을 보강했다.**

실제 학습은 사용자 중지 상태이고 가설 실측은 미측정이다.

| 읽기 수준 | 이번 차수 설명 |
| :--- | :---: |
| **LEVEL 1 - Beginner** | [같은 수준 상세](docs/차수설명.md#user-content-reading-level-1) |
| **LEVEL 2 - Explorer** | [같은 수준 상세](docs/차수설명.md#user-content-reading-level-2) |
| **LEVEL 3 - Practitioner** | [같은 수준 상세](docs/차수설명.md#user-content-reading-level-3) |
| **LEVEL 4 - Advanced** | [같은 수준 상세](docs/차수설명.md#user-content-reading-level-4) |
| **LEVEL 5 - Expert** | [같은 수준 상세](docs/차수설명.md#user-content-reading-level-5) |

| 항목 | 이전 취약점 | 6차 처리 |
| :---: | :--- | :--- |
| **예측 원행** | 중복·빈 ID와 건수 불일치가 계산에 유입 | 문자 ID 보존, 목표·분할 간 중복/건수/날짜 검사 |
| **서울 H5** | 직접 재분석에서 일부 서울 또는 다른 도시 허용 | 동일 스냅숏, 전체 서울 테스트 ID 집합 및 정답·날짜·군집 대조 |
| **자료 모드** | 알 수 없는 mode가 합성 판정 제한 우회 | REAL/SYNTHETIC만 수락, 합성 가설 지지 판정 억제 |
| **화면 수치** | 지역 합계·RMSE/MAE·구간 순서 모순 수락 | 지역 가중 일치, RMSE≥MAE, 구간·판정 상태 정합 검사 |
| **공원 ID** | 충돌 ID가 하나의 시설처럼 쓰일 위험 | 충돌 원행 모두 보류, 평균·첫 행·최신 행 선택 금지 |
| **철도** | 과거 기준일과 노선 키를 현재 물리역처럼 사용 | 오래된 기준일 표시, 물리역 ID·개통 이력 미확보 차단 |
| **시설 시점** | 미래 설립·승인·불명 기준일의 과거 소급 | 시설별 행 자격 보고서 재계산 및 유효 시점 소급 금지 |
| **산출물 상태** | 전 가설 미측정인데 measured 표시 | JSON과 반환값에 동일한 unmeasured 산출물 상태 저장 |

[검증 계약·실제 관측·명령·제한](docs/6차_검증계약.md) · [직전 비교](docs/차수비교.md) · [전체 차수](docs/차수목록.md) · [기존 수식과 인용](docs/논문_가설과_수식.md)

통합 기술 검사 145개가 통과했다. 현재 자료의 물리 식별·과거 운영·공표 이력과 전국 완전성은 별도 입증이 필요하다. 최종 특징/비교 실행 동결·실제 학습 자원 검사도 남아 있다. [5차 자료 취득 기록](../5차/README.md)은 보존한다.
