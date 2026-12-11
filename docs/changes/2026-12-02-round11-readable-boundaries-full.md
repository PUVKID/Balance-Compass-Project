# 11차 교차 수리 전체 비교

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>


**기준 커밋**: `e657ee45011c71f9a8b30421bf31d41e2aa96969`. 공통 성능 함수의 입력 검증·추가 회귀와 관련 문서를 수정했습니다. 이전 차수 소스·기존 원문 diff·실제 학습 중지 상태는 보존했습니다. 이 비교 문서 자체는 자기참조를 피하기 위해 diff에서 제외합니다.

~~~~~diff
diff --git "a/11\354\260\250/README.md" "b/11\354\260\250/README.md"
index 64fe17e..5ef9701 100644
--- "a/11\354\260\250/README.md"
+++ "b/11\354\260\250/README.md"
@@ -2,13 +2,16 @@
 
 공통 성능 계산의 입력·수치 경계를 보강한다.
 
-| 범위 | 10차 | 11차 |
-|---|---|---|
-| 특징·공간 경계 | 수리 완료 | 보존 |
-| 공통 성능 함수 | 오입력 방송·NaN·음수 폭 가능 | 유효성·overflow 차단 |
-| 회귀 | 178개 | 184개 |
-| 실제 연구 | 학습 중지·성과 미측정 | 유지 |
+| 범위 | 10차 | 11차 초기 공개 | 11차 교차 수리 |
+|---|---|---|---|
+| 특징·공간 경계 | 수리 완료 | 보존 | 보존 |
+| 공통 성능 함수 | 오입력 방송·NaN·음수 폭 가능 | 유효성·overflow 차단 | 복소 입력·alpha 형상·변환 예외 보강 |
+| 회귀 | 178개 | 184개 | **188개** |
+| 실제 연구 | 학습 중지·성과 미측정 | 유지 | 유지 |
 
 [상세](docs/차수설명.md) · [비교](docs/차수비교.md) · [전체 차수](docs/차수목록.md) · [English](../en/docs/round11.md)
 
-실제 취득·학습은 stopped_by_user 상태를 유지한다. 단지 ID 미상31행, 독립 위치 정답, 계약 당시 시설·인구·임대차 판본의 유효성은 미입증이다. 실제 성능과 가설 지지를 측정하지 않았다. 4,845,086행 전수 감사는8차 기록이며 이번 재검증에서 반복하지 않았다. 오류의 절대 부재나 완성 논문을 주장하지 않는다.
+실제 취득·학습은 `stopped_by_user` 상태를 유지한다. 단지 ID 미상 31행, 독립 위치 정답, 계약 당시 시설·인구·임대차 판본의 유효성은 미입증이다. 실제 성능과 가설 지지를 측정하지 않았다. 4,845,086행 전수 감사는 8차 기록이며 이번 재검증에서 반복하지 않았다. 오류의 절대 부재나 완성 논문을 주장하지 않는다.
+
+
+**11차 교차 수리 완료:** 복소 입력·alpha 형상·변환 예외를 보완하고 **전체 188개 검사**를 통과했습니다. [수리와 실제 검사 관측](docs/11차_성능경계검증.md)에서 기존 184개 검사와 구분해 확인할 수 있습니다.
diff --git "a/11\354\260\250/docs/11\354\260\250_\354\204\261\353\212\245\352\262\275\352\263\204\352\262\200\354\246\235.md" "b/11\354\260\250/docs/11\354\260\250_\354\204\261\353\212\245\352\262\275\352\263\204\352\262\200\354\246\235.md"
index 0078573..3eef341 100644
--- "a/11\354\260\250/docs/11\354\260\250_\354\204\261\353\212\245\352\262\275\352\263\204\352\262\200\354\246\235.md"
+++ "b/11\354\260\250/docs/11\354\260\250_\354\204\261\353\212\245\352\262\275\352\263\204\352\262\200\354\246\235.md"
@@ -1,33 +1,64 @@
 # 11차 성능 계산 입력·수치 경계 검증
 
-기준은 가독성 개선을 보존한 공개10차 72e66d507이다. 기존8가설·15개 평가·수식·시간분할·과학적 문턱을 유지하며 공통 성능 함수의 기술 입력 계약만 수리했다.
+기준은 가독성 개선을 보존한 공개 10차 72e66d507이다. 기존 8개 가설·15개 평가·수식·시간 분할·과학적 문턱을 유지하며 공통 성능 함수의 기술 입력 계약만 수리했다.
 
 | 경계 | 재현된 기존 동작 | 11차 동작 |
 |---|---|---|
-| 정답[100,200], 예측[[100],[200]] | numpy 방송으로2×2차이가 생성되어 MAE50원·RMSE70.710678원 | 같은 길이의 비어 있지 않은1차원 벡터만 허용 |
-| 정답·예측 빈 배열 또는 NaN/inf | n=0 또는 NaN 성능 반환 | ValueError로 계산 전 거부 |
-| 반경−10, 같은 정답·예측 | 구간 폭−20·점수380 | 유한한 음수 아닌 스칼라만 허용 |
-| alpha 0/1, 비스칼라 반경 | 의미 없는 결과 또는 산술 오류 | 0<alpha<1 검사와 반경 형상 검사 |
-| 잔차 스칼라/2차원 | TypeError 또는 모호한 순위 선택 | conformal_radius에서1차원 검사 |
-| 정답1e308·예측−1e308 | 무한대 오차 반환 | 부동소수점 범위 초과를 ValueError로 거부 |
+| 정답 `[100, 200]`, 예측 `[[100], [200]]` | NumPy 브로드캐스팅으로 2 × 2 차이가 생성되어 MAE 50원·RMSE 70.710678원 | 같은 길이의 비어 있지 않은 1차원 벡터만 허용 |
+| 정답·예측 빈 배열 또는 NaN/inf | n=0 또는 NaN 성능 반환 | `ValueError`로 계산 전 거부 |
+| 반경 −10, 같은 정답·예측 | 구간 폭 −20·점수 380 | 유한한 음수 아닌 스칼라만 허용 |
+| `alpha` 0/1, 비스칼라 반경 | 의미 없는 결과 또는 산술 오류 | `0 < alpha < 1` 검사와 반경 형상 검사 |
+| 잔차 스칼라/2차원 | `TypeError` 또는 모호한 순위 선택 | `conformal_radius`에서 1차원 검사 |
+| 정답 1e308·예측 −1e308 | 무한대 오차 반환 | 부동소수점 범위 초과를 `ValueError`로 거부 |
 
 ## 구현과 검증
 
-수정은 rentlab/engine.py의 metrics와 conformal_radius에 한정한다. 정답·예측의 동일 모양,1차원,비어 있지 않음,유한값을 먼저 확인한다. alpha는 반경 미사용 때도 검사한다. 반경0은 허용하고 None이면 구간을 미산출한다. 보정 잔차의 빈 벡터는 기존처럼 None이다. 계산 과정은 numpy errstate로 과대값의 overflow/invalid/divide를 포착하고 반환값도 유한한지 확인한다. 입력 배열을 제자리 수정하지 않는다. 정상 입력의 기존 공식은 변경하지 않는다.
+성능 계산의 `metrics`·`conformal_radius`와 입력 검증을 공유하는 `_real_array`·`_validated_alpha`를 수정했다. 다른 연구·학습 함수는 보존했다.
 
-새 회귀6개 method는 형상·빈값·비유한값·구간인자·잔차벡터·overflow와 정상 입력 보존을 검사한다. 최초5개 검사에서 실패11개·오류4개를 관측했고, overflow 추가 검사도 수정 전 실패를 확인했다. 새11차 폴더에는 로컬 Rust 실행파일이 없어 최초 전체183개 검사에서 실패2개·오류19개가 발생했다. 공식 프로젝트 빌드 스크립트로 동일 Rust 소스를 다시 빌드한 뒤184개를 재검증한다. 이 환경 실패는 수리 전 회귀 실패와 구분해 비공개 근거에 보존한다.
+정답·예측의 동일 모양, 1차원, 비어 있지 않음, 유한값을 먼저 확인한다. `alpha`는 반경 미사용 때도 검사한다. 반경 0은 허용하고 `None`이면 구간을 미산출한다. 보정 잔차의 빈 벡터는 기존처럼 `None`이다.
+
+계산 과정은 numpy `errstate`로 과대값의 overflow/invalid/divide를 포착하고 반환값도 유한한지 확인한다. 입력 배열을 제자리 수정하지 않는다. 정상 입력의 기존 공식은 변경하지 않는다.
+
+새 회귀 6개 메서드는 형상·빈값·비유한값·구간인자·잔차벡터·overflow와 정상 입력 보존을 검사한다. 최초 5개 검사에서 실패 11개·오류 4개를 관측했고, overflow 추가 검사도 수정 전 실패를 확인했다.
+
+새 11차 폴더에는 로컬 Rust 실행파일이 없어 최초 전체 183개 검사에서 실패 2개·오류 19개가 발생했다. 공식 프로젝트 빌드 스크립트로 동일 Rust 소스를 다시 빌드한 뒤 184개가 통과했다. 이 관측과 교차 수리 후 188개 검사는 아래에서 구분한다. 이 환경 실패는 수리 전 회귀 실패와 구분해 비공개 근거에 보존한다.
 
 | 정상 입력 | 기존 공식 | 검증 값 |
 |---|---|---|
