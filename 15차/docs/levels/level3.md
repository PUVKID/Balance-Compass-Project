<!-- ky-reader:start -->
<p align="center"><a href="../../../README.md"><img src="../../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="level3.md">한국어</a> &nbsp; · &nbsp; <a href="../../../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=15%EC%B0%A8%2Fdocs%2Flevels%2Flevel3.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# LEVEL 3 - Practitioner · 거래비용·예측 불확실성을 고려한 금융 배분

[차수 홈](../../README.md) · [English](../../en/round15-level3.md)

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 재현 전에 무엇이 필요한가

financelab의 data/features/protocol/engine은 입력·특징·모델·분기 학습, costs/portfolio는 비용과 보유액, evaluation/result_paths는 구간·전략·CI, checkpoint/evaluation_store는 저장·복원 무결성을 담당합니다. run_finance.py는 승인 gate와 원고 완료 영수증을 요구하는 연구용 실행기이며 공개 묶음에 사적 운영 gate는 없습니다.

무검토 자동 실행을 권하지 않습니다.

| 구분 | 고정한 방법 | 실제 결과·조건 |
| :---: | :--- | :--- |
| **자료** | Kenneth French 49 Industry Portfolios Daily, value-weighted; 일별 RF 날짜 결합 | 9,319거래일 × 49산업, 1989–2025, 202609 현재판 |
| **시간 분할** | 1989 warmup; 1990–2009 초기 학습; 2010–2014 검증; 2015–2019 보정; 2020–2025 평가 | 현재판의 과거 개정으로 PIT 가용성은 인증하지 않음 |
| **후보** | StandardScaler+Ridge α=1·10·100, HGB leaf=7·15 | 검증 MAE로 Ridge 100을 주모델로 고정 |
| **적합 예산** | 검증 5×20=100, 보정 2×20=40, 평가 2×24=48 | 신규 fit 188, 복원 0 |
| **시간 경계** | 종가 i 정보로 i+1 종가 가상 체결, 목표 수익 i+2 | 분기 첫 목표 j의 학습 정답은 j−2까지 |
| **불확실성** | 실현된 최근 252거래일 잔차, α=0.1 | 온라인 평균 포함률 약 89.93%, 조건부 90% 보장 아님 |
| **배분·비용** | AI·벌점 AI·동일가중·위험만 대조, 5거래일 재조정, 주비용 5bp | 진입·드리프트·말기 청산·비용후 자산 보존 포함 |
| **독립 검산** | 저장 NPZ 191개 각 1회, 260수치 대조 | 불일치 0, 검산 exit 0; producer raw exit는 미확인 |

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>

## 검증 결과

| 평가 | 효과량 | 보정 CI | 해석 |
| :--- | ---: | :--- | :--- |
| **H2 · AI−동일가중 평균 수익** | 0.000080182 | [-0.000094591, 0.000373499] | 평균 수익 우월성 미지지 |
| **H3 · AI ES95−벌점 AI ES95** | 0.003283930 | [0.001998645, 0.004805191] | 고정 경로에서 손실위험 감소 지지 |
| **H4 · 포함률−0.90** | -0.000701023 | [-0.017798499, 0.013406278] | 평균 포함률 ±0.02 동등성 지지 |

수익은 소수 단위입니다. CI는 가족 3개 Bonferroni 보정, 원형 블록 20거래일·9,999회·seed 20261203이며 **저장된 예측·배분 경로에 조건부**입니다.

재표집 안에서 모델 적합·선택·보정을 다시 하지 않습니다.

| 5bp 주비용 전략 | 최종 자산 (초기 1) | 일평균 순수익 |
| :---: | ---: | ---: |
| **ai** | 2.337059248 | 0.000672176 |
| **equal** | 2.124499633 | 0.000591994 |
| **penalized** | 1.980365332 | 0.000539589 |
| **risk_only** | 1.867773150 | 0.000490069 |

최종 자산이 더 높다는 관측만으로 H2의 통계적 우월성을 주장하지 않습니다. 비용은 실제 체결 관측이 아닌 합성 가정입니다.

[구현 위치](../code-map.md) · [직전 차수와 비교](../차수비교.md)
