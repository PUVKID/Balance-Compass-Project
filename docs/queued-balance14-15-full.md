# Full configuration comparison

Baseline: `0a382cd5fbe6304b490e7a7419929a4718a6df84`. This file itself is excluded.

~~~~~diff
diff --git a/.github/publication-queue.json b/.github/publication-queue.json
index a7ceccf..d5f922f 100644
--- a/.github/publication-queue.json
+++ b/.github/publication-queue.json
@@ -1,13 +1,20 @@
-{
-  "schema_version": 1,
-  "repository": "PUVKID/Balance-Compass-Project",
-  "entries": [
-    {
-      "id": "balance13-readable-commands",
-      "date": "2026-12-03",
-      "not_before": "2026-12-03T09:00:00+09:00",
-      "payload_commit": "b685dce53778ea0ed92166620f38ebec287206a3",
-      "payload_sha256": "475c7119120cb5ff4668c9ef2897601d34da4ead34c2419db4f15a25e07dce31"
-    }
-  ]
+{
+  "schema_version": 1,
+  "repository": "PUVKID/Balance-Compass-Project",
+  "entries": [
+    {
+      "id": "balance13-readable-commands",
+      "date": "2026-12-03",
+      "not_before": "2026-12-03T09:00:00+09:00",
+      "payload_commit": "b685dce53778ea0ed92166620f38ebec287206a3",
+      "payload_sha256": "475c7119120cb5ff4668c9ef2897601d34da4ead34c2419db4f15a25e07dce31"
+    },
+    {
+      "id": "balance14-15-research",
+      "date": "2026-12-04",
+      "not_before": "2026-12-04T09:00:00+09:00",
+      "payload_commit": "dc5575397037fb261d96ad99e5901955e72f9457",
+      "payload_sha256": "f72aa4bb036273a31bc223a09aae075f091888b9324786276ea459b67afd4b77"
+    }
+  ]
 }
\ No newline at end of file
diff --git a/docs/queued-balance14-15.md b/docs/queued-balance14-15.md
new file mode 100644
index 0000000..4c023ab
--- /dev/null
+++ b/docs/queued-balance14-15.md
@@ -0,0 +1,15 @@
+# Balance Compass 14·15차 예약 / Research publication queue
+
+| 항목 / Item | 내용 / Detail |
+|---|---|
+| 배정 / Allocation | 2026-12-04 · slot 1 |
+| 일정 / Schedule | 한국 시간 09:00, 실패 시 10:00 / KST 09:00; retry 10:00 |
+| 연구 / Research | 14차 임대료 저장 결과 검산, 15차 49산업 금융 배분 / Rental audit and cost-aware industry allocation |
+| 검증 / Evidence | 저장 결과 산술 대조와 소스 검토 / Saved-result arithmetic audit and source review |
+| 한계 / Limits | 14차 원 감독 실패 보존; 15차 H2 미지지, H3·H4 고정 경로 조건부 / Original supervisor failure retained; H2 unsupported, H3/H4 conditional |
+| 논문 / Manuscripts | 작성은 완료하였으나 아직 게재 예정에 있습니다 / Completed and awaiting publication; unpublished manuscripts withheld |
+
+[한국어](https://github.com/PUVKID/Balance-Compass-Project/blob/review/14-15-research-publication/README.md) · [English](https://github.com/PUVKID/Balance-Compass-Project/blob/review/14-15-research-publication/en/README.md) · [설정 전체 비교 / Configuration diff](queued-balance14-15-full.md)
+
+원문 해시가 같은 경우에만 게시합니다. 예약 등록과 실제 예정일 main 게시는 다릅니다. 가장 진한 기여 색상은 보장하지 않습니다.
+Publication requires matching preimages. Queue registration is distinct from scheduled main publication; contribution color is not guaranteed.
~~~~~