-| 정답100/200/300, 예측90/210/300 | MAE=mean(abs(y−p)) | 20/3원 |
+| 정답 `100/200/300`, 예측 `90/210/300` | MAE=mean(abs(y−p)) | 20/3원 |
 | 같은 입력 | RMSE=sqrt(mean((y−p)²)) | sqrt(200/3)원 |
-| 반경10 | 포함률·폭·interval score | 1·20원·20원 |
-| 보정 잔차0..9, alpha0.1 | ceil((n+1)(1−alpha))번째 순위 | 반경9 |
+| 반경 10 | 포함률·폭·interval score | 1·20원·20원 |
+| 보정 잔차 `0..9`, `alpha` `0.1` | ceil((n+1)(1−`alpha`))번째 순위 | 반경 9 |
 
 추가 무작위 산술 대조는 학습 없이 저장된 성능 공식만 검사한다. 인용과 연구 수식은 기존 [가설·수식](논문_가설과_수식.md)을 따른다. 이번 수정은 새로운 통계 추정량이나 보장 이론이 아니다.
 
 ## 남은 한계
 
-실제 취득·학습은 stopped_by_user 상태를 유지한다. 단지 ID 미상31행, 독립 위치 정답, 계약 당시 시설·인구·임대차 판본의 유효성은 미입증이다. 실제 성능과 가설 지지를 측정하지 않았다. 4,845,086행 전수 감사는8차 기록이며 이번 재검증에서 반복하지 않았다. 오류의 절대 부재나 완성 논문을 주장하지 않는다.
+실제 취득·학습은 `stopped_by_user` 상태를 유지한다. 단지 ID 미상 31행, 독립 위치 정답, 계약 당시 시설·인구·임대차 판본의 유효성은 미입증이다. 실제 성능과 가설 지지를 측정하지 않았다. 4,845,086행 전수 감사는 8차 기록이며 이번 재검증에서 반복하지 않았다. 오류의 절대 부재나 완성 논문을 주장하지 않는다.
+
+[전체 차이](전체차이.diff) · [직전 10차](10차_특징경계검증.md)
+
+
+## 교차 검증 후 추가 수리
+
+| 입력 경계 | 수리 전 관측 | 현재 처리 |
+|---|---|---|
+| 복소 정답·예측·반경·잔차 | 실수 변환이 허수부를 버려 MAE 0 등의 정상값을 반환 | 복소 dtype와 object 배열 속 복소 값을 변환 전에 거부 |
+| alpha 벡터·행렬·문자·복소 값 | 일부 배열을 통과시키거나 다른 예외 발생 | 유한한 실수 스칼라와 `0 < alpha < 1`을 먼저 검사 |
+| 큰 정수·실수 변환 실패 | `OverflowError`·`TypeError` 발생 | **`ValueError`로 입력 오류를 알림** |
+
+정상 실수 입력의 기존 계산식, 빈 보정 잔차의 `None`, 반경 0, 입력 배열 보존은 유지한다. 숫자 배열의 실수 변환 가능 여부와 alpha의 실수 스칼라 조건은 별도로 검사한다.
+
+## 실제 검사 관측
+
+| 수행·시점 | 범위 | 관측 결과 |
+|---|---|---|
+| 기존 구현 검증 · 2026-12-02 | 기존 전체 184개 | 통과 · 107.078초 |
+| 기존 독립 검증 · 2026-11-27 | 기존 전체 184개 | 통과 · 18.063초. 12월 2일 새 실행과 구분 |
+| 기존 제어 산술 | 175개 입력·1,050개 수치 | 최대 절대 차이 2.0209699869155884e-7. 실제 예측 성능이 아님 |
+| 교차 수리 전·후 · 2026-12-02 | 새 회귀 4개 | 수리 전 실패 10개·오류 18개, 수리 후 4개 통과 |
+| 교차 수리 후 통합 · 2026-12-02 | **전체 188개** | **통과** · 88.399초 |
+
+통합 검사는 공개 코드와 같은 비공개 실행 사본에서 수행했다. 현재 11차 Rust 소스와 기존 실행 파일의 바이트를 확인해 사용했으며, 이번 교차 수리에서 Rust를 새로 빌드했다고 주장하지 않는다. 테스트의 합성 적합·로컬 HTTP 검사는 실제 자료 취득·실제 학습과 구분한다.
 
-[전체 차이](전체차이.diff) · [직전10차](10차_특징경계검증.md)
+[수리·검사 수치와 코드 지문](성능경계_교차수리.json) · [이번 교차 수리 전체 비교](../../docs/changes/2026-12-02-round11-readable-boundaries-full.md)
diff --git "a/11\354\260\250/docs/\354\204\261\353\212\245\352\262\275\352\263\204_\352\265\220\354\260\250\354\210\230\353\246\254.json" "b/11\354\260\250/docs/\354\204\261\353\212\245\352\262\275\352\263\204_\352\265\220\354\260\250\354\210\230\353\246\254.json"
new file mode 100644
index 0000000..86df6ab
--- /dev/null
+++ "b/11\354\260\250/docs/\354\204\261\353\212\245\352\262\275\352\263\204_\352\265\220\354\260\250\354\210\230\353\246\254.json"
@@ -0,0 +1,39 @@
+{
+  "schema_version": 1,
+  "baseline_commit": "e657ee45011c71f9a8b30421bf31d41e2aa96969",
+  "observed_date": "2026-12-02",
+  "scope": "Round 11 cross-review repair of real numeric inputs, scalar alpha and conversion errors",
+  "engine_sha256": "71491bf23aa649a77c0349ce58432e74e182bc29819c63df8376e90ddfc5667a",
+  "regression_sha256": "d02894dc6a1a37754648f1972d7e3ea80634b56ed58af49d6413016956893d2c",
+  "new_regression_methods": 4,
+  "before": {
+    "failures": 10,
+    "errors": 18
+  },
+  "after": {
+    "new_regression_passed": 4,
+    "full_test_count": 188,
+    "full_exit_code": 0,
+    "full_test_seconds": 88.399
+  },
+  "original_tests_preserved": 184,
+  "original_implementation_observation": {
+    "date": "2026-12-02",
+    "tests": 184,
+    "seconds": 107.078
+  },
+  "original_independent_observation": {
+    "date": "2026-11-27",
+    "tests": 184,
+    "seconds": 18.063
+  },
+  "prior_controlled_arithmetic": {
+    "inputs": 175,
+    "scalar_comparisons": 1050,
+    "maximum_absolute_difference": 2.0209699869155884e-07
+  },
+  "real_data_training": "stopped_by_user",
+  "full_data_audit_round": 8,
+  "new_full_data_audit": false,
+  "new_rust_build": false
+}
diff --git "a/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md" "b/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
index 8c5a9ca..1bf7445 100644
--- "a/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
+++ "b/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
@@ -4,7 +4,7 @@
 
 | 상황 | 판단 | 동작 |
 |---|---|---|
-| 정답2개·예측열2행 | 짝을 이루는1차원 필요 | 2차원 입력 거부 |
+| 정답 2개·예측 열 2행 | 짝을 이루는 1차원 필요 | 2차원 입력 거부 |
 | 빈 값·NaN | 계산 근거 부족 | 숫자 성과로 표시하지 않음 |
 | 음수 반경 | 구간 정의 위반 | 계산 중단 |
 
diff --git "a/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md" "b/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
index 30871c5..e78c0d6 100644
--- "a/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
+++ "b/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
@@ -1,11 +1,11 @@
 # LEVEL 2 - Explorer
 
-같은 길이의 유한한 정답·예측을 확인한 뒤 오차와 구간을 계산한다. 작은 보정 표본은 반경을 만들 수 없으며 None을 유지한다.
+같은 길이의 유한한 정답·예측을 확인한 뒤 오차와 구간을 계산한다. 작은 보정 표본은 반경을 만들 수 없으며 `None`을 유지한다.
 
 | 입력 | 조건 | 출력 |
 |---|---|---|
