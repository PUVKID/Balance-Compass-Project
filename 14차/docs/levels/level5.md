<!-- ky-reader:start -->
<p align="center"><a href="../../../README.md"><img src="../../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="level5.md">한국어</a> &nbsp; · &nbsp; <a href="../../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=14%EC%B0%A8%2Fdocs%2Flevels%2Flevel5.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# LEVEL 5 - Expert · 주택 임대료 자료 확장과 저장 결과 검산

[차수 홈](../../README.md) · [English](../../en/round14-level5.md)

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 추론을 어떻게 제한하나

**8개 CSV의 전행 산술 및 지문은 별도 Node 구현으로 확인했습니다.**

H5 집계 CI 재검산과 다른 탐색 CI의 계약 검사는 범위가 다릅니다. 현재 외부자료의 과거 가용성, 조건부 포함률, 군집 독립성·전국 대표성은 따로 입증해야 합니다.

미산출/미재계산 CI를 0 또는 유의함으로 채우지 않습니다.

| 구분 | 실제 수행 | 해석 범위 |
| :---: | :--- | :--- |
| **입력 확장** | 공식 외부 자료의 취득·CSV 구조·지역 코드·과거 판본·특징 결합 자격 점검 | 현재 시설·인구 정보를 과거 가용 자료로 인증하지 않음 |
| **실행 경계** | 원본·코드·설정 지문, 잠금, 중지·복원, 결과 게시 전 동일성 검사 | 반복 실패 기록을 삭제하거나 성공으로 바꾸지 않음 |
| **저장 결과** | 원본 저장 CSV 8개를 별도 Node 구현으로 읽고 수치 재계산, 불일치 0 | 모델 재학습 0, 원 CSV·예측·모델 미공개 |
| **추론** | H5 집계 CI 별도 재검산과 탐색 결과의 조건 구분 | 다른 CI를 새로 9,999회 계산했다고 주장하지 않음 |
| **종료 기록** | 원 감독 프로세스의 native 종료 `0xc0000005`, terminal 기록 없음 보존 | 별도 검산 exit 0과 원 감독 성공은 다름 |

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 검증 결과

| 대상·역할 | 평가 구분 | 평가 행 | 모델 경로 | MAE (원) | 포함률 |
| :--- | :--- | ---: | :--- | ---: | ---: |
| **jeonse · primary** | 결과 | 372,671 | selected | 79,257,750.33 | 88.5049% |
| **jeonse · primary** | 홀드아웃결과 | 78,065 | selected | 443,470,159.89 | 2.8118% |
| **jeonse · exploratory** | 전국 | 372,671 | full | 76,913,196.49 | 89.0367% |
| **jeonse · exploratory** | 전국 | 372,671 | basic | 79,257,750.33 | 88.5049% |
| **jeonse · exploratory** | 전국 | 372,671 | without_local_context | 79,257,750.33 | 88.5049% |
| **jeonse · exploratory** | 서울 | 78,065 | full | 431,361,616.78 | 3.2793% |
| **jeonse · exploratory** | 서울 | 78,065 | basic | 443,470,159.89 | 2.8118% |
| **jeonse · exploratory** | 서울 | 78,065 | without_local_context | 443,470,159.89 | 2.8118% |
| **monthly · primary** | 결과 | 377,571 | selected | 259,356.95 | 89.0926% |
| **monthly · primary** | 홀드아웃결과 | 71,001 | selected | 936,475.98 | 39.8361% |
| **monthly · exploratory** | 전국 | 377,571 | full | 263,584.71 | 87.7467% |
| **monthly · exploratory** | 전국 | 377,571 | basic | 259,356.95 | 89.0926% |
| **monthly · exploratory** | 전국 | 377,571 | without_local_context | 259,356.95 | 89.0926% |
| **monthly · exploratory** | 서울 | 71,001 | full | 930,779.49 | 39.3600% |
| **monthly · exploratory** | 서울 | 71,001 | basic | 936,475.98 | 39.8361% |
| **monthly · exploratory** | 서울 | 71,001 | without_local_context | 936,475.98 | 39.8361% |

`결과`는 주분석 일반 평가, `홀드아웃결과`는 주분석 서울 홀드아웃입니다. 탐색 분석의 `전국`·`서울`도 별도 구분했습니다. 같은 평가 집단의 모델 경로를 서로 독립된 새 표본으로 더하지 않습니다. **비교 성능과 자료의 과거 사실성은 별개**입니다.

[구현 위치](../code-map.md) · [직전 차수와 비교](../차수비교.md)
