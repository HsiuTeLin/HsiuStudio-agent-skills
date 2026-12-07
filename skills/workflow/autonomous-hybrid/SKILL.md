---
name: autonomous-hybrid
description: "例行工作自審，對重大風險或重要里程碑要求獨立審查。使用者希望自動接續且只在關鍵節點追加複核時使用。"
---
# 混合審查自主循環

啟動時閱讀 [核心規範](references/core.md) 與 [狀態格式](references/state.md)。

## 模式規則
預設 SELF_REVIEW。重大缺失、架構或安全風險、不可逆操作前、重要里程碑及爭議結論要求 INDEPENDENT_REVIEW。記錄選擇理由。無獨立代理時保留待審狀態，繼續不相依工作；不可降級高風險驗收。

## 執行
依核心規範反覆 PLAN → EXECUTE → REVIEW → REPAIR → CHECKPOINT → NEXT。每輪先確認授權與預算。審查後保存可重現證據和下一步。只要本模式與平台允許，就當場開始下一批已授權工作。不可把寫出提示當成已開工。

參考 [使用範例](references/usage.md) 及 [驗收清單](references/acceptance.md)。