-| 정답/예측 | 동일 길이1차원·비어 있지 않음 | MAE/RMSE |
-| 반경 | None 또는 유한한0이상 스칼라 | 구간 미산출 또는 포함률/폭 |
-| 잔차 | 유한한0이상1차원 | 고정 순위 또는None |
+| 정답/예측 | 동일 길이 1차원·비어 있지 않음 | MAE/RMSE |
+| 반경 | `None` 또는 유한한 0 이상 스칼라 | 구간 미산출 또는 포함률/폭 |
+| 잔차 | 유한한 0 이상 1차원 | 고정 순위 또는 `None` |
 
 [상세](../차수설명.md#user-content-reading-level-2) · [공통 계약](../11차_성능경계검증.md)
diff --git "a/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md" "b/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
index 8d505a8..8eb72e0 100644
--- "a/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
+++ "b/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
@@ -1,11 +1,12 @@
 # LEVEL 3 - Practitioner
 
-Python3.12와 고정 의존성에서 scripts/build_rust.ps1로 로컬 Rust 파서를 빌드하고 python -B -X utf8 -m unittest discover -s tests -v를 실행한다. 전체184개 검사로 회귀를 확인한다. 실제 학습은 재개하지 않는다.
+Python 3.12와 고정 의존성에서 `scripts/build_rust.ps1`로 로컬 Rust 파서를 빌드하고 `python -B -X utf8 -m unittest discover -s tests -v`를 실행한다. 기존 184개와 추가 4개를 합친 **188개 검사**로 회귀를 확인했다. 실제 학습은 재개하지 않는다.
 
 | 검사 | 파일/명령 | 기대 |
 |---|---|---|
-| 새6개 회귀 | test_metric_boundaries_v11.py | 유효 경계 보존·잘못된 입력 ValueError |
-| 전체184개 | unittest discover | 기존 경로 보존 |
-| Rust 필요 | scripts/build_rust.ps1 | 이전 실행파일로 몰래 대체하지 않음 |
+| 기존 11차 6개 회귀 | `test_metric_boundaries_v11.py` | 유효 경계 보존·잘못된 입력 `ValueError` |
+| 교차 수리 4개 회귀 | `test_metric_real_values_v11.py` | 복소 입력·alpha 형상·변환 오류 거부 |
+| 전체 188개 | unittest discover | 기존 경로 보존 |
+| Rust 필요 | `scripts/build_rust.ps1` | 이전 실행 파일로 대체하지 않음 |
 
 [상세](../차수설명.md#user-content-reading-level-3) · [공통 계약](../11차_성능경계검증.md)
diff --git "a/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md" "b/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
index 96fcc21..6eb629b 100644
--- "a/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
+++ "b/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
@@ -1,11 +1,11 @@
 # LEVEL 4 - Advanced
 
-metrics는 numpy 방송 전에 벡터 차원·동일 shape·유한값을 검사한다. conformal_radius는1차원 잔차를 요구한다. errstate와 반환값 검사가 overflow를 통계 결과로 내보내지 않게 한다.
+`metrics`는 `_real_array`와 `_validated_alpha`로 복소 입력·alpha 형상을 먼저 확인하고, NumPy 브로드캐스팅 전에 벡터 차원·동일 shape·유한값을 검사한다. `conformal_radius`는 1차원 잔차를 요구한다. `errstate`와 반환값 검사가 overflow를 통계 결과로 내보내지 않게 한다.
 
 | 함수/단계 | 수리 | 보존 |
 |---|---|---|
-| metrics 입구 | shape·비어 있지 않음·finite | 정상 공식 유지 |
-| conformal_radius | ndim==1 | 빈 잔차None |
-| metrics 산술 | overflow/invalid/divide 포착 | 입력 원본 불변 |
+| `metrics` 입구 | shape·비어 있지 않음·finite | 정상 공식 유지 |
+| `conformal_radius` | `ndim==1` | 빈 잔차 `None` |
+| `metrics` 산술 | overflow/invalid/divide 포착 | 입력 원본 불변 |
 
 [상세](../차수설명.md#user-content-reading-level-4) · [공통 계약](../11차_성능경계검증.md)
diff --git "a/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md" "b/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
index c00db51..31231da 100644
--- "a/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
+++ "b/11\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
@@ -4,8 +4,8 @@
 
 | 증거 | 입증 범위 | 미입증 |
 |---|---|---|
-| 184회귀·직접 산술 | 정상 입력의 공식 일치 | 실제 예측 성능 |
-| ValueError 경계 | 오입력 점수화 차단 | 모든 오류의 부재 |
+| 기존 184개 + 추가 4개 회귀·기존 직접 산술 | 정상 입력의 공식 일치 | 실제 예측 성능 |
+| `ValueError` 경계 | 오입력 점수화 차단 | 모든 오류의 부재 |
 | 중지 기록 불변 | 실제 학습 미실행 | 대규모 실험 완료 |
 
 [상세](../차수설명.md#user-content-reading-level-5) · [공통 계약](../11차_성능경계검증.md)
diff --git "a/11\354\260\250/docs/\354\260\250\354\210\230\353\271\204\352\265\220.md" "b/11\354\260\250/docs/\354\260\250\354\210\230\353\271\204\352\265\220.md"
index 8b9f0a4..335026c 100644
--- "a/11\354\260\250/docs/\354\260\250\354\210\230\353\271\204\352\265\220.md"
+++ "b/11\354\260\250/docs/\354\260\250\354\210\230\353\271\204\352\265\220.md"
@@ -1,12 +1,28 @@
 # 10차 → 11차
 
-| 범위 | 10차 | 11차 |
-|---|---|---|
-| 특징·공간 경계 | 수리 완료 | 보존 |
-| 공통 성능 함수 | 오입력 방송·NaN·음수 폭 가능 | 유효성·overflow 차단 |
-| 회귀 | 178개 | 184개 |
-| 실제 연구 | 학습 중지·성과 미측정 | 유지 |
+| 범위 | 10차 | 11차 초기 공개 | 11차 교차 수리 |
+|---|---|---|---|
+| 특징·공간 경계 | 수리 완료 | 보존 | 보존 |
+| 공통 성능 함수 | 오입력 방송·NaN·음수 폭 가능 | 유효성·overflow 차단 | 복소 입력·alpha 형상·변환 예외 보강 |
+| 회귀 | 178개 | 184개 | **188개** |
+| 실제 연구 | 학습 중지·성과 미측정 | 유지 | 유지 |
 
-추가: tests/test_metric_boundaries_v11.py, docs/11차_성능경계검증.md. 수정: engine.py 두 함수, 현재 차수 안내·비교·변경기록·5수준·web 차수 표기. 삭제: 없음. 이전 차수 소스는 보존한다.
+추가: `tests/test_metric_boundaries_v11.py`, docs/11차_성능경계검증.md. 초기 수정: `engine.py` 두 함수, 현재 차수 안내·비교·변경기록·5수준·web 차수 표기. 삭제: 없음. 이전 차수 소스는 보존한다.
 
 [전체 차이](전체차이.diff) · [상세](차수설명.md)
+
+
+<a id="cross-review-changes"></a>
+
+## 교차 검증 후 추가·수정
+
+| 구분 | 경로·심볼 | 변경 |
+|---|---|---|
+| 추가 | `tests/test_metric_real_values_v11.py` | 복소 입력·alpha·변환 실패·정상 입력의 회귀 4개 |
+| 추가 | `docs/성능경계_교차수리.json` | 코드·회귀 지문과 검사 관측을 구분 |
+| 수정 | `rentlab/engine.py`의 `metrics`·`conformal_radius` | 입력 검증 함수를 호출 |
+| 추가 함수 | `_real_array`·`_validated_alpha` | 변환 전 복소수 거부·실수 스칼라 검사·예외 정리 |
+| 수정 | 차수·전체 안내의 한영 문단과 표 | 현재 188개와 초기 184개를 구분하고 같은 수준을 동기화 |
+| 삭제 | 없음 | 이전 차수 소스·원문 비교·연구 조건 보존 |
+
+[교차 수리 전체 비교](../../docs/changes/2026-12-02-round11-readable-boundaries-full.md) · [검사 관측과 코드 지문](성능경계_교차수리.json)
diff --git "a/11\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md" "b/11\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md"
index 809f464..5feb82e 100644
--- "a/11\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md"
+++ "b/11\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md"
@@ -12,11 +12,11 @@
 
 | 상황 | 판단 | 동작 |
 |---|---|---|
-| 정답2개·예측열2행 | 짝을 이루는1차원 필요 | 2차원 입력 거부 |
+| 정답 2개·예측 열 2행 | 짝을 이루는 1차원 필요 | 2차원 입력 거부 |
 | 빈 값·NaN | 계산 근거 부족 | 숫자 성과로 표시하지 않음 |
 | 음수 반경 | 구간 정의 위반 | 계산 중단 |
 
-[공통 계약](11차_성능경계검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨1.md) · [English](../../en/docs/round11.md#user-content-reading-level-1) · [이전10차](../../10차/docs/차수설명.md#user-content-reading-level-1)
+[공통 계약](11차_성능경계검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨1.md) · [English](../../en/docs/round11.md#user-content-reading-level-1) · [이전 10차](../../10차/docs/차수설명.md#user-content-reading-level-1)
 
 <a id="reading-level-2"></a>
 
@@ -24,15 +24,15 @@
 
 ### 정답·예측·반경의 흐름
 
-같은 길이의 유한한 정답·예측을 확인한 뒤 오차와 구간을 계산한다. 작은 보정 표본은 반경을 만들 수 없으며 None을 유지한다.
+같은 길이의 유한한 정답·예측을 확인한 뒤 오차와 구간을 계산한다. 작은 보정 표본은 반경을 만들 수 없으며 `None`을 유지한다.
 
 | 입력 | 조건 | 출력 |
 |---|---|---|
-| 정답/예측 | 동일 길이1차원·비어 있지 않음 | MAE/RMSE |
-| 반경 | None 또는 유한한0이상 스칼라 | 구간 미산출 또는 포함률/폭 |
-| 잔차 | 유한한0이상1차원 | 고정 순위 또는None |
+| 정답/예측 | 동일 길이 1차원·비어 있지 않음 | MAE/RMSE |
+| 반경 | `None` 또는 유한한 0 이상 스칼라 | 구간 미산출 또는 포함률/폭 |
+| 잔차 | 유한한 0 이상 1차원 | 고정 순위 또는 `None` |
 
-[공통 계약](11차_성능경계검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨2.md) · [English](../../en/docs/round11.md#user-content-reading-level-2) · [이전10차](../../10차/docs/차수설명.md#user-content-reading-level-2)
+[공통 계약](11차_성능경계검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨2.md) · [English](../../en/docs/round11.md#user-content-reading-level-2) · [이전 10차](../../10차/docs/차수설명.md#user-content-reading-level-2)
 
 <a id="reading-level-3"></a>
 
@@ -40,15 +40,16 @@
 
 ### 실행과 실패 해석
 
-Python3.12와 고정 의존성에서 scripts/build_rust.ps1로 로컬 Rust 파서를 빌드하고 python -B -X utf8 -m unittest discover -s tests -v를 실행한다. 전체184개 검사로 회귀를 확인한다. 실제 학습은 재개하지 않는다.
+Python 3.12와 고정 의존성에서 `scripts/build_rust.ps1`로 로컬 Rust 파서를 빌드하고 `python -B -X utf8 -m unittest discover -s tests -v`를 실행한다. 기존 184개와 추가 4개를 합친 **188개 검사**로 회귀를 확인했다. 실제 학습은 재개하지 않는다.
 
 | 검사 | 파일/명령 | 기대 |
 |---|---|---|
-| 새6개 회귀 | test_metric_boundaries_v11.py | 유효 경계 보존·잘못된 입력 ValueError |
-| 전체184개 | unittest discover | 기존 경로 보존 |
-| Rust 필요 | scripts/build_rust.ps1 | 이전 실행파일로 몰래 대체하지 않음 |
+| 기존 11차 6개 회귀 | `test_metric_boundaries_v11.py` | 유효 경계 보존·잘못된 입력 `ValueError` |
+| 교차 수리 4개 회귀 | `test_metric_real_values_v11.py` | 복소 입력·alpha 형상·변환 오류 거부 |
+| 전체 188개 | unittest discover | 기존 경로 보존 |
+| Rust 필요 | `scripts/build_rust.ps1` | 이전 실행 파일로 대체하지 않음 |
 
-[공통 계약](11차_성능경계검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨3.md) · [English](../../en/docs/round11.md#user-content-reading-level-3) · [이전10차](../../10차/docs/차수설명.md#user-content-reading-level-3)
+[공통 계약](11차_성능경계검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨3.md) · [English](../../en/docs/round11.md#user-content-reading-level-3) · [이전 10차](../../10차/docs/차수설명.md#user-content-reading-level-3)
 
 <a id="reading-level-4"></a>
 
@@ -56,15 +57,15 @@ Python3.12와 고정 의존성에서 scripts/build_rust.ps1로 로컬 Rust 파
 
 ### 산술 전에 모양을 확인하기
 
-metrics는 numpy 방송 전에 벡터 차원·동일 shape·유한값을 검사한다. conformal_radius는1차원 잔차를 요구한다. errstate와 반환값 검사가 overflow를 통계 결과로 내보내지 않게 한다.
+`metrics`는 `_real_array`와 `_validated_alpha`로 복소 입력·alpha 형상을 먼저 확인하고, NumPy 브로드캐스팅 전에 벡터 차원·동일 shape·유한값을 검사한다. `conformal_radius`는 1차원 잔차를 요구한다. `errstate`와 반환값 검사가 overflow를 통계 결과로 내보내지 않게 한다.
 
 | 함수/단계 | 수리 | 보존 |
 |---|---|---|
-| metrics 입구 | shape·비어 있지 않음·finite | 정상 공식 유지 |
-| conformal_radius | ndim==1 | 빈 잔차None |
-| metrics 산술 | overflow/invalid/divide 포착 | 입력 원본 불변 |
+| `metrics` 입구 | shape·비어 있지 않음·finite | 정상 공식 유지 |
+| `conformal_radius` | `ndim==1` | 빈 잔차 `None` |
+| `metrics` 산술 | overflow/invalid/divide 포착 | 입력 원본 불변 |
 
-[공통 계약](11차_성능경계검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨4.md) · [English](../../en/docs/round11.md#user-content-reading-level-4) · [이전10차](../../10차/docs/차수설명.md#user-content-reading-level-4)
+[공통 계약](11차_성능경계검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨4.md) · [English](../../en/docs/round11.md#user-content-reading-level-4) · [이전 10차](../../10차/docs/차수설명.md#user-content-reading-level-4)
 
 <a id="reading-level-5"></a>
 
@@ -76,8 +77,8 @@ metrics는 numpy 방송 전에 벡터 차원·동일 shape·유한값을 검사
 
 | 증거 | 입증 범위 | 미입증 |
 |---|---|---|
-| 184회귀·직접 산술 | 정상 입력의 공식 일치 | 실제 예측 성능 |
-| ValueError 경계 | 오입력 점수화 차단 | 모든 오류의 부재 |
+| 기존 184개 + 추가 4개 회귀·기존 직접 산술 | 정상 입력의 공식 일치 | 실제 예측 성능 |
+| `ValueError` 경계 | 오입력 점수화 차단 | 모든 오류의 부재 |
 | 중지 기록 불변 | 실제 학습 미실행 | 대규모 실험 완료 |
 
-[공통 계약](11차_성능경계검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨5.md) · [English](../../en/docs/round11.md#user-content-reading-level-5) · [이전10차](../../10차/docs/차수설명.md#user-content-reading-level-5)
+[공통 계약](11차_성능경계검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨5.md) · [English](../../en/docs/round11.md#user-content-reading-level-5) · [이전 10차](../../10차/docs/차수설명.md#user-content-reading-level-5)
diff --git "a/11\354\260\250/rentlab/engine.py" "b/11\354\260\250/rentlab/engine.py"
index be9320c..dad5957 100644
--- "a/11\354\260\250/rentlab/engine.py"
+++ "b/11\354\260\250/rentlab/engine.py"
@@ -191,9 +191,36 @@ def split_data(data: pd.DataFrame, holdout_region: str | None = None) -> dict[st
     return result
 
 
+def _real_array(value, label):
+    """Reject complex values before conversion; keep conversion errors in the public contract."""
+    try:
+        raw = np.asarray(value)
+        if np.iscomplexobj(raw) or (raw.dtype.kind == 'O' and any(
+                isinstance(item, (complex, np.complexfloating)) for item in raw.flat)):
+            raise ValueError(f"{label}에는 복소수를 사용할 수 없습니다")
+        with np.errstate(over='raise', invalid='raise'):
+            return np.asarray(raw, dtype=float)
+    except (TypeError, ValueError, OverflowError, FloatingPointError) as error:
+        raise ValueError(f"{label}은 실수로 변환할 수 있는 입력이어야 합니다") from error
+
+
+def _validated_alpha(alpha):
+    try:
+        raw = np.asarray(alpha)
+        if raw.ndim != 0 or raw.dtype.kind not in 'iuf':
+            raise ValueError("alpha는 실수 스칼라여야 합니다")
+        value = float(raw)
+        if not np.isfinite(value) or not 0 < value < 1:
+            raise ValueError("alpha는 0과 1 사이의 유한한 값이어야 합니다")
+        return value
+    except (TypeError, ValueError, OverflowError) as error:
+        raise ValueError("alpha는 0과 1 사이의 유한한 실수 스칼라여야 합니다") from error
+
+
 def conformal_radius(residuals, alpha=0.1):
-    values = np.asarray(residuals, dtype=float)
-    if values.ndim != 1 or not 0 < alpha < 1 or not np.isfinite(values).all() or (values < 0).any():
+    values = _real_array(residuals, "보정 잔차")
+    alpha = _validated_alpha(alpha)
+    if values.ndim != 1 or not np.isfinite(values).all() or (values < 0).any():
         raise ValueError("보정 잔차와 alpha가 유효하지 않습니다")
     rank = math.ceil((len(values) + 1) * (1 - alpha))
     if rank > len(values) or not len(values):
@@ -202,13 +229,14 @@ def conformal_radius(residuals, alpha=0.1):
 
 
 def metrics(actual, predicted, radius=None, alpha=0.1):
-    y, p = np.asarray(actual, dtype=float), np.asarray(predicted, dtype=float)
+    y, p = _real_array(actual, "정답"), _real_array(predicted, "예측")
+    alpha = _validated_alpha(alpha)
     if y.ndim != 1 or p.ndim != 1 or y.shape != p.shape or not len(y):
         raise ValueError("성능 계산에는 같은 길이의 비어 있지 않은 1차원 정답·예측이 필요합니다")
-    if not np.isfinite(y).all() or not np.isfinite(p).all() or not 0 < alpha < 1:
+    if not np.isfinite(y).all() or not np.isfinite(p).all():
         raise ValueError("성능 계산의 정답·예측은 유한해야 하며 alpha는 0과 1 사이여야 합니다")
     if radius is not None:
-        r = np.asarray(radius, dtype=float)
+        r = _real_array(radius, "보정 반경")
         if r.ndim != 0 or not np.isfinite(r) or r < 0:
             raise ValueError("보정 반경은 유한한 음수 아닌 스칼라여야 합니다")
         radius = float(r)
diff --git "a/11\354\260\250/tests/test_metric_real_values_v11.py" "b/11\354\260\250/tests/test_metric_real_values_v11.py"
new file mode 100644
index 0000000..3a11cea
--- /dev/null
+++ "b/11\354\260\250/tests/test_metric_real_values_v11.py"
@@ -0,0 +1,57 @@
+import unittest
+import numpy as np
+from rentlab.engine import metrics, conformal_radius
+
+
+class MetricRealValuesV11(unittest.TestCase):
+    def test_metrics_rejects_complex_inputs_without_truncation(self):
+        for dtype in (np.complex128, object):
+            values = np.array([1 + 100j], dtype=dtype)
+            for label, args in (
+                ('actual', (values, [1])),
+                ('predicted', ([1], values)),
+                ('radius', ([1], [1], np.array(1 + 100j, dtype=dtype))),
+            ):
+                with self.subTest(dtype=str(dtype), argument=label):
+                    with self.assertRaises(ValueError):
+                        metrics(*args)
+
+    def test_conformal_rejects_complex_residuals(self):
+        for dtype in (np.complex128, object):
+            with self.subTest(dtype=str(dtype)):
+                with self.assertRaises(ValueError):
+                    conformal_radius(np.array([1 + 100j, 2], dtype=dtype), .5)
+
+    def test_alpha_requires_finite_real_scalar(self):
+        for alpha in ([.1], [[.1]], np.array([.1]), np.array([[.1]]),
+                      .1 + .2j, np.array(.1 + .2j), '0.1', None, True,
+                      np.nan, np.inf, 10 ** 400):
+            for label, call in (
+                ('metrics', lambda: metrics([1], [1], alpha=alpha)),
+                ('conformal', lambda: conformal_radius(range(10), alpha)),
+            ):
+                with self.subTest(alpha=repr(alpha), function=label):
+                    with self.assertRaises(ValueError):
+                        call()
+        for alpha in (.1, np.float32(.1), np.array(.1)):
+            with self.subTest(valid_alpha=repr(alpha)):
+                self.assertEqual(metrics([1], [1], alpha=alpha)['mae'], 0)
+                self.assertIsNotNone(conformal_radius(range(20), alpha))
+
+    def test_conversion_errors_are_value_errors(self):
+        calls = (
+            lambda: metrics([10 ** 400], [1]),
+            lambda: metrics([1], [10 ** 400]),
+            lambda: metrics([1], [1], radius=10 ** 400),
+            lambda: conformal_radius([10 ** 400]),
+            lambda: metrics(['not-a-number'], [1]),
+            lambda: conformal_radius(['not-a-number']),
+        )
+        for index, call in enumerate(calls):
+            with self.subTest(case=index):
+                with self.assertRaises(ValueError):
+                    call()
+
+
+if __name__ == '__main__':
+    unittest.main()
diff --git "a/11\354\260\250/\353\263\200\352\262\275\352\270\260\353\241\235.md" "b/11\354\260\250/\353\263\200\352\262\275\352\270\260\353\241\235.md"
index 12e45ae..6a57f65 100644
--- "a/11\354\260\250/\353\263\200\352\262\275\352\270\260\353\241\235.md"
+++ "b/11\354\260\250/\353\263\200\352\262\275\352\270\260\353\241\235.md"
@@ -1,12 +1,12 @@
 # 새 연구 11차 변경 기록
 
-| 범위 | 10차 | 11차 |
-|---|---|---|
-| 특징·공간 경계 | 수리 완료 | 보존 |
-| 공통 성능 함수 | 오입력 방송·NaN·음수 폭 가능 | 유효성·overflow 차단 |
-| 회귀 | 178개 | 184개 |
-| 실제 연구 | 학습 중지·성과 미측정 | 유지 |
+| 범위 | 10차 | 11차 초기 공개 | 11차 교차 수리 |
+|---|---|---|---|
+| 특징·공간 경계 | 수리 완료 | 보존 | 보존 |
+| 공통 성능 함수 | 오입력 방송·NaN·음수 폭 가능 | 유효성·overflow 차단 | 복소 입력·alpha 형상·변환 예외 보강 |
+| 회귀 | 178개 | 184개 | **188개** |
+| 실제 연구 | 학습 중지·성과 미측정 | 유지 | 유지 |
 
-추가/수정/삭제의 전체 내용은 [직전 비교](docs/차수비교.md)와 [전체 차이](docs/전체차이.diff)에 보존한다.
+초기 11차 변경은 [초기 전체 차이](docs/전체차이.diff)에 보존한다. 교차 수리의 새 회귀 4개·입력 검증 함수 2개·수리 JSON 및 문서 변경은 [추가·수정 목록](docs/차수비교.md#user-content-cross-review-changes)과 [교차 수리 전체 비교](../docs/changes/2026-12-02-round11-readable-boundaries-full.md)에서 확인할 수 있다.
 
-실제 취득·학습은 stopped_by_user 상태를 유지한다. 단지 ID 미상31행, 독립 위치 정답, 계약 당시 시설·인구·임대차 판본의 유효성은 미입증이다. 실제 성능과 가설 지지를 측정하지 않았다. 4,845,086행 전수 감사는8차 기록이며 이번 재검증에서 반복하지 않았다. 오류의 절대 부재나 완성 논문을 주장하지 않는다.
+실제 취득·학습은 `stopped_by_user` 상태를 유지한다. 단지 ID 미상 31행, 독립 위치 정답, 계약 당시 시설·인구·임대차 판본의 유효성은 미입증이다. 실제 성능과 가설 지지를 측정하지 않았다. 4,845,086행 전수 감사는 8차 기록이며 이번 재검증에서 반복하지 않았다. 오류의 절대 부재나 완성 논문을 주장하지 않는다.
diff --git "a/11\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md" "b/11\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md"
index 016b008..54c565b 100644
--- "a/11\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md"
+++ "b/11\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md"
@@ -1,5 +1,5 @@
 # 새 연구 11차 사용 안내
 
-Python3.12·고정 의존성과 Rust 빌드가 필요하다. scripts/build_rust.ps1 실행 후 python -B -X utf8 -m unittest discover -s tests -v로184개 검사를 실행한다. 실제 자료 취득·학습은 계속 중지한다.
+Python 3.12·고정 의존성과 Rust 빌드가 필요하다. `scripts/build_rust.ps1` 실행 후 `python -B -X utf8 -m unittest discover -s tests -v`로 **188개 검사**를 실행한다. 실제 자료 취득·학습은 계속 중지한다.
 
 [계약·실패·수치](docs/11차_성능경계검증.md) · [가설·수식](docs/논문_가설과_수식.md)
diff --git a/README.md b/README.md
index 870dfb8..931341f 100644
--- a/README.md
+++ b/README.md
@@ -98,7 +98,7 @@
 | 검증 경로 | 10차 수정 | 검증 범위 |
 |---|---|---|
 | 위치 계산 | 중복 인덱스를 내부 행 위치와 분리 | 원 인덱스·순서·단지별 값 보존 |
-| 식별키 | 숫자/문자 혼합을 임의 변환하지 않고 거부 | 문자열 01과1은 구분, 미상 키는 결측 유지 |
+| 식별키 | 숫자/문자 혼합을 임의 변환하지 않고 거부 | 문자열 `01`과 `1`은 구분, 미상 키는 결측 유지 |
 | 특징 열 | 값/출처/결측 표시 열 모두 충돌 검사 | 기존 계약 열 덮어쓰기 거부 |
 | 회귀·산술 | 178개 검사 및 독립 직선거리 산술 대조 | 실제 위치 정답·역사적 시설 운영 인증 아님 |
 
@@ -111,8 +111,12 @@
 
 | 검증 | 결과 | 해석 |
 |---|---|---|
-| 전체 회귀 | 184개 통과 | 기술 경로 검증 |
-| 정상 수치 | 175입력·1050값 대조 | 실제 예측 성능 아님 |
+| 초기 11차 검사 | 184개 통과 | 초기 공개 코드 관측 |
+| 교차 수리 후 전체 회귀 | **188개 통과** | 새 회귀 4개 포함 |
+| 정상 수치 | 175개 입력·1,050개 수치 대조 | 실제 예측 성능 아님 |
 | 실제 학습 | 중지 유지 | 연구 한계 유지 |
 
 [11차 상세](11차/docs/차수설명.md) · [공통 계약](11차/docs/11차_성능경계검증.md)
+
+
+**11차 교차 수리 완료:** 복소 입력·alpha 형상·변환 예외를 보완하고 **전체 188개 검사**를 통과했습니다. [수리와 실제 검사 관측](11차/docs/11차_성능경계검증.md)에서 기존 184개 검사와 구분해 확인할 수 있습니다.
diff --git a/docs/changes/2026-12-02-round11-readable-boundaries.md b/docs/changes/2026-12-02-round11-readable-boundaries.md
new file mode 100644
index 0000000..a980ecd
--- /dev/null
+++ b/docs/changes/2026-12-02-round11-readable-boundaries.md
@@ -0,0 +1,9 @@
+# 11차 성능 입력 경계와 설명 정리
+
+복소 입력의 허수부가 사라져 정상 성능으로 표시되는 문제, 스칼라가 아닌 alpha 입력 허용, 변환 실패 시 예외 형식 불일치를 수리했습니다. 기존 184개 검사에 새 회귀 4개를 추가해 전체 188개가 통과했습니다.
+
+11차의 숫자·단위·코드 표기를 정리하고 전체 읽기 안내의 10·11차 본문과 표를 해당 차수의 설명에 맞췄습니다. 이전 검사 관측의 시점·주체와 교차 수리 결과를 구분했습니다. 이전 차수 소스·기존 전체 diff·수식·실제 학습 중지와 미측정 한계는 보존했습니다.
+
+[수리·검사 수치와 코드 지문](../../11차/docs/성능경계_교차수리.json)
+
+[수정한 코드·문서 전체 비교](2026-12-02-round11-readable-boundaries-full.md)
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
index 6d84cb7..839ce9d 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2501.md"
@@ -133,7 +133,7 @@
 
 | 상황 | 판단 | 동작 |
 |---|---|---|
-| 정답2개·예측열2행 | 짝을 이루는1차원 필요 | 2차원 입력 거부 |
+| 정답 2개·예측 열 2행 | 짝을 이루는 1차원 필요 | 2차원 입력 거부 |
 | 빈 값·NaN | 계산 근거 부족 | 숫자 성과로 표시하지 않음 |
 | 음수 반경 | 구간 정의 위반 | 계산 중단 |
 
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
index fd76961..5e0ec94 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2502.md"
@@ -117,12 +117,12 @@
 
 ## 10차 기록
 
-원행ID는 계약을, 단지ID는 위치를 가리키며 표 인덱스는 행 표식이다. 01과1처럼 다른 문자열 식별자를 구분한다. 숫자1을 문자열1로 자동 바꿔 연결하지 않는다.
+원행 ID는 계약을, 단지 ID는 위치를 가리키며 표 인덱스는 행 표식이다. `01`과 `1`처럼 다른 문자열 식별자를 구분한다. 숫자 `1`을 문자열 `1`로 자동 바꿔 연결하지 않는다.
 
 | 자료 | 확인 항목 | 결과 |
 |---|---|---|
 | 계약→관측 | 문자열 결합키 | 정확한 키만 연결 |
-| 단지→공간연산 | 고유 cluster_id와 좌표 | 인덱스 중복과 분리 |
+| 단지→공간연산 | 고유 `cluster_id`와 좌표 | 인덱스 중복과 분리 |
 | 특징→출력 | 값·출처·결측 열 | 기존 열과 충돌하면 중단 |
 
 [10차 같은 수준](../../10차/docs/차수설명.md#user-content-reading-level-2) · [공통 수치·제약](../../10차/docs/10차_특징경계검증.md) · [English](../../en/docs/round10.md#user-content-reading-level-2)
@@ -130,12 +130,12 @@
 
 ## 최신 11차
 
-같은 길이의 유한한 정답·예측을 확인한 뒤 오차와 구간을 계산한다. 작은 보정 표본은 반경을 만들 수 없으며 None을 유지한다.
+같은 길이의 유한한 정답·예측을 확인한 뒤 오차와 구간을 계산한다. 작은 보정 표본은 반경을 만들 수 없으며 `None`을 유지한다.
 
 | 입력 | 조건 | 출력 |
 |---|---|---|
-| 정답/예측 | 동일 길이1차원·비어 있지 않음 | MAE/RMSE |
-| 반경 | None 또는 유한한0이상 스칼라 | 구간 미산출 또는 포함률/폭 |
-| 잔차 | 유한한0이상1차원 | 고정 순위 또는None |
+| 정답/예측 | 동일 길이 1차원·비어 있지 않음 | MAE/RMSE |
+| 반경 | `None` 또는 유한한 0 이상 스칼라 | 구간 미산출 또는 포함률/폭 |
+| 잔차 | 유한한 0 이상 1차원 | 고정 순위 또는 `None` |
 
 [11차 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-2) · [공통 계약](../../11차/docs/11차_성능경계검증.md) · [English](../../en/docs/round11.md#user-content-reading-level-2)
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
index 9e329a2..53a2392 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
@@ -118,25 +118,26 @@ Python 3.12와 고정 의존성 및 Rust 파서 환경에서 python -B -X utf8 -
 
 ## 10차 기록
 
-Python3.12·고정 의존성·Rust 파서 환경에서 python -B -X utf8 -m unittest discover -s tests -v를 실행해178개 통과를 관측했다. 식별자 문자열 오류나 기존 열 충돌은 입력을 자동 고치지 않고 ValueError로 알린다. 실제 학습은 중지 상태다.
+Python 3.12·고정 의존성·Rust 파서 환경에서 `python -B -X utf8 -m unittest discover -s tests -v`를 실행해 178개 통과를 관측했다. 식별자 문자열 오류나 기존 열 충돌은 입력을 자동 고치지 않고 `ValueError`로 알린다. 실제 학습은 중지 상태다.
 
 | 검사 | 입력/위치 | 예상 동작 |
 |---|---|---|
-| 회귀7개 | test_feature_boundaries_v10.py | 중복 인덱스·키 자료형·생성 열 검증 |
+| 회귀 7개 | `test_feature_boundaries_v10.py` | 중복 인덱스·키 자료형·생성 열 검증 |
 | 정상 경계 | 01/1, 미상 결합키 | 구분/결측을 보존 |
-| 직접 산술 | 40단지/25역 제어 좌표 | 거리·역수·노선수·환승 대조 |
+| 직접 산술 | 40개 단지 / 25개 역 제어 좌표 | 거리·역수·노선수·환승 대조 |
 
 [10차 같은 수준](../../10차/docs/차수설명.md#user-content-reading-level-3) · [공통 수치·제약](../../10차/docs/10차_특징경계검증.md) · [English](../../en/docs/round10.md#user-content-reading-level-3)
 
 
 ## 최신 11차
 
-Python3.12와 고정 의존성에서 scripts/build_rust.ps1로 로컬 Rust 파서를 빌드하고 python -B -X utf8 -m unittest discover -s tests -v를 실행한다. 전체184개 검사로 회귀를 확인한다. 실제 학습은 재개하지 않는다.
+Python 3.12와 고정 의존성에서 `scripts/build_rust.ps1`로 로컬 Rust 파서를 빌드하고 `python -B -X utf8 -m unittest discover -s tests -v`를 실행한다. 기존 184개와 추가 4개를 합친 **188개 검사**로 회귀를 확인했다. 실제 학습은 재개하지 않는다.
 
 | 검사 | 파일/명령 | 기대 |
 |---|---|---|
-| 새6개 회귀 | test_metric_boundaries_v11.py | 유효 경계 보존·잘못된 입력 ValueError |
-| 전체184개 | unittest discover | 기존 경로 보존 |
-| Rust 필요 | scripts/build_rust.ps1 | 이전 실행파일로 몰래 대체하지 않음 |
+| 기존 11차 6개 회귀 | `test_metric_boundaries_v11.py` | 유효 경계 보존·잘못된 입력 `ValueError` |
+| 교차 수리 4개 회귀 | `test_metric_real_values_v11.py` | 복소 입력·alpha 형상·변환 오류 거부 |
+| 전체 188개 | unittest discover | 기존 경로 보존 |
+| Rust 필요 | `scripts/build_rust.ps1` | 이전 실행 파일로 대체하지 않음 |
 
 [11차 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-3) · [공통 계약](../../11차/docs/11차_성능경계검증.md) · [English](../../en/docs/round11.md#user-content-reading-level-3)
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
index fceaaaa..fafd1db 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
@@ -118,25 +118,25 @@ combine_results는 두 summary를 분석 디렉터리 생성 전에 대조하고
 
 ## 10차 기록
 
-station_features는 내부 reset_index 후 원 인덱스를 복원한다. validate_observations와 join_features는 식별자 타입을 검사한다. join_features는 현재 관측의 생성 열 집합을 계산한 뒤 충돌을 차단한다. 원본 표와 ID를 제자리 수정하지 않는다.
+`station_features`는 내부 `reset_index` 후 원 인덱스를 복원한다. `validate_observations`와 `join_features`는 식별자 타입을 검사한다. `join_features`는 현재 관측의 생성 열 집합을 계산한 뒤 충돌을 차단한다. 원본 표와 ID를 제자리 수정하지 않는다.
 
 | 모듈 | 경계 처리 | 보존 조건 |
 |---|---|---|
-| station_features | 위치 인덱스로 대입 | 원 인덱스·순서 복원 |
-| feature_store | 문자열 ID 검증 | 강제 변환·키 병합 없음 |
-| join_features | feature/+__record/+__missing | 충돌 시 대입 전 실패 |
+| `station_features` | 위치 인덱스로 대입 | 원 인덱스·순서 복원 |
+| `feature_store` | 문자열 ID 검증 | 강제 변환·키 병합 없음 |
+| `join_features` | feature/+__record/+__missing | 충돌 시 대입 전 실패 |
 
 [10차 같은 수준](../../10차/docs/차수설명.md#user-content-reading-level-4) · [공통 수치·제약](../../10차/docs/10차_특징경계검증.md) · [English](../../en/docs/round10.md#user-content-reading-level-4)
 
 
 ## 최신 11차
 
-metrics는 numpy 방송 전에 벡터 차원·동일 shape·유한값을 검사한다. conformal_radius는1차원 잔차를 요구한다. errstate와 반환값 검사가 overflow를 통계 결과로 내보내지 않게 한다.
+`metrics`는 `_real_array`와 `_validated_alpha`로 복소 입력·alpha 형상을 먼저 확인하고, NumPy 브로드캐스팅 전에 벡터 차원·동일 shape·유한값을 검사한다. `conformal_radius`는 1차원 잔차를 요구한다. `errstate`와 반환값 검사가 overflow를 통계 결과로 내보내지 않게 한다.
 
 | 함수/단계 | 수리 | 보존 |
 |---|---|---|
-| metrics 입구 | shape·비어 있지 않음·finite | 정상 공식 유지 |
-| conformal_radius | ndim==1 | 빈 잔차None |
-| metrics 산술 | overflow/invalid/divide 포착 | 입력 원본 불변 |
+| `metrics` 입구 | shape·비어 있지 않음·finite | 정상 공식 유지 |
+| `conformal_radius` | `ndim==1` | 빈 잔차 `None` |
+| `metrics` 산술 | overflow/invalid/divide 포착 | 입력 원본 불변 |
 
 [11차 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-4) · [공통 계약](../../11차/docs/11차_성능경계검증.md) · [English](../../en/docs/round11.md#user-content-reading-level-4)
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
index 1220b3d..f16bd1b 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2505.md"
@@ -122,9 +122,9 @@ BallTree 결과를 별도의 haversine atan2 산술과 대조했다. 이는 같
 
 | 증거 | 확인한 범위 | 확인하지 못한 범위 |
 |---|---|---|
-| 직접 거리 산술 | 최대차<1.924×10⁻⁹m | 현장 측량 정확도 |
-| 개수/환승 대조 | 제어 물리역25개/노선30행 | 전국 시설 완전성·보행거리 |
-| 178개 회귀 | 기술 조건·이전 동작 보존 | 실측 성능·가설 지지·오류부재 절대보장 |
+| 직접 거리 산술 | 최대 차이 < 1.924 × 10⁻⁹ m | 현장 측량 정확도 |
+| 개수/환승 대조 | 제어 물리역 25개 / 노선 30행 | 전국 시설 완전성·보행거리 |
+| 178개 회귀 | 기술 조건·이전 동작 보존 | 실측 성능·가설 지지·오류 부재의 절대 보장 |
 
 [10차 같은 수준](../../10차/docs/차수설명.md#user-content-reading-level-5) · [공통 수치·제약](../../10차/docs/10차_특징경계검증.md) · [English](../../en/docs/round10.md#user-content-reading-level-5)
 
@@ -135,8 +135,8 @@ BallTree 결과를 별도의 haversine atan2 산술과 대조했다. 이는 같
 
 | 증거 | 입증 범위 | 미입증 |
 |---|---|---|
-| 184회귀·직접 산술 | 정상 입력의 공식 일치 | 실제 예측 성능 |
-| ValueError 경계 | 오입력 점수화 차단 | 모든 오류의 부재 |
+| 기존 184개 + 추가 4개 회귀·기존 직접 산술 | 정상 입력의 공식 일치 | 실제 예측 성능 |
+| `ValueError` 경계 | 오입력 점수화 차단 | 모든 오류의 부재 |
 | 중지 기록 불변 | 실제 학습 미실행 | 대규모 실험 완료 |
 
 [11차 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-5) · [공통 계약](../../11차/docs/11차_성능경계검증.md) · [English](../../en/docs/round11.md#user-content-reading-level-5)
diff --git a/en/README.md b/en/README.md
index dfb2e8b..d48b796 100644
--- a/en/README.md
+++ b/en/README.md
@@ -71,4 +71,7 @@ Revision 9 validates both saved summaries before combined analysis and checks ho
 
 | Latest revision | English | Korean | Status |
 |---|---|---|---|
-| Round 11 | [Five levels](docs/round11.md) | [Detailed revision](../11차/docs/차수설명.md) | 184 controlled tests; real training stopped |
+| Round 11 | [Five levels](docs/round11.md) | [Detailed revision](../11차/docs/차수설명.md) | **188 controlled tests** (original 184 + four added); real training stopped |
+
+
+**Round 11 cross-review repair:** complex inputs, alpha shape and conversion exceptions are now checked. All **188 tests passed**. [Observed checks and repair](docs/round11.md#user-content-cross-review-repair-and-observed-checks) distinguishes the original 184-test observations from this repair.
diff --git a/en/docs/levels/level2.md b/en/docs/levels/level2.md
index ee4b113..17b287e 100644
--- a/en/docs/levels/level2.md
+++ b/en/docs/levels/level2.md
@@ -106,7 +106,7 @@ Validate finite nonempty vectors of equal length before computing error. A missi
 | Input | Requirement | Output |
 |---|---|---|
 | Actuals/predictions | Equal one-dimensional vectors | MAE/RMSE |
-| Radius | None or finite nonnegative scalar | Missing interval or interval metrics |
-| Residuals | Finite nonnegative vector | Fixed rank or None |
+| Radius | `None` or finite nonnegative scalar | Missing interval or interval `metrics` |
+| Residuals | Finite nonnegative vector | Fixed rank or `None` |
 
 [Round 11 at this level](../round11.md#user-content-reading-level-2) · [한국어 같은 수준](../../../11차/docs/차수설명.md#user-content-reading-level-2) · [Round 11 source](../../../11차/)
diff --git a/en/docs/levels/level3.md b/en/docs/levels/level3.md
index 447025b..a1fd595 100644
--- a/en/docs/levels/level3.md
+++ b/en/docs/levels/level3.md
@@ -102,12 +102,13 @@ With Python 3.12, fixed dependencies and the Rust parser, run python -B -X utf8
 
 ## Latest Round 11
 
-Use Python 3.12 and fixed dependencies. Build the local Rust parser with scripts/build_rust.ps1, then run python -B -X utf8 -m unittest discover -s tests -v. The suite contains 184 tests. Real-data training remains stopped.
+Use Python 3.12 and fixed dependencies. Build the local Rust parser with `scripts/build_rust.ps1`, then run `python -B -X utf8 -m unittest discover -s tests -v`. The original suite contains 184 tests; four added regression methods bring the current verified total to **188 tests**. Real-data training remains stopped.
 
 | Check | Location | Expected behavior |
 |---|---|---|
-| Six new methods | test_metric_boundaries_v11.py | Reject invalid inputs and preserve valid results |
-| Full suite | 184 tests | Preserve prior behavior |
-| Rust dependency | scripts/build_rust.ps1 | Build current source explicitly |
+| Original six methods | `test_metric_boundaries_v11.py` | Reject invalid inputs and preserve valid results |
+| Four cross-review methods | `test_metric_real_values_v11.py` | Reject complex inputs, invalid alpha shapes and conversion errors |
+| Full suite | 188 tests | Preserve prior behavior |
+| Rust dependency | `scripts/build_rust.ps1` | Build current source explicitly |
 
 [Round 11 at this level](../round11.md#user-content-reading-level-3) · [한국어 같은 수준](../../../11차/docs/차수설명.md#user-content-reading-level-3) · [Round 11 source](../../../11차/)
diff --git a/en/docs/levels/level4.md b/en/docs/levels/level4.md
index 8ed289f..c2f7c76 100644
--- a/en/docs/levels/level4.md
+++ b/en/docs/levels/level4.md
@@ -102,12 +102,12 @@ station_features resets the internal row index and restores the original index a
 
 ## Latest Round 11
 
-metrics validates vector dimensions, matching shapes and finite values before subtraction. conformal_radius requires a residual vector. errstate and finite-output checks reject arithmetic overflow.
+`metrics` uses `_real_array` to reject complex values before conversion and `_validated_alpha` to require a finite real scalar between 0 and 1. It then validates vector dimensions, matching shapes and finite values before subtraction. `conformal_radius` requires a residual vector. `errstate` and finite-output checks reject arithmetic overflow.
 
 | Stage | Repair | Preserved behavior |
 |---|---|---|
-| metrics entry | Shape, nonempty and finite checks | Original valid formulas |
-| conformal_radius | One-dimensional residuals | Empty residuals return None |
+| `metrics` entry | Shape, nonempty and finite checks | Original valid formulas |
+| `conformal_radius` | One-dimensional residuals | Empty residuals return `None` |
 | Arithmetic | Catch overflow/invalid/divide | No in-place input mutation |
 
 [Round 11 at this level](../round11.md#user-content-reading-level-4) · [한국어 같은 수준](../../../11차/docs/차수설명.md#user-content-reading-level-4) · [Round 11 source](../../../11차/)
diff --git a/en/docs/levels/level5.md b/en/docs/levels/level5.md
index da68981..09d9e8b 100644
--- a/en/docs/levels/level5.md
+++ b/en/docs/levels/level5.md
@@ -106,8 +106,8 @@ Input validation prevents ambiguous arrays from producing misleading scores. It
 
 | Evidence | Established scope | Not established |
 |---|---|---|
-| 184 tests and direct arithmetic | Consistency for valid supplied inputs | Real prediction performance |
-| ValueError boundaries | Invalid scoring inputs rejected | Absolute absence of defects |
+| 188 tests and prior direct arithmetic | Consistency for valid supplied inputs | Real prediction performance |
+| `ValueError` boundaries | Invalid scoring inputs rejected | Absolute absence of defects |
 | Unchanged stop record | No real-data training | Completed large experiment |
 
 [Round 11 at this level](../round11.md#user-content-reading-level-5) · [한국어 같은 수준](../../../11차/docs/차수설명.md#user-content-reading-level-5) · [Round 11 source](../../../11차/)
diff --git a/en/docs/round11.md b/en/docs/round11.md
index 698b544..077e82f 100644
--- a/en/docs/round11.md
+++ b/en/docs/round11.md
@@ -6,13 +6,19 @@ Baseline: Round 10, readability revision 72e66d507. The eight hypotheses, fiftee
 |---|---|---|
 | Actuals [100,200], predictions [[100],[200]] | Broadcasting produced MAE 50 and RMSE 70.710678 | Require matching nonempty vectors |
 | Empty or nonfinite arrays | NaN scores | Reject before calculation |
-| Radius −10 | Width −20, score380 | Finite nonnegative scalar radius |
-| Invalid alpha or residual dimensions | Undefined or ambiguous calculation | Validate alpha and residual vector |
+| Radius −10 | Width −20, score 380 | Finite nonnegative scalar radius |
+| Invalid `alpha` or residual dimensions | Undefined or ambiguous calculation | Validate `alpha` and residual vector |
 | 1e308 minus −1e308 | Infinite error | Reject arithmetic overflow |
 
-Five initial regression methods exposed eleven failures and four errors before repair; a further overflow test failed before its repair. The initial full-suite attempt lacked the local Rust binary and failed with two failures and nineteen errors; the parser was rebuilt from the current source. All 184 tests are required after repair. For actuals100/200/300, predictions90/210/300 and radius10, expected MAE=20/3, RMSE=sqrt(200/3), coverage=1, width=20, interval score=20. Empty residuals still return None; radius0 is valid. No input arrays are mutated.
+Five initial regression methods exposed eleven failures and four errors before repair; a further overflow test failed before its repair.
 
-The 31 eligible rows without cluster IDs, independent location truth and complete contract-time facility/population/rental vintages remain unresolved. Real performance is unmeasured. The 4,845,086-row audit is a Round8 observation, not rerun here. No complete manuscript or absolute defect-free claim is made. [Full Korean contract](../../11차/docs/11차_성능경계검증.md) · [Formulas and citations](../../11차/docs/논문_가설과_수식.md) · [Full diff](../../11차/docs/전체차이.diff).
+The initial full-suite attempt lacked the local Rust binary and failed with two failures and nineteen errors; the parser was rebuilt from the current source. The original 184 tests passed; the original implementation and independent runs are separate observations. The current cross-review repair passes all **188 tests**.
+
+For actuals `100/200/300`, predictions `90/210/300` and radius 10, expected MAE=20/3, RMSE=sqrt(200/3), coverage=1, width=20, interval score=20. Empty residuals still return `None`; radius 0 is valid. No input arrays are mutated.
+
+The 31 eligible rows without cluster IDs, independent location truth and complete contract-time facility/population/rental vintages remain unresolved. Real performance is unmeasured. The 4,845,086-row audit is a Round 8 observation, not rerun here. No complete manuscript or absolute defect-free claim is made.
+
+[Full Korean contract](../../11차/docs/11차_성능경계검증.md) · [Formulas and citations](../../11차/docs/논문_가설과_수식.md) · [Full diff](../../11차/docs/전체차이.diff).
 
 <a id="reading-level-1"></a>
 
@@ -41,8 +47,8 @@ Validate finite nonempty vectors of equal length before computing error. A missi
 | Input | Requirement | Output |
 |---|---|---|
 | Actuals/predictions | Equal one-dimensional vectors | MAE/RMSE |
-| Radius | None or finite nonnegative scalar | Missing interval or interval metrics |
-| Residuals | Finite nonnegative vector | Fixed rank or None |
+| Radius | `None` or finite nonnegative scalar | Missing interval or interval `metrics` |
+| Residuals | Finite nonnegative vector | Fixed rank or `None` |
 
 [English project guide](levels/level2.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-2) · [Previous round at this level](round10.md#user-content-reading-level-2)
 
@@ -52,13 +58,14 @@ Validate finite nonempty vectors of equal length before computing error. A missi
 
 ### Run and interpret the checks
 
-Use Python 3.12 and fixed dependencies. Build the local Rust parser with scripts/build_rust.ps1, then run python -B -X utf8 -m unittest discover -s tests -v. The suite contains 184 tests. Real-data training remains stopped.
+Use Python 3.12 and fixed dependencies. Build the local Rust parser with `scripts/build_rust.ps1`, then run `python -B -X utf8 -m unittest discover -s tests -v`. The original suite contains 184 tests; four added regression methods bring the current verified total to **188 tests**. Real-data training remains stopped.
 
 | Check | Location | Expected behavior |
 |---|---|---|
-| Six new methods | test_metric_boundaries_v11.py | Reject invalid inputs and preserve valid results |
-| Full suite | 184 tests | Preserve prior behavior |
-| Rust dependency | scripts/build_rust.ps1 | Build current source explicitly |
+| Original six methods | `test_metric_boundaries_v11.py` | Reject invalid inputs and preserve valid results |
+| Four cross-review methods | `test_metric_real_values_v11.py` | Reject complex inputs, invalid alpha shapes and conversion errors |
+| Full suite | 188 tests | Preserve prior behavior |
+| Rust dependency | `scripts/build_rust.ps1` | Build current source explicitly |
 
 [English project guide](levels/level3.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-3) · [Previous round at this level](round10.md#user-content-reading-level-3)
 
@@ -68,12 +75,12 @@ Use Python 3.12 and fixed dependencies. Build the local Rust parser with scripts
 
 ### Validate before NumPy broadcasting
 
-metrics validates vector dimensions, matching shapes and finite values before subtraction. conformal_radius requires a residual vector. errstate and finite-output checks reject arithmetic overflow.
+`metrics` uses `_real_array` to reject complex values before conversion and `_validated_alpha` to require a finite real scalar between 0 and 1. It then validates vector dimensions, matching shapes and finite values before subtraction. `conformal_radius` requires a residual vector. `errstate` and finite-output checks reject arithmetic overflow.
 
 | Stage | Repair | Preserved behavior |
 |---|---|---|
-| metrics entry | Shape, nonempty and finite checks | Original valid formulas |
-| conformal_radius | One-dimensional residuals | Empty residuals return None |
+| `metrics` entry | Shape, nonempty and finite checks | Original valid formulas |
+| `conformal_radius` | One-dimensional residuals | Empty residuals return `None` |
 | Arithmetic | Catch overflow/invalid/divide | No in-place input mutation |
 
 [English project guide](levels/level4.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-4) · [Previous round at this level](round10.md#user-content-reading-level-4)
@@ -88,8 +95,31 @@ Input validation prevents ambiguous arrays from producing misleading scores. It
 
 | Evidence | Established scope | Not established |
 |---|---|---|
-| 184 tests and direct arithmetic | Consistency for valid supplied inputs | Real prediction performance |
-| ValueError boundaries | Invalid scoring inputs rejected | Absolute absence of defects |
+| 188 tests and prior direct arithmetic | Consistency for valid supplied inputs | Real prediction performance |
+| `ValueError` boundaries | Invalid scoring inputs rejected | Absolute absence of defects |
 | Unchanged stop record | No real-data training | Completed large experiment |
 
 [English project guide](levels/level5.md) · [한국어 같은 수준](../../11차/docs/차수설명.md#user-content-reading-level-5) · [Previous round at this level](round10.md#user-content-reading-level-5)
+
+
+## Cross-review repair and observed checks
+
+| Boundary | Previously observed | Current behavior |
+|---|---|---|
+| Complex actuals, predictions, radius or residuals | Float conversion discarded the imaginary part and could produce MAE 0 | Reject complex dtypes and complex values in object arrays before conversion |
+| Nonscalar, textual or complex alpha | Some arrays passed or raised a different exception | Require a finite real scalar strictly between 0 and 1 |
+| Unrepresentable integers and failed numeric conversions | `OverflowError` or `TypeError` | Report invalid input as **`ValueError`** |
+
+Valid real-input formulas, empty-residual `None`, zero radius and unchanged inputs are preserved. `_real_array` and `_validated_alpha` share the checks; other research and training functions are unchanged.
+
+| Observation | Scope | Result |
+|---|---|---|
+| Original implementation run · 2026-12-02 | Original 184 tests | Passed in 107.078 s |
+| Original independent run · 2026-11-27 | Original 184 tests | Passed in 18.063 s; not the December 2 rerun |
+| Prior controlled arithmetic | 175 inputs, 1,050 scalar comparisons | Maximum absolute difference 2.0209699869155884e-7; not predictive performance |
+| Cross-review regression · 2026-12-02 | Four new methods | Before repair: 10 failures, 18 errors; after repair: four passed |
+| Cross-review integration · 2026-12-02 | **188 tests** | **Passed** in 88.399 s |
+
+The integrated run used a private byte-identical copy of the public code and the existing current-round Rust executable after comparing its source and bytes. It was not a new Rust build. Synthetic fixture fits and local HTTP tests are distinct from real-data acquisition or training, which remain stopped.
+
+[Repair record and source fingerprints](../../11차/docs/성능경계_교차수리.json) · [Full cross-review diff](../../docs/changes/2026-12-02-round11-readable-boundaries-full.md)
~~~~~
