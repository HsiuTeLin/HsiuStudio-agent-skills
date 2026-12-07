---
name: autonomous-independent-review
description: "每批由不同 Agent 或具有獨立執行紀錄的任務審查。使用者要求獨立 QA、重要驗收或可追溯中立複核時使用；不能用自審替代。"
---
# 獨立審查自主循環

啟動時閱讀 [核心規範](references/core.md) 與 [狀態格式](references/state.md)。

## 模式規則
每批必須由具可區分執行紀錄的 Reviewer 直接檢查證據。Reviewer 不得只讀 Executor 摘要。未通過則補強再審。無獨立代理能力時標記 BLOCKED_REVIEW，繼續不相依工作；不得以自審代替，除非使用者明確變更要求。

## 執行
依核心規範反覆 PLAN → EXECUTE → REVIEW → REPAIR → CHECKPOINT → NEXT。每輪先確認授權與預算。審查後保存可重現證據和下一步。只要本模式與平台允許，就當場開始下一批已授權工作。不可把寫出提示當成已開工。

參考 [使用範例](references/usage.md) 及 [驗收清單](references/acceptance.md)。
