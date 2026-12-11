# Full comparison

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>


**Baseline**: `6ca8af155b67575a4b062fb2cab2d404db8f63c6`. This comparison file itself is excluded.

~~~~~diff
diff --git "a/13\354\260\250/docs/13\354\260\250_\354\227\260\352\265\254\354\244\200\353\271\204.md" "b/13\354\260\250/docs/13\354\260\250_\354\227\260\352\265\254\354\244\200\353\271\204.md"
index 13b4334..c42b15a 100644
--- "a/13\354\260\250/docs/13\354\260\250_\354\227\260\352\265\254\354\244\200\353\271\204.md"
+++ "b/13\354\260\250/docs/13\354\260\250_\354\227\260\352\265\254\354\244\200\353\271\204.md"
@@ -53,7 +53,7 @@
 
 ## 코드와 실행 안정성
 
-12차의 기본 엔진·실행기 코드 가드는 확장 경로에 적용되지 않았다. 실제 fit을 대체한 제어 writer가 실행 중 feature_store.py를 바꾸면 이전에는 최종 결과가 게시됐다. 새 2개 검사에서 RED 2개를 확인한 뒤 공통 research_code_snapshot을 시작 및 최종 JSON/폴더 게시 전에 대조하도록 수정했다. 변경 시 ValueError와 staging 정리, 정상 시 전체 경로별 코드 해시 저장을 확인했다. 가드 범위는 기존 Python·Rust 소스·존재하는 바이너리이며 전체 환경·적재 객체·중간 변경 후 원복 인증은 아니다.
+12차의 기본 엔진·실행기 코드 가드는 확장 경로에 적용되지 않았다. 실제 fit을 대체한 제어 writer가 실행 중 feature_store.py를 바꾸면 이전에는 최종 결과가 게시됐다. 새 2개 검사에서 RED 2개를 확인한 뒤 공통 `research_code_snapshot`을 시작 및 최종 JSON/폴더 게시 전에 대조하도록 수정했다. 변경 시 ValueError와 staging 정리, 정상 시 전체 경로별 코드 해시 저장을 확인했다. 가드 범위는 기존 Python·Rust 소스·존재하는 바이너리이며 전체 환경·적재 객체·중간 변경 후 원복 인증은 아니다.
 
 감사 집계 검사는 48개월,8개 목표/분할,포함+제외=원행,분할 합=적격,계약/군집 분모와 정수형을 확인한다. 빈 표본·부분 감사·bool/음수/무한대/불일치를 거부한다. 별도 실제 결합 검사는 원행/행수 보존·과거 공표 필터·분할별 결측을 확인한다. 추가 검사에서 복소수 월세는 TypeError, 혼합 시간대는 AttributeError를 일으키던 경계도 재현했다(새 2개 RED 오류). 실수 자료형과 날짜 dtype/시간대 변환을 명시적으로 검사해 ValueError로 거부하도록 수정했다. CLI는 새로운 보고서만 쓰고 근거 부족 상태에서는 종료2를 반환한다. 이는 현재 알려진 연구 제약을 표시하는 기술 도구이며 학습 승인을 발급하지 않는다. 수동으로 입력한 감사 JSON의 사실성은 이 도구만으로 검증되지 않는다.
 
diff --git "a/13\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md" "b/13\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
index a29bc7f..3e2d593 100644
--- "a/13\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
+++ "b/13\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
@@ -1,6 +1,6 @@
 # LEVEL 3 - Practitioner
 
-scripts/build_rust.ps1로 파서를 준비하고 전체 회귀 검사를 실행한다. research_readiness --audit --output은 이미 수행한 전수 감사의 집계를 검증해 새 보고서를 쓰며 학습을 호출하지 않는다.
+`scripts/build_rust.ps1`로 파서를 준비하고 전체 회귀 검사를 실행한다. `research_readiness --audit --output`은 이미 수행한 전수 감사의 집계를 검증해 새 보고서를 쓰며 학습을 호출하지 않는다.
 
 | 영역 | 조건·동작 | 주의 |
 |---|---|---|
diff --git "a/13\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md" "b/13\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
index e1721a7..6452bd4 100644
--- "a/13\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
+++ "b/13\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
@@ -1,12 +1,12 @@
 # LEVEL 4 - Advanced
 
