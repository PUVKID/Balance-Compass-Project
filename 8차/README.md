<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="README.md">한국어</a> &nbsp; · &nbsp; <a href="../en/README.md">English overview</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Balance-Compass-Project&amp;view=doc&amp;file=8%EC%B0%A8%2FREADME.md"><strong>웹에서 보기 ↗</strong></a></p>
<p align="center"><a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md"><img src="../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md"><img src="../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md"><img src="../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md"><img src="../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md"><img src="../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# 새 연구 8차

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>


**한국어** · [English · LEVEL 1~5](../en/docs/round8.md)

코드 검사와 연구 전체 완료를 분리하고 실제 원문·입력 전수 대조, 군집 의존 진단, 공식 과거 금리 문서를 확인했다.

[LEVEL 1](docs/차수설명.md#user-content-reading-level-1) · [LEVEL 2](docs/차수설명.md#user-content-reading-level-2) · [LEVEL 3](docs/차수설명.md#user-content-reading-level-3) · [LEVEL 4](docs/차수설명.md#user-content-reading-level-4) · [LEVEL 5](docs/차수설명.md#user-content-reading-level-5)

| 검증 대상 | 직접 확인 | 해석 |
| :--- | :--- | :--- |
| **48개월 원문→확장 입력** | 4,845,086행·21항목/원행ID/군집ID 전수 일치 | 다운로드한 원문과 일치; 당시 신고판 입증 아님 |
| **기존 정제** | 2,857,449행; 비신규 1,964,806 / 건축연도 오류 22,831 제외 | 배제 기준 변경 없음 |
| **외부 표** | 14개 CSV·427,418행; 행수/해시/행 폭 일치 | 원응답 전체 재검사와 구별 |
| **현재 단지 연결** | 385,030/2,857,449 = 13.4746% | 위치 정답 정확도·전국 대표성 아님 |
| **군집 미상** | 적격 31행; 최종 테스트 월세1/전세3행 | 행 유지; 군집 추론의 부족 근거를 숨기지 않음 |
| **보정 집중** | 100행 이상이면서 5단지 미만: 월세 20 / 전세 29지역 | 100행은 100독립단지와 다름 |
| **금리 역사 문서** | 초기값 + 변경 12건의 공식 문서13건 대조 | 발표일/값 근거; 모든 통계의 과거판 승인 아님 |
| **실행 입력 선택** | --manifest 경로·SHA 추적/166개 검사 통과 | 실제 학습·원자료 변경 없음 |
| **실제 학습** | stopped_by_user 원문 동일 | 성능/가설지지 미산출 |

[전수 검증과 남은 경계](docs/8차_전수검증.md) · [연구 조건](docs/연구조건_동결.json) · [출처 상태](docs/국내자료_출처목록.json) · [전체 차수](docs/차수목록.md)

**후속 수리:** 통합 분석 반환 후 manifest·엔진의 SHA를 다시 확인해 변경된 실행이 완료 처리되지 않도록 했다. 위 166개는 최초 검사 기록이며, 새 회귀 2개를 포함한 현재 검사는 **168개 통과**다. [수리 범위와 근거](docs/8차_전수검증.md#user-content-analysis-completion-guard)
