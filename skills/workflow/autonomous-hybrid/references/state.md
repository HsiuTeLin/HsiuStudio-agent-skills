# 狀態契約 v1
所有模式共用下列檔案，UTF-8；JSON/YAML 必須可解析。

- TASK_CONFIG.yaml：schema_version、task_id、goal、acceptance、baseline、mode、permissions、budget、report_interval、approval_gates。
- CURRENT_STATE.md：目前輪次、狀態、控制者、能力限制、最近快照。
- TASK_QUEUE.json：陣列，每項 id、objective、dependencies、status、acceptance、evidence_ids、attempts。
- CHECKPOINT.md：基準、已完成與未完成 ID、證據、阻礙、預算、下一步、恢復指令。
- REVIEW_LOG.md：逐輪追加 reviewer_id、review_type、證據、判定、缺失及補強。
- DECISION_LOG.md：追加授權、規格裁定及模式切換。
- BLOCKERS.md：原因、影響、解除條件、可並行工作。
- EVIDENCE_INDEX.json：陣列，每項 id、baseline、scenario、expected、actual、reproduce、path、limitations。
- NEXT_PROMPT.md：下一輪可獨立執行的完整指令。

先寫暫存再替換快照（平台支援時），保留上一份有效版本。不得將未完成操作標完成。
