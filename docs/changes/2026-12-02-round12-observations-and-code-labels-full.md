# 12차 문서 보완 전체 비교

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>


**Baseline**: `29cf4e08dd880e2e21dc9ecb70e131d5e3aa6fcd`. 코드·인용 보호 문서·기존 원문 diff는 변경하지 않으며 이 비교 파일 자체는 제외합니다.

~~~~~diff
diff --git "a/12\354\260\250/README.md" "b/12\354\260\250/README.md"
index 8d3ba35..b77e814 100644
--- "a/12\354\260\250/README.md"
+++ "b/12\354\260\250/README.md"
@@ -14,3 +14,5 @@
 실제 취득·학습은 중지 상태다. 단지 ID 미상 31행, 독립 위치 정답, 계약 당시 시설·인구·임대차 공개 판본은 여전히 미입증이다. 실제 예측 성능과 가설 지지는 측정하지 않았다. 4,845,086행 전수 감사는 8차 기록이며 이번에 다시 실행하지 않았다. 이번 검사는 모든 미지 오류의 부재나 논문 완성을 보장하지 않는다.
 
 원천 수치의 float 범위 초과도 거부한다. 정상 수치 보존과 범위 초과 거부 2개 검사를 추가했다. [상세 근거](docs/12차_설계구조검증.md)에서 세 수정 경계와 재검증 기록을 확인할 수 있다.
