---
name: autonomous-supervised
description: "同一批可自主執行並審查；開始下一批前必須得到使用者明確批准。指定人工監督或逐批放行時使用。"
---
# 人工監督自主循環

啟動時閱讀 [核心規範](references/core.md) 與 [狀態格式](references/state.md)。

## 模式規則
批次內自主執行及自審；若使用者要求獨立審查則依該要求。每批保存 Checkpoint 與 NEXT_PROMPT 後進入 WAITING_USER。只有明確批准該批計畫才可接續；沉默、時間到期或回報不算批准。拒絕時更新計畫並重新送審。

## 執行
依核心規範反覆 PLAN → EXECUTE → REVIEW → REPAIR → CHECKPOINT → NEXT。每輪先確認授權與預算。審查後保存可重現證據和下一步。依本模式，明確批准前只準備提示，不開始下一批。

參考 [使用範例](references/usage.md) 及 [驗收清單](references/acceptance.md)。