-expansion.evaluate도 공통 research_code_snapshot을 시작과 게시 전에 비교한다. research_readiness는 감사 분모와 특징 결측 진단을 맡으며 모델 적합과 분리한다.
+`expansion.evaluate`도 공통 `research_code_snapshot`을 시작과 게시 전에 비교한다. research_readiness는 감사 분모와 특징 결측 진단을 맡으며 모델 적합과 분리한다.
 
 | 영역 | 조건·동작 | 주의 |
 |---|---|---|
 | 확장 가드 | Python/Rust/존재하는 바이너리 목록 | 변경 시 staging정리·최종결과 미게시 |
 | 감사 검사 | 8분할·포함/제외·군집 분모 | 부분·불리언·비유한·모순 거부 |
-| inspect_join | 시점 필터·같은 원행·목표/분할 결측 | 공표일의 사실성·정답 인증 아님 |
+| `inspect_join` | 시점 필터·같은 원행·목표/분할 결측 | 공표일의 사실성·정답 인증 아님 |
 
 실제 학습은 stopped_by_user 상태로 유지했다. 단지 ID 미상 31행(최종 테스트 전세 3·월세 1)을 임의 삭제하거나 가짜 ID로 보완하지 않았다. 독립 위치 정답과 계약 당시 라벨·시설·인구의 공개 판본은 미입증이다. 실제 예측 성능·가설 지지는 미측정이고 완성 원고도 없다. 12차의 Python native 종료 원인은 미확정이며 이번 재현 진단 통과가 원인 수리를 뜻하지 않는다.
 
diff --git "a/13\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md" "b/13\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md"
index b7a82f9..14d0aa3 100644
--- "a/13\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md"
+++ "b/13\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md"
@@ -44,7 +44,7 @@
 
 ### 학습 없이 준비 결과를 확인하기
 
-scripts/build_rust.ps1로 파서를 준비하고 전체 회귀 검사를 실행한다. research_readiness --audit --output은 이미 수행한 전수 감사의 집계를 검증해 새 보고서를 쓰며 학습을 호출하지 않는다.
+`scripts/build_rust.ps1`로 파서를 준비하고 전체 회귀 검사를 실행한다. `research_readiness --audit --output`은 이미 수행한 전수 감사의 집계를 검증해 새 보고서를 쓰며 학습을 호출하지 않는다.
 
 | 영역 | 조건·동작 | 주의 |
 |---|---|---|
@@ -62,13 +62,13 @@ scripts/build_rust.ps1로 파서를 준비하고 전체 회귀 검사를 실행
 
 ### 확장 경로의 코드 일관성과 결합 경계
 
-expansion.evaluate도 공통 research_code_snapshot을 시작과 게시 전에 비교한다. research_readiness는 감사 분모와 특징 결측 진단을 맡으며 모델 적합과 분리한다.
+`expansion.evaluate`도 공통 `research_code_snapshot`을 시작과 게시 전에 비교한다. research_readiness는 감사 분모와 특징 결측 진단을 맡으며 모델 적합과 분리한다.
 
 | 영역 | 조건·동작 | 주의 |
 |---|---|---|
 | 확장 가드 | Python/Rust/존재하는 바이너리 목록 | 변경 시 staging정리·최종결과 미게시 |
 | 감사 검사 | 8분할·포함/제외·군집 분모 | 부분·불리언·비유한·모순 거부 |
-| inspect_join | 시점 필터·같은 원행·목표/분할 결측 | 공표일의 사실성·정답 인증 아님 |
+| `inspect_join` | 시점 필터·같은 원행·목표/분할 결측 | 공표일의 사실성·정답 인증 아님 |
 
 실제 학습은 stopped_by_user 상태로 유지했다. 단지 ID 미상 31행(최종 테스트 전세 3·월세 1)을 임의 삭제하거나 가짜 ID로 보완하지 않았다. 독립 위치 정답과 계약 당시 라벨·시설·인구의 공개 판본은 미입증이다. 실제 예측 성능·가설 지지는 미측정이고 완성 원고도 없다. 12차의 Python native 종료 원인은 미확정이며 이번 재현 진단 통과가 원인 수리를 뜻하지 않는다.
 
diff --git "a/13\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md" "b/13\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md"
index 8d91196..deaa5be 100644
--- "a/13\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md"
+++ "b/13\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md"
@@ -1,6 +1,6 @@
 # 새 연구13차 사용 안내
 
