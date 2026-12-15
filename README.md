# HsiuStudio Agent Skills｜技能庫

以繁體中文為主的代理人技能庫。每個技能都有清楚的用途、安裝方式與本機範例。

[English](README.en.md)

## 美術（Art）

[direct-illustration](skills/art/direct-illustration/SKILL.md) 協助插畫與遊戲素材審圖、改圖和撰寫提示詞。實際出圖需有繪圖工具。

> 用 $direct-illustration 找出這張關卡圖最有拼貼感的地方，保留路線和格位，只提出地表修改建議。

## 設計（Design）

[mobile-game-ui-ux](skills/design/mobile-game-ui-ux/SKILL.md) 協助設計、檢查或實作手機遊戲介面：HUD、觸控操作、選單與流程、手感與合規要點，不限引擎。

> 用 $mobile-game-ui-ux 檢查這個戰鬥 HUD，直向單手操作，指出觸控和層級問題。

## 音效（Audio）

| 技能 | 用途 |
| --- | --- |
| [text-to-wav](skills/audio/text-to-wav/SKILL.md) | 描述一個或多個短音效，生成個別 WAV。適合遊戲、介面操作音或原型。 |

## 工作流程（Workflow）

四個 Skill 可各自安裝。同一任務選一種模式，不要同時讓兩個模式接管。

| 技能 | 何時選它 |
| --- | --- |
| [autonomous-self-review](skills/workflow/autonomous-self-review/SKILL.md) | 同一位 Agent 自審後續跑；適合唯讀盤點、整理或低風險批次。 |
| [autonomous-independent-review](skills/workflow/autonomous-independent-review/SKILL.md) | 每一批都要由另一個可區分的執行者複核；不把自審冒充獨立審查。 |
| [autonomous-hybrid](skills/workflow/autonomous-hybrid/SKILL.md) | **不確定就先選這個。** 一般批次自審，重大風險及關鍵里程碑才做獨立審查。 |
| [autonomous-supervised](skills/workflow/autonomous-supervised/SKILL.md) | 批次內自主，下一批須由你明確批准；送報告並不等於放行。 |

例如在 Codex 中輸入：

> 使用 $autonomous-hybrid 驗收這個專案，只能讀檔和執行既有測試。一般批次自行複核，涉及資料損失的結論請另一位 Reviewer 驗證。每 30 分鐘回報，完成一批就接續，不等報告時間才開工。

每個 Skill 內的 `references/usage.md` 都有新任務與中斷接續的繁中範例。這些是工作流程指引，不會自動新增排程、背景服務或寫入權限。能不能派獨立 Agent、是否可以離開對話繼續，都以平台當下可用的能力為準。

## 加到 Codex

把要用的**整個技能資料夾**複製到專案的 `.agents/skills/`，或放進個人家目錄的 `~/.agents/skills/` 供其他專案使用。例：`.agents/skills/autonomous-hybrid/SKILL.md`，旁邊保留該 Skill 的 `references/`（及原本有的 `scripts/`）。開新會話，輸入 `$autonomous-hybrid` 選擇技能。資料夾遵循 [Agent Skills 規格](https://agentskills.io/specification)；各平台的搜尋與安裝路徑可能不同。

**音效用法範例：**

> 用 $text-to-wav 幫我做三個音效：低沉的撞擊、清亮的確認音、短促的碎冰。分成三個 WAV。

Codex 先把文字轉成 JSON 配方，再由本機 Python 合成。合成這一步不用網路、API 金鑰、付費音效服務或第三方音檔。不是語音、擬真錄音或完整歌曲工具。

## 不透過 AI 也能跑範例

需要 Python 3.10 或更新版本，不用裝套件。從 repo 根目錄執行：

```powershell
py -3 skills/audio/text-to-wav/scripts/render_wav.py skills/audio/text-to-wav/references/examples.json --out-dir demo
```

macOS／Linux 把 `py -3` 換成 `python3`。輸出是單聲道、16-bit PCM WAV。可修改[配方](skills/audio/text-to-wav/references/recipe.md)控制聲音長度、音高、噪音與淡入淡出。

新增技能時，放在 `skills/<類別>/<技能名稱>/`，例如音效類是 `skills/audio/`。每個技能有自己的 `SKILL.md`，只在有實際技能時開新類別。

[MIT 授權](LICENSE)

## 批次執行最佳化

- [batch-execution-optimizer](skills/workflow/batch-execution-optimizer/SKILL.md)：通用批次分組、測具重用、吞吐量量測及品質控制（V1.0.0）。
