# Full configuration comparison

Baseline: `7be021a3d523060950cd9b43f110e281def0cd20`. This file itself is excluded.

~~~~~diff
diff --git a/.github/publication-queue.json b/.github/publication-queue.json
index d5f922f..cfb0cda 100644
--- a/.github/publication-queue.json
+++ b/.github/publication-queue.json
@@ -15,6 +15,13 @@
       "not_before": "2026-12-04T09:00:00+09:00",
       "payload_commit": "dc5575397037fb261d96ad99e5901955e72f9457",
       "payload_sha256": "f72aa4bb036273a31bc223a09aae075f091888b9324786276ea459b67afd4b77"
+    },
+    {
+      "id": "balance16-comprehensive",
+      "date": "2026-12-07",
+      "not_before": "2026-12-07T09:00:00+09:00",
+      "payload_commit": "2f89837cba5e61654de1f0a3f3b7d3f86fc27dc6",
+      "payload_sha256": "0de0be93023e3fc2ce24421f6cd22d18c45b432319938a25bc86397e1105e6b3"
     }
   ]
 }
\ No newline at end of file
diff --git a/docs/queued-balance16.md b/docs/queued-balance16.md
new file mode 100644
index 0000000..fd959a2
--- /dev/null
+++ b/docs/queued-balance16.md
@@ -0,0 +1,9 @@
+# 누락 개발 이력 예약 / Verified research and development queue
+
+| Project | Scope | Review branch |
+|---|---|---|
+| Balance Compass 16차 · 단일 종합 연구 / Balance Compass round 16 comprehensive study | Completed 514-fit study with 42 forecast contexts and 5,670 reported rows; source-only release. Unpublished manuscripts, full results, raw data and models remain private. No new research run. | [Source](https://github.com/PUVKID/Balance-Compass-Project/tree/40df226ecfd22542511160a1cceca22f9bb45107) |
+
+**Balance Compass round 16: 2026-12-07 09:00 KST. Retry 10:00 KST.** Existing allocations remain unchanged. Source preimages and payload hashes must match. Queue registration is not completed scheduled main publication. Original research and running apps remain untouched. No contribution-color guarantee.
+
+[설정 전체 비교 / Full configuration diff](queued-balance16-full.md)
~~~~~