-Python3.12와 기존 고정 의존성을 사용한다. scripts/build_rust.ps1로 현재 파서를 빌드한다. python -B -X utf8 -X faulthandler -m unittest discover -s tests -v에서214개 검사를 확인했다. python -B -X utf8 -m rentlab.research_readiness --audit PRIVATE_FULL_AUDIT.json --output NEW_REPORT.json은 전수감사 집계만 검사한다. 현재 근거 부족 상태에서 종료2는 준비 보류를 뜻하며 학습을 호출하지 않는다. inspect_join은 이미 정제된 적격 계약과 승인 검토할 관측표의 같은 행을 사용한다.
+Python3.12와 기존 고정 의존성을 사용한다. `scripts/build_rust.ps1`로 현재 파서를 빌드한다. `python -B -X utf8 -X faulthandler -m unittest discover -s tests -v`에서214개 검사를 확인했다. `python -B -X utf8 -m rentlab.research_readiness --audit PRIVATE_FULL_AUDIT.json --output NEW_REPORT.json`은 전수감사 집계만 검사한다. 현재 근거 부족 상태에서 종료2는 준비 보류를 뜻하며 학습을 호출하지 않는다. `inspect_join`은 이미 정제된 적격 계약과 승인 검토할 관측표의 같은 행을 사용한다.
 
 [LEVEL1](docs/차수설명.md#reading-level-1) · [LEVEL2](docs/차수설명.md#reading-level-2) · [LEVEL3](docs/차수설명.md#reading-level-3) · [LEVEL4](docs/차수설명.md#reading-level-4) · [LEVEL5](docs/차수설명.md#reading-level-5)
 
diff --git a/docs/changes/2026-12-03-balance13-readable-commands.md b/docs/changes/2026-12-03-balance13-readable-commands.md
new file mode 100644
index 0000000..9980a56
--- /dev/null
+++ b/docs/changes/2026-12-03-balance13-readable-commands.md
@@ -0,0 +1,5 @@
+# 13차 안내의 명령·함수 표기 보완
+
+실행 명령·함수·경로를 인라인 코드로 구분했습니다. 13차 정본과 전체 한영 안내의 같은 수준 설명을 함께 대조했습니다. 코드·수치·STOP·과거 원문과 전체 비교는 보존하며 새 학습·전수감사·자료 취득을 실행하지 않았습니다.
+
+[전체 비교](2026-12-03-balance13-readable-commands-full.md)
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
index 41c7eef..7aebb5c 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
@@ -161,7 +161,7 @@ Python 3.12와 고정 의존성을 사용한다. `scripts/build_rust.ps1`로 파
 
 ## 최신13차
 
-scripts/build_rust.ps1로 파서를 준비하고 전체 회귀 검사를 실행한다. research_readiness --audit --output은 이미 수행한 전수 감사의 집계를 검증해 새 보고서를 쓰며 학습을 호출하지 않는다.
+`scripts/build_rust.ps1`로 파서를 준비하고 전체 회귀 검사를 실행한다. `research_readiness --audit --output`은 이미 수행한 전수 감사의 집계를 검증해 새 보고서를 쓰며 학습을 호출하지 않는다.
 
 | 영역 | 조건·동작 | 주의 |
 |---|---|---|
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
index ba64e51..cdcfbba 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
@@ -159,13 +159,13 @@ combine_results는 두 summary를 분석 디렉터리 생성 전에 대조하고
 
 ## 최신13차
 
-expansion.evaluate도 공통 research_code_snapshot을 시작과 게시 전에 비교한다. research_readiness는 감사 분모와 특징 결측 진단을 맡으며 모델 적합과 분리한다.
+`expansion.evaluate`도 공통 `research_code_snapshot`을 시작과 게시 전에 비교한다. research_readiness는 감사 분모와 특징 결측 진단을 맡으며 모델 적합과 분리한다.
 
 | 영역 | 조건·동작 | 주의 |
 |---|---|---|
 | 확장 가드 | Python/Rust/존재하는 바이너리 목록 | 변경 시 staging정리·최종결과 미게시 |
 | 감사 검사 | 8분할·포함/제외·군집 분모 | 부분·불리언·비유한·모순 거부 |
-| inspect_join | 시점 필터·같은 원행·목표/분할 결측 | 공표일의 사실성·정답 인증 아님 |
+| `inspect_join` | 시점 필터·같은 원행·목표/분할 결측 | 공표일의 사실성·정답 인증 아님 |
 
 실제 학습은 stopped_by_user 상태로 유지했다. 단지 ID 미상 31행(최종 테스트 전세 3·월세 1)을 임의 삭제하거나 가짜 ID로 보완하지 않았다. 독립 위치 정답과 계약 당시 라벨·시설·인구의 공개 판본은 미입증이다. 실제 예측 성능·가설 지지는 미측정이고 완성 원고도 없다. 12차의 Python native 종료 원인은 미확정이며 이번 재현 진단 통과가 원인 수리를 뜻하지 않는다.
 
diff --git a/en/docs/levels/level3.md b/en/docs/levels/level3.md
index 33f9f59..d196546 100644
--- a/en/docs/levels/level3.md
+++ b/en/docs/levels/level3.md
@@ -132,7 +132,7 @@ Two source-number regressions cover overflow rejection and valid formatted, inte
 
 ## Latest Round13
 
-Build Rust, run the regression suite, then use research_readiness --audit --output on an existing audit report. It validates aggregates and creates a new report; it does not fit a model.
+Build Rust, run the regression suite, then use `research_readiness --audit --output` on an existing audit report. It validates aggregates and creates a new report; it does not fit a model.
 
 | Area | Condition or behavior | Boundary |
 |---|---|---|
diff --git a/en/docs/levels/level4.md b/en/docs/levels/level4.md
index 06eb17e..45199d3 100644
--- a/en/docs/levels/level4.md
+++ b/en/docs/levels/level4.md
@@ -130,13 +130,13 @@ station_features resets the internal row index and restores the original index a
 
 ## Latest Round13
 
-The expansion path now shares research_code_snapshot at entry and before publication. The preparation module checks aggregate consistency and feature joins independently of fitting.
+The expansion path now shares `research_code_snapshot` at entry and before publication. The preparation module checks aggregate consistency and feature joins independently of fitting.
 
 | Area | Condition or behavior | Boundary |
 |---|---|---|
 | Expansion guard | Python/Rust/existing parser files | Clean staging on mutation; do not publish final output |
 | Aggregate validator | Eight splits and all row/cluster denominators | Reject partial, nonfinite, boolean or inconsistent counts |
-| inspect_join | As-of filter and target/split missingness | Does not certify source history or linkage truth |
+| `inspect_join` | As-of filter and target/split missingness | Does not certify source history or linkage truth |
 
 [Round13 at this level](../round13.md#reading-level-4) · [한국어 같은 수준](../../../13차/docs/차수설명.md#reading-level-4) · [Current source](../../../13차/)
 
diff --git a/en/docs/round13.md b/en/docs/round13.md
index 996d964..d01ce4a 100644
--- a/en/docs/round13.md
+++ b/en/docs/round13.md
@@ -50,7 +50,7 @@ The fixed eight-hypothesis experiment and external-feature comparisons have diff
 
 ### Inspect preparation without training
 
-Build Rust, run the regression suite, then use research_readiness --audit --output on an existing audit report. It validates aggregates and creates a new report; it does not fit a model.
+Build Rust, run the regression suite, then use `research_readiness --audit --output` on an existing audit report. It validates aggregates and creates a new report; it does not fit a model.
 
 | Area | Condition or behavior | Boundary |
 |---|---|---|
@@ -66,13 +66,13 @@ Build Rust, run the regression suite, then use research_readiness --audit --outp
 
 ### Guard expansion and inspect join coverage
 
-The expansion path now shares research_code_snapshot at entry and before publication. The preparation module checks aggregate consistency and feature joins independently of fitting.
+The expansion path now shares `research_code_snapshot` at entry and before publication. The preparation module checks aggregate consistency and feature joins independently of fitting.
 
 | Area | Condition or behavior | Boundary |
 |---|---|---|
 | Expansion guard | Python/Rust/existing parser files | Clean staging on mutation; do not publish final output |
 | Aggregate validator | Eight splits and all row/cluster denominators | Reject partial, nonfinite, boolean or inconsistent counts |
-| inspect_join | As-of filter and target/split missingness | Does not certify source history or linkage truth |
+| `inspect_join` | As-of filter and target/split missingness | Does not certify source history or linkage truth |
 
 [Common evidence and limits](../../13차/docs/13차_연구준비.md) · [English project guide](levels/level4.md) · [한국어 같은 수준](../../13차/docs/차수설명.md#reading-level-4) · [Previous round](round12.md#reading-level-4)
 
~~~~~