+
+[H5 절댓값 가설표](docs/12차_설계구조검증.md#user-content-h5-readable)
diff --git "a/12\354\260\250/docs/12\354\260\250_\354\204\244\352\263\204\352\265\254\354\241\260\352\262\200\354\246\235.md" "b/12\354\260\250/docs/12\354\260\250_\354\204\244\352\263\204\352\265\254\354\241\260\352\262\200\354\246\235.md"
index 36daea8..555c437 100644
--- "a/12\354\260\250/docs/12\354\260\250_\354\204\244\352\263\204\352\265\254\354\241\260\352\262\200\354\246\235.md"
+++ "b/12\354\260\250/docs/12\354\260\250_\354\204\244\352\263\204\352\265\254\354\241\260\352\262\200\354\246\235.md"
@@ -48,7 +48,7 @@
 
 ## 원천 숫자의 실수 범위 검사
 
-`national_sources.number`는 Decimal 값이 유한한지만 검사했다. 숫자 `9`가 400개인 문자열은 Decimal에서는 유한하지만 float로 바꾸면 무한대가 되어 반환됐다. 변환한 float에도 `math.isfinite`를 적용해 범위 초과를 ValueError로 거부한다. 정상 쉼표 수치, 정수, 빈 값과 유한한 큰 실수의 기존 동작을 유지한다. 새 2개 검사 중 범위 초과 1개가 수정 전에 실패했고 수정 후에는 모두 통과했다. 이는 자료의 실제 타당성을 인증하는 검사가 아니다.
+`national_sources.number`는 Decimal 값이 유한한지만 검사했다. 숫자 `9`가 400개인 문자열은 Decimal에서는 유한하지만 float로 바꾸면 무한대가 되어 반환됐다. 변환한 float에도 `math.isfinite`를 적용해 범위 초과를 `ValueError`로 거부한다. 정상 쉼표 수치, 정수, 빈 값과 유한한 큰 실수의 기존 동작을 유지한다. 새 2개 검사 중 범위 초과 1개가 수정 전에 실패했고 수정 후에는 모두 통과했다. 이는 자료의 실제 타당성을 인증하는 검사가 아니다.
 
 ## 실제 검사 관측
 
@@ -60,10 +60,35 @@
 | 전체 회귀 | 최신 11차 188개 | **200개, 20.785초, 종료 0** |
 | Rust 파서 | 새 차수에는 바이너리 없음 | 프로젝트 빌드 스크립트로 현재 원본 빌드 |
 
-첫 200개 전체 실행은 그래프 생성 검사 도중 Windows native 종료 코드 -1073741819로 중단됐다. 같은 코드에 진단 출력 옵션만 추가한 재실행은 위와 같이 통과했다. 최초 실패 로그를 보존했으며 원인을 특정하거나 해결했다고 주장하지 않는다. 독립 검토에서 별도 전체 실행을 확인한다.
+첫 200개 전체 실행은 그래프 생성 검사 도중 Windows native 종료 코드 -1073741819로 중단됐다. 같은 코드에 진단 출력 옵션만 추가한 재실행은 위와 같이 통과했다. 최초 실패 로그를 보존했으며 원인을 특정하거나 해결했다고 주장하지 않는다. 원게시 독립 검토자는 별도 전체 실행에서 200개 통과·20.511초·종료 0을 관측했다.
 
 실제 자료 학습은 호출하지 않았다. 모델을 쓰는 기존 기술 검사는 합성 입력이고, 변경 감지 검사는 임시 코드·가짜 runner/writer를 사용한다. [전체 비교](전체차이.diff)에는 주석·공백·개행을 포함한 실제 변경을 보존한다. [가설·수식·인용](논문_가설과_수식.md)은 기존 연구 명세다.
 
 ## 남은 연구 한계
 
 실제 취득·학습은 중지 상태다. 단지 ID 미상 31행, 독립 위치 정답, 계약 당시 시설·인구·임대차 공개 판본은 여전히 미입증이다. 실제 예측 성능과 가설 지지는 측정하지 않았다. 4,845,086행 전수 감사는 8차 기록이며 이번에 다시 실행하지 않았다. 이번 검사는 모든 미지 오류의 부재나 논문 완성을 보장하지 않는다.
+
+
+## 수행 주체별 검사 기록
+
+| 날짜 | 수행 주체·범위 | 관측 |
+|---|---|---|
+| 2026-12-02 | 원게시 구현자, 전체 제어 검사 | **200개 통과**, 20.785초, 종료 0 |
+| 2026-12-02 | 원게시 독립 검토자, 별도 전체 제어 검사 | **200개 통과**, 20.511초, 종료 0 |
+| 2026-12-02 | 구현자의 최초 실행, 그래프 생성 경로 | Windows native `-1073741819` (`0xC0000005`); 전체 검사 완료 전 종료 |
+
+진단 옵션을 추가한 재실행과 독립 실행에서는 위 native 종료가 재현되지 않았다. **원인은 미해결이며, native 종료 오류를 수리했다고 주장하지 않는다.** 이후 Markdown의 표기·관측 기록 보완은 같은 코드의 기존 관측을 재사용하며, 전체 검사를 새로 실행한 것으로 표시하지 않는다.
+
+
+<a id="h5-readable"></a>
+
+## H5 절댓값 비교
+
+절댓값 기호가 한 수식 안에서 보이도록 표를 정리했다. 수식과 단위는 [원래 가설 명세](논문_가설과_수식.md)와 같다.
+
+<table>
+<thead><tr><th>가설</th><th>효과량</th><th>단위·해석</th></tr></thead>
+<tbody><tr><td>H5</td><td>θ₅=mean_i∈서울(|yᵢ−ŷᵢˢ,held|−|yᵢ−ŷᵢˢ,seen|)&gt;0</td><td>원. 같은 서울 테스트 계약에 대한 지역 제외·일반 실행의 선택 파이프라인 오차 차이</td></tr></tbody>
+</table>
+
+서울을 학습·검증·보정에서 제외하면 선택 모델은 달라질 수 있다. 같은 모델을 고정한 인과효과가 아닌 파이프라인 이동 진단이며, 두 실행이 없으면 H5는 미산출이다.
diff --git "a/12\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md" "b/12\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
index a1d2b31..0f05ecf 100644
--- "a/12\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
+++ "b/12\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
@@ -1,12 +1,13 @@
 # LEVEL 3 - Practitioner
 
-Python 3.12와 고정 의존성을 사용한다. scripts/build_rust.ps1로 파서를 빌드한 뒤 python -B -X utf8 -m unittest discover -s tests -v를 실행해 전체 200개를 확인했다. 손상 원문은 고치지 말고 원천을 확인한다.
+Python 3.12와 고정 의존성을 사용한다. `scripts/build_rust.ps1`로 파서를 빌드한 뒤 `python -B -X utf8 -m unittest discover -s tests -v`를 실행해 전체 200개를 확인했다. 손상 원문은 고치지 말고 원천을 확인한다.
 
 | 검사 | 위치 | 관측 |
 |---|---|---|
-| 원본 입력 6개 | test_raw_input_boundaries_v12.py | 정상 UTF-8·CP949와 ID 보존 |
-| 코드 동결 4개 | test_execution_code_guard_v12.py | 가짜 실행 중 변경을 완료로 처리하지 않음 |
-| 전체 회귀 | unittest discover | 200개 통과; 실제 학습 중지 |
+| 원본 입력 6개 | `test_raw_input_boundaries_v12.py` | 정상 UTF-8·CP949와 ID 보존 |
+| 코드 동결 4개 | `test_execution_code_guard_v12.py` | 가짜 실행 중 변경을 완료로 처리하지 않음 |
+| 원천 수치 2개 | `test_source_numeric_limits_v12.py` | float 범위 초과 거부·정상 값 보존 |
+| 전체 회귀 | `unittest discover` | 200개 통과; 실제 학습 중지 |
 
 [상세](../차수설명.md#user-content-reading-level-3) · [공통 계약](../12차_설계구조검증.md)
 
diff --git "a/12\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md" "b/12\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
index 0b97566..e61094b 100644
--- "a/12\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
+++ "b/12\354\260\250/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
@@ -1,13 +1,13 @@
 # LEVEL 4 - Advanced
 
-read_manifest는 input_contracts.strict_csv를 재사용한다. runtime.research_code_snapshot을 직접 엔진과 실행기에서 공유해 한쪽 경로만 검사하는 구조를 없앴다.
+`read_manifest`는 `input_contracts.strict_csv`를 재사용한다. `runtime.research_code_snapshot`을 직접 엔진과 실행기에서 공유해 한쪽 경로만 검사하는 구조를 없앴다.
 
 | 모듈 | 수정 책임 | 실패 시 동작 |
 |---|---|---|
-| engine | 동일 바이트 CSV·시간대 검사, 저장 전 코드 대조 | ValueError와 임시 결과 정리 |
+| engine | 동일 바이트 CSV·시간대 검사, 저장 전 코드 대조 | `ValueError`와 임시 결과 정리 |
 | runtime | 상대 파일 경로별 SHA-256 목록 | 추가·삭제·변경 감지 |
 | experiment_runner | 단계별 코드 목록 대조 | failed 상태; 기존 중단 소유권 보존 |
 
 [상세](../차수설명.md#user-content-reading-level-4) · [공통 계약](../12차_설계구조검증.md)
 
-national_sources.number는 float 변환 후 math.isfinite로 검사하며 기존 정수 경로를 보존한다.
+`national_sources.number`는 float 변환 후 `math.isfinite`로 검사하며 기존 정수 경로를 보존한다.
diff --git "a/12\354\260\250/docs/\354\260\250\354\210\230\353\271\204\352\265\220.md" "b/12\354\260\250/docs/\354\260\250\354\210\230\353\271\204\352\265\220.md"
index b420f5e..7086238 100644
--- "a/12\354\260\250/docs/\354\260\250\354\210\230\353\271\204\352\265\220.md"
+++ "b/12\354\260\250/docs/\354\260\250\354\210\230\353\271\204\352\265\220.md"
@@ -7,7 +7,7 @@
 | 연구 코드 | 소스·Rust 실행파일 해시 목록 | 직접 엔진과 실행기의 단계별 변경 감지 |
 | 전체 회귀 | 188개에서 200개 | 실제 학습 없는 제어 검사 |
 
-추가: 원본 경계 6개·코드 동결 4개 검사와 12차 상세 근거. 수정: engine.read_manifest/run, runtime의 공통 스냅숏 함수, 실행기 단계별 검사, 현재 차수 문서·5수준 안내·web 차수 표기. 삭제: 없음. 이전 11차 복소수·alpha 수리도 보존한다.
+추가: 원본 경계 6개·코드 동결 4개 검사와 12차 상세 근거. 수정: `engine.read_manifest` / `engine.run`, runtime의 공통 스냅숏 함수, 실행기 단계별 검사, 현재 차수 문서·5수준 안내·web 차수 표기. 삭제: 없음. 이전 11차 복소수·alpha 수리도 보존한다.
 
 [전체 차이](전체차이.diff) · [설계·구조 근거](12차_설계구조검증.md)
 
diff --git "a/12\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md" "b/12\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md"
index 188ed30..ac64dce 100644
--- "a/12\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md"
+++ "b/12\354\260\250/docs/\354\260\250\354\210\230\354\204\244\353\252\205.md"
@@ -46,13 +46,14 @@
 
 ### 원문 오류와 실행 실패를 구분하기
 
-Python 3.12와 고정 의존성을 사용한다. scripts/build_rust.ps1로 파서를 빌드한 뒤 python -B -X utf8 -m unittest discover -s tests -v를 실행해 전체 200개를 확인했다. 손상 원문은 고치지 말고 원천을 확인한다.
+Python 3.12와 고정 의존성을 사용한다. `scripts/build_rust.ps1`로 파서를 빌드한 뒤 `python -B -X utf8 -m unittest discover -s tests -v`를 실행해 전체 200개를 확인했다. 손상 원문은 고치지 말고 원천을 확인한다.
 
 | 검사 | 위치 | 관측 |
 |---|---|---|
-| 원본 입력 6개 | test_raw_input_boundaries_v12.py | 정상 UTF-8·CP949와 ID 보존 |
-| 코드 동결 4개 | test_execution_code_guard_v12.py | 가짜 실행 중 변경을 완료로 처리하지 않음 |
-| 전체 회귀 | unittest discover | 200개 통과; 실제 학습 중지 |
+| 원본 입력 6개 | `test_raw_input_boundaries_v12.py` | 정상 UTF-8·CP949와 ID 보존 |
+| 코드 동결 4개 | `test_execution_code_guard_v12.py` | 가짜 실행 중 변경을 완료로 처리하지 않음 |
+| 원천 수치 2개 | `test_source_numeric_limits_v12.py` | float 범위 초과 거부·정상 값 보존 |
+| 전체 회귀 | `unittest discover` | 200개 통과; 실제 학습 중지 |
 
 [공통 계약·한계](12차_설계구조검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨3.md) · [English](../../en/docs/round12.md#user-content-reading-level-3) · [이전 11차](../../11차/docs/차수설명.md#user-content-reading-level-3)
 
@@ -65,18 +66,18 @@ Python 3.12와 고정 의존성을 사용한다. scripts/build_rust.ps1로 파
 
 ### 검사 계약을 공통 함수로 연결하기
 
-read_manifest는 input_contracts.strict_csv를 재사용한다. runtime.research_code_snapshot을 직접 엔진과 실행기에서 공유해 한쪽 경로만 검사하는 구조를 없앴다.
+`read_manifest`는 `input_contracts.strict_csv`를 재사용한다. `runtime.research_code_snapshot`을 직접 엔진과 실행기에서 공유해 한쪽 경로만 검사하는 구조를 없앴다.
 
 | 모듈 | 수정 책임 | 실패 시 동작 |
 |---|---|---|
-| engine | 동일 바이트 CSV·시간대 검사, 저장 전 코드 대조 | ValueError와 임시 결과 정리 |
+| engine | 동일 바이트 CSV·시간대 검사, 저장 전 코드 대조 | `ValueError`와 임시 결과 정리 |
 | runtime | 상대 파일 경로별 SHA-256 목록 | 추가·삭제·변경 감지 |
 | experiment_runner | 단계별 코드 목록 대조 | failed 상태; 기존 중단 소유권 보존 |
 
 [공통 계약·한계](12차_설계구조검증.md) · [프로젝트 같은 수준](../../docs/읽기안내/레벨4.md) · [English](../../en/docs/round12.md#user-content-reading-level-4) · [이전 11차](../../11차/docs/차수설명.md#user-content-reading-level-4)
 
 
-national_sources.number는 float 변환 후 math.isfinite로 검사하며 기존 정수 경로를 보존한다.
+`national_sources.number`는 float 변환 후 `math.isfinite`로 검사하며 기존 정수 경로를 보존한다.
 
 <a id="reading-level-5"></a>
 
diff --git "a/12\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md" "b/12\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md"
index be31ac1..d0a11aa 100644
--- "a/12\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md"
+++ "b/12\354\260\250/\354\202\254\354\232\251\354\225\210\353\202\264.md"
@@ -1,6 +1,6 @@
 # 새 연구 12차 사용 안내
 
-Python 3.12와 고정 의존성을 사용한다. scripts/build_rust.ps1로 현재 파서를 빌드하고 python -B -X utf8 -m unittest discover -s tests -v로 200개 검사를 실행한다. 원본 CSV의 구조 오류는 자동 정정하지 않는다. 취득 시각에는 시간대가 필요하다. 코드 변경으로 failed 상태가 되면 당시 파일과 기록을 보존하고 새 실행을 준비한다. 실제 학습은 재개하지 않는다.
+Python 3.12와 고정 의존성을 사용한다. `scripts/build_rust.ps1`로 현재 파서를 빌드하고 `python -B -X utf8 -m unittest discover -s tests -v`로 200개 검사를 실행한다. 원본 CSV의 구조 오류는 자동 정정하지 않는다. 취득 시각에는 시간대가 필요하다. 코드 변경으로 failed 상태가 되면 당시 파일과 기록을 보존하고 새 실행을 준비한다. 실제 학습은 재개하지 않는다.
 
 [실패 조건과 근거](docs/12차_설계구조검증.md) · [가설·수식](docs/논문_가설과_수식.md)
 
diff --git a/docs/changes/2026-12-02-round12-observations-and-code-labels.md b/docs/changes/2026-12-02-round12-observations-and-code-labels.md
new file mode 100644
index 0000000..1da3a04
--- /dev/null
+++ b/docs/changes/2026-12-02-round12-observations-and-code-labels.md
@@ -0,0 +1,15 @@
+# 12차 실행 안내와 검사 관측 정리
+
+| 범위 | 변경 |
+|---|---|
+| 명령·심볼 | 실제 명령·테스트 파일·입력 검사 함수의 코드 표기 정리 |
+| LEVEL 3 | 원본6개·코드동결4개에 원천수치2개를 표에도 표시 |
+| 관측 기록 | 구현자200개20.785초와 원게시 독립200개20.511초를 구분 |
+| 최초 실패 | Windows native 종료와 원인 미해결 상태 보존 |
+| 전체 안내 | 최신12차 구간을 같은 수준의 차수 설명과 맞춤 |
+| H5 표시 | 절댓값 기호가 열 구분자로 해석되지 않는 별도 한·영 읽기표 추가; 보호 원문 수식은 그대로 보존 |
+| 보존 | 연구코드·검사·입력·9개 보호 인용 문서·과거 차수·실제 학습 중지 |
+
+이번 변경은 **문서 보완**입니다. 전체200개를 새로 실행한 것으로 표시하지 않습니다. 기존 검사는 실제 합성·제어 기술 검사이며 실제 예측 성능은 미측정입니다.
+
+[12차 공통 근거](../../12차/docs/12차_설계구조검증.md) · [전체 비교](2026-12-02-round12-observations-and-code-labels-full.md)
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
index 2db4393..537d98a 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2503.md"
@@ -145,13 +145,14 @@ Python 3.12와 고정 의존성에서 `scripts/build_rust.ps1`로 로컬 Rust 
 
 ## 최신 12차
 
-Python 3.12와 고정 의존성을 사용한다. scripts/build_rust.ps1로 파서를 빌드한 뒤 python -B -X utf8 -m unittest discover -s tests -v를 실행해 전체 200개를 확인했다. 손상 원문은 고치지 말고 원천을 확인한다.
+Python 3.12와 고정 의존성을 사용한다. `scripts/build_rust.ps1`로 파서를 빌드한 뒤 `python -B -X utf8 -m unittest discover -s tests -v`를 실행해 전체 200개를 확인했다. 손상 원문은 고치지 말고 원천을 확인한다.
 
 | 검사 | 위치 | 관측 |
 |---|---|---|
-| 원본 입력 6개 | test_raw_input_boundaries_v12.py | 정상 UTF-8·CP949와 ID 보존 |
-| 코드 동결 4개 | test_execution_code_guard_v12.py | 가짜 실행 중 변경을 완료로 처리하지 않음 |
-| 전체 회귀 | unittest discover | 200개 통과; 실제 학습 중지 |
+| 원본 입력 6개 | `test_raw_input_boundaries_v12.py` | 정상 UTF-8·CP949와 ID 보존 |
+| 코드 동결 4개 | `test_execution_code_guard_v12.py` | 가짜 실행 중 변경을 완료로 처리하지 않음 |
+| 원천 수치 2개 | `test_source_numeric_limits_v12.py` | float 범위 초과 거부·정상 값 보존 |
+| 전체 회귀 | `unittest discover` | 200개 통과; 실제 학습 중지 |
 
 [12차 같은 수준](../../12차/docs/차수설명.md#user-content-reading-level-3) · [공통 계약](../../12차/docs/12차_설계구조검증.md) · [English](../../en/docs/round12.md#user-content-reading-level-3)
 
diff --git "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md" "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
index 30a9fd8..5bf65e9 100644
--- "a/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
+++ "b/docs/\354\235\275\352\270\260\354\225\210\353\202\264/\353\240\210\353\262\2504.md"
@@ -144,14 +144,14 @@ combine_results는 두 summary를 분석 디렉터리 생성 전에 대조하고
 
 ## 최신 12차
 
-read_manifest는 input_contracts.strict_csv를 재사용한다. runtime.research_code_snapshot을 직접 엔진과 실행기에서 공유해 한쪽 경로만 검사하는 구조를 없앴다.
+`read_manifest`는 `input_contracts.strict_csv`를 재사용한다. `runtime.research_code_snapshot`을 직접 엔진과 실행기에서 공유해 한쪽 경로만 검사하는 구조를 없앴다.
 
 | 모듈 | 수정 책임 | 실패 시 동작 |
 |---|---|---|
-| engine | 동일 바이트 CSV·시간대 검사, 저장 전 코드 대조 | ValueError와 임시 결과 정리 |
+| engine | 동일 바이트 CSV·시간대 검사, 저장 전 코드 대조 | `ValueError`와 임시 결과 정리 |
 | runtime | 상대 파일 경로별 SHA-256 목록 | 추가·삭제·변경 감지 |
 | experiment_runner | 단계별 코드 목록 대조 | failed 상태; 기존 중단 소유권 보존 |
 
 [12차 같은 수준](../../12차/docs/차수설명.md#user-content-reading-level-4) · [공통 계약](../../12차/docs/12차_설계구조검증.md) · [English](../../en/docs/round12.md#user-content-reading-level-4)
 
-national_sources.number는 float 변환 후 math.isfinite로 검사하며 기존 정수 경로를 보존한다.
+`national_sources.number`는 float 변환 후 `math.isfinite`로 검사하며 기존 정수 경로를 보존한다.
diff --git a/en/docs/levels/level3.md b/en/docs/levels/level3.md
index 4262b26..9463671 100644
--- a/en/docs/levels/level3.md
+++ b/en/docs/levels/level3.md
@@ -116,13 +116,14 @@ Use Python 3.12 and fixed dependencies. Build the local Rust parser with `script
 
 ## Latest Round 12
 
-Use Python 3.12 and fixed dependencies. Build the parser with scripts/build_rust.ps1, then run python -B -X utf8 -m unittest discover -s tests -v. All 200 tests passed. Real-data training remains stopped.
+Use Python 3.12 and fixed dependencies. Build the parser with `scripts/build_rust.ps1`, then run `python -B -X utf8 -m unittest discover -s tests -v`. All 200 tests passed. Real-data training remains stopped.
 
 | Check | Location | Observation |
 |---|---|---|
-| Six raw-input methods | test_raw_input_boundaries_v12.py | UTF-8/CP949, IDs and bytes preserved |
-| Four code-guard methods | test_execution_code_guard_v12.py | Controlled mutations cannot complete |
-| Full suite | unittest discover | 200 passed; no real training |
+| Six raw-input methods | `test_raw_input_boundaries_v12.py` | UTF-8/CP949, IDs and bytes preserved |
+| Four code-guard methods | `test_execution_code_guard_v12.py` | Controlled mutations cannot complete |
+| Two source-number methods | `test_source_numeric_limits_v12.py` | Reject float overflow; preserve valid values |
+| Full suite | `unittest discover` | 200 passed; no real training |
 
 [Round 12 at this level](../round12.md#user-content-reading-level-3) · [한국어 같은 수준](../../../12차/docs/차수설명.md#user-content-reading-level-3) · [Round 12 source](../../../12차/)
 
diff --git a/en/docs/levels/level4.md b/en/docs/levels/level4.md
index ff88f43..0718088 100644
--- a/en/docs/levels/level4.md
+++ b/en/docs/levels/level4.md
@@ -115,14 +115,14 @@ station_features resets the internal row index and restores the original index a
 
 ## Latest Round 12
 
-read_manifest reuses input_contracts.strict_csv. The engine and runner share runtime.research_code_snapshot, avoiding a guard that only checks engine.py while other research modules change.
+`read_manifest` reuses `input_contracts.strict_csv`. The engine and runner share `runtime.research_code_snapshot`, avoiding a guard that only checks engine.py while other research modules change.
 
 | Module | Responsibility | Failure behavior |
 |---|---|---|
-| engine | Raw-byte validation and pre-publication code check | ValueError; staged output cleaned |
+| engine | Raw-byte validation and pre-publication code check | `ValueError`; staged output cleaned |
 | runtime | Relative-path SHA-256 inventory | Detect additions, deletions and modifications |
 | experiment_runner | Checks after each execution stage | Failed state; stop ownership preserved |
 
 [Round 12 at this level](../round12.md#user-content-reading-level-4) · [한국어 같은 수준](../../../12차/docs/차수설명.md#user-content-reading-level-4) · [Round 12 source](../../../12차/)
 
-national_sources.number checks math.isfinite after float conversion and preserves its integer path.
+`national_sources.number` checks `math.isfinite` after float conversion and preserves its integer path.
diff --git a/en/docs/round12.md b/en/docs/round12.md
index 05cfdc2..d4f822f 100644
--- a/en/docs/round12.md
+++ b/en/docs/round12.md
@@ -60,13 +60,14 @@ Source-number validation checks both Decimal finiteness and the converted float.
 
 ### Separate input errors from execution failures
 
-Use Python 3.12 and fixed dependencies. Build the parser with scripts/build_rust.ps1, then run python -B -X utf8 -m unittest discover -s tests -v. All 200 tests passed. Real-data training remains stopped.
+Use Python 3.12 and fixed dependencies. Build the parser with `scripts/build_rust.ps1`, then run `python -B -X utf8 -m unittest discover -s tests -v`. All 200 tests passed. Real-data training remains stopped.
 
 | Check | Location | Observation |
 |---|---|---|
-| Six raw-input methods | test_raw_input_boundaries_v12.py | UTF-8/CP949, IDs and bytes preserved |
-| Four code-guard methods | test_execution_code_guard_v12.py | Controlled mutations cannot complete |
-| Full suite | unittest discover | 200 passed; no real training |
+| Six raw-input methods | `test_raw_input_boundaries_v12.py` | UTF-8/CP949, IDs and bytes preserved |
+| Four code-guard methods | `test_execution_code_guard_v12.py` | Controlled mutations cannot complete |
+| Two source-number methods | `test_source_numeric_limits_v12.py` | Reject float overflow; preserve valid values |
+| Full suite | `unittest discover` | 200 passed; no real training |
 
 [English project guide](levels/level3.md) · [한국어 같은 수준](../../12차/docs/차수설명.md#user-content-reading-level-3) · [Previous round at this level](round11.md#user-content-reading-level-3)
 
@@ -79,18 +80,18 @@ Two source-number regressions cover overflow rejection and valid formatted, inte
 
 ### Share validation across execution paths
 
-read_manifest reuses input_contracts.strict_csv. The engine and runner share runtime.research_code_snapshot, avoiding a guard that only checks engine.py while other research modules change.
+`read_manifest` reuses `input_contracts.strict_csv`. The engine and runner share `runtime.research_code_snapshot`, avoiding a guard that only checks engine.py while other research modules change.
 
 | Module | Responsibility | Failure behavior |
 |---|---|---|
-| engine | Raw-byte validation and pre-publication code check | ValueError; staged output cleaned |
+| engine | Raw-byte validation and pre-publication code check | `ValueError`; staged output cleaned |
 | runtime | Relative-path SHA-256 inventory | Detect additions, deletions and modifications |
 | experiment_runner | Checks after each execution stage | Failed state; stop ownership preserved |
 
 [English project guide](levels/level4.md) · [한국어 같은 수준](../../12차/docs/차수설명.md#user-content-reading-level-4) · [Previous round at this level](round11.md#user-content-reading-level-4)
 
 
-national_sources.number checks math.isfinite after float conversion and preserves its integer path.
+`national_sources.number` checks `math.isfinite` after float conversion and preserves its integer path.
 
 <a id="reading-level-5"></a>
 
@@ -111,3 +112,28 @@ Strict parsing and code-file consistency do not establish empirical validity. Th
 A finite Decimal can overflow the float range. Rejecting that boundary does not establish statistical validity or source truth.
 
 The first 200-test run terminated during plotting with Windows native code -1073741819. The unchanged-code rerun with diagnostic faulthandler passed; the cause is not established and no native-crash repair is claimed. Original logs are retained privately for independent review.
+
+
+## Observed verification runs
+
+| Date | Observer and scope | Result |
+|---|---|---|
+| 2026-12-02 | Original implementation, full controlled suite | **200 passed**, 20.785 seconds, exit 0 |
+| 2026-12-02 | Original independent verifier, separate full controlled suite | **200 passed**, 20.511 seconds, exit 0 |
+| 2026-12-02 | First implementation attempt, plotting path | Windows native exit `-1073741819` (`0xC0000005`); incomplete run |
+
+The successful diagnostic rerun and independent run did not reproduce that native exit. **Its cause remains unresolved; no native-crash fix is claimed.** These are technical checks using controlled or synthetic inputs, not real-data acquisition, training or measured predictive performance. The later Markdown-only formatting repair reuses these observations; it is not another full-suite execution.
+
+
+<a id="h5-readable"></a>
+
+## H5 absolute-error comparison
+
+The absolute-value bars are displayed inside one formula cell. The formula is unchanged from the [original hypothesis specification](../../12차/docs/논문_가설과_수식.md).
+
+<table>
+<thead><tr><th>Hypothesis</th><th>Effect size</th><th>Unit and meaning</th></tr></thead>
+<tbody><tr><td>H5</td><td>θ₅=mean_i∈서울(|yᵢ−ŷᵢˢ,held|−|yᵢ−ŷᵢˢ,seen|)&gt;0</td><td>KRW. Mean paired difference in the selected pipelines’ absolute errors on the same Seoul test contracts: held-out region minus ordinary run.</td></tr></tbody>
+</table>
+
+The selected models can differ after excluding Seoul from training, selection and calibration. This is a pipeline-shift diagnostic, not a causal effect of holding the model fixed. Without both runs, H5 remains unmeasured.
~~~~~
