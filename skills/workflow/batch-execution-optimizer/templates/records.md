# 紀錄範本

重用既有等效紀錄。

```yaml
strategy: BALANCED
initial_batch_size: 10
suggested_max_batch_size: 30
max_attempts: 3
workers: inherit
budget: inherit
review_mode: inherit
report_interval: inherit
```

批次計畫：batch_id、baseline、READY IDs、共用 fixture、隔離方式、風險、驗收條件、證據位置。

時間 CSV：
```csv
batch_id,worker,phase,start_at,end_at,status
```

結果：run_id、case_id、acceptance_id、dimension、expected、actual、status、evidence_ref、review、blocker。

回報：觀察窗口、唯一新增判定、PASS、完整交付、補強、缺失、重工、牆鐘/工時、成本、下一批、限制。未知填 UNKNOWN。
