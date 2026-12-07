---
name: autonomous-self-review
description: "同一位 Agent 規劃、執行、切換角色自審並續跑。使用者指定自我審查或自主驗收時使用，不適合要求獨立審查或逐批批准的任務。"
---
# 自我審查自主循環

啟動時閱讀 [核心規範](references/core.md) 與 [狀態格式](references/state.md)。

## 模式規則
每輪切換至 Reviewer 角色，重新核對原始證據，標記 SELF_REVIEW。不主動派獨立代理。審查完成後自動接續已授權工作。

## 執行
依核心規範反覆 PLAN → EXECUTE → REVIEW → REPAIR → CHECKPOINT → NEXT。每輪先確認授權與預算。審查後保存可重現證據和下一步。只要本模式與平台允許，就當場開始下一批已授權工作。不可把寫出提示當成已開工。

參考 [使用範例](references/usage.md) 及 [驗收清單](references/acceptance.md)。
